"""Run daily-motif-creation benchmarks (METHODOLOGY.md protocol: mean time, peak-RSS increase).

Split out of ``../preprocessing/run_table_benchmarks.py`` (previously
``preprocessing_postprocessing/run_table_benchmarks.py``, which combined both
suites in one script/results tree) -- see the conversation this split was
done in. fastmob-only (daily motif creation has no direct analogue in the
comparison libraries this repo benchmarks against elsewhere), so unlike the
preprocessing suite there is no external-library comparison here.

Timing, memory, provenance, host labels, output and Brightkite visit inputs all come from ``benchmarks/_common``.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import warnings
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import fmt as common_fmt  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import output as common_output  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common import visits as visits_input  # noqa: E402
from benchmarks._common.measure import summarize_times  # noqa: E402
from benchmarks._common.output import atomic_write_json, size_label, write_json  # noqa: E402
from benchmarks._common.sysinfo import build_env_slug, detect_cpu_info  # noqa: E402

BRIGHTKITE_FILE = "loc-brightkite_totalCheckins.txt.gz"
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / BRIGHTKITE_FILE
RESULT_MARKER = "__FASTMOB_MOTIF_BENCH_RESULT__="

FASTMOB_BACKENDS = ("pandas", "polars")
DEFAULT_MOTIF_SIZES = (100_000, 1_000_000, 10_000_000, 100_000_000)
FULL_SIZE = -1
YJMOB_ENV_VAR = "FASTMOB_YJMOB_DATA_PATH"


class MissingYJMobDataError(FileNotFoundError):
    pass


@dataclass(frozen=True)
class Case:
    library: str
    size: int
    backend: str | None = None

    @property
    def key(self) -> str:
        backend = self.backend or "none"
        return f"motif:{self.library}:{backend}:{self.size}"

    @property
    def label(self) -> str:
        parts = ["motif", self.library]
        if self.backend:
            parts.append(self.backend)
        parts.append(case_size_label(self.size))
        return "_".join(parts)

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def case_size_label(size: int) -> str:
    return "full" if size == FULL_SIZE else size_label(size)


def call_benchmark_func(func: Any, input_value: Any, kwargs: dict[str, Any]) -> Any:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        warnings.simplefilter("ignore", UserWarning)
        return func(input_value, **kwargs)


def load_motif_input(case: Case, data_path: Path) -> Any:
    if case.backend == "polars":
        df = visits_input.load_brightkite_polars(data_path).head(case.size)
        df = df.drop_nulls(subset=["user", "check-in_time", "location id"])
    else:
        df = visits_input.load_brightkite_pandas(data_path).head(case.size)
        df = df.dropna(subset=["user", "check-in_time", "location id"]).reset_index(drop=True)
    return visits_input.make_visit_input(df)


def yjmob_data_path(args: argparse.Namespace) -> Path | None:
    path = args.yjmob_data_path or os.environ.get(YJMOB_ENV_VAR)
    if not path:
        return None
    resolved = Path(path)
    return resolved if resolved.is_file() else None


def load_yjmob_motif_input(case: Case, args: argparse.Namespace) -> Any:
    import pandas as pd
    import polars as pl
    from fastmob.preprocessing import latlng_to_h3

    data_path = yjmob_data_path(args)
    if data_path is None:
        raise MissingYJMobDataError(f"set {YJMOB_ENV_VAR} or --yjmob-data-path to a YJMob100K parquet file")

    scan = pl.scan_parquet(data_path).select(["uid", "timestamp", "lat", "lon"])
    df = scan.collect() if case.size == FULL_SIZE else scan.head(case.size).collect()
    df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
    df = latlng_to_h3(df, resolution=args.yjmob_h3_resolution, output_col="location_id")
    df = df.sort(["uid", "timestamp"])
    home_locations = (
        df.group_by(["uid", "location_id"])
        .len()
        .sort(["uid", "len", "location_id"], descending=[False, True, False])
        .unique("uid", keep="first")
        .select(["uid", pl.col("location_id").alias("home_location_id")])
    )
    visits = df.with_columns(
        pl.col("timestamp")
        .shift(-1)
        .over("uid")
        .fill_null(pl.col("timestamp") + pl.duration(minutes=30))
        .alias("end_timestamp")
    ).join(home_locations, on="uid", how="left")
    visits = visits.with_columns(
        pl.when(pl.col("location_id") == pl.col("home_location_id"))
        .then(pl.lit("HOME"))
        .otherwise(pl.lit("ACTIVITY_") + ((pl.col("location_id").hash(seed=0) % 7) + 1).cast(pl.Utf8))
        .alias("purpose")
    ).rename({"uid": "user_id", "timestamp": "start_timestamp"})
    visits = visits.select(["user_id", "start_timestamp", "end_timestamp", "location_id", "purpose"])
    if case.backend == "polars":
        return visits

    pdf = visits.to_pandas()
    pdf["start_timestamp"] = pd.to_datetime(pdf["start_timestamp"], errors="coerce")
    pdf["end_timestamp"] = pd.to_datetime(pdf["end_timestamp"], errors="coerce")
    return pdf


def load_case_input(case: Case, args: argparse.Namespace) -> Any:
    if args.motif_dataset == "yjmob":
        return load_yjmob_motif_input(case, args)
    return load_motif_input(case, args.data_path)


def motif_callable() -> tuple[Any, dict[str, Any]]:
    from fastmob.measures.individual.motifs import daily_motifs

    return daily_motifs, {}


LARGE_INPUT_ROWS = 10_000_000  # above this the input object is reused (a fresh copy would not fit in RAM); recorded


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.size, args.backend)
    try:
        input_value = load_case_input(case, args)
        rows = len(input_value)
        func, kwargs = motif_callable()
        fresh = (not args.no_fresh_input) and 0 < case.size <= LARGE_INPUT_ROWS
        payload = common_runner.child_payload(
            args.child_mode, lambda value: call_benchmark_func(func, value, kwargs), input_value=input_value,
            iterations=args.iterations, fresh_input=fresh, rows=rows,
            packages=["fastmob", "polars", "pandas", "numpy"],
        )
        emit_child_result(payload)
        return 0
    except MissingYJMobDataError as exc:
        emit_child_result(
            {"status": "skipped", "reason": str(exc), "rows": 0, "times_seconds": [], "iterations_completed": 0, **summarize_times([])}
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        emit_child_result(common_runner.error_payload(exc))
        return 0


def venv_python(library: str) -> Path | None:
    if library != "fastmob":
        return None
    from benchmarks._common import env as common_env

    return common_env.resolve_python("fastmob")


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    python = venv_python(case.library)
    if python is None:
        return {
            "operation": "daily_motifs", "library": case.library, "backend": case.backend, "size": case.size,
            "label": case_size_label(case.size), "status": "skipped",
            "reason": f"venv python not found for {case.library}",
        }

    def build_cmd(mode: str) -> list[str]:
        cmd = [
            str(python), str(Path(__file__).resolve()), "--child-mode", mode, "--library", case.library,
            "--size", str(case.size), "--iterations", str(args.iterations), "--data-path", str(args.data_path),
            "--motif-dataset", args.motif_dataset, "--yjmob-h3-resolution", str(args.yjmob_h3_resolution),
        ]
        if args.yjmob_data_path:
            cmd.extend(["--yjmob-data-path", str(args.yjmob_data_path)])
        if args.no_fresh_input:
            cmd.append("--no-fresh-input")
        if case.backend:
            cmd.extend(["--backend", case.backend])
        return cmd

    run, mem = common_runner.two_pass(
        build_cmd, RESULT_MARKER, timeout=args.case_timeout_seconds,
        env=common_runner.child_env(python, args.threads), cwd=REPO_ROOT,
    )
    result = {
        "operation": "daily_motifs", "library": case.library, "backend": case.backend, "size": case.size,
        "label": case_size_label(case.size), "motif_dataset": args.motif_dataset,
        **common_runner.result_fields(run, mem, threads=args.threads, python=python),
    }
    elapsed = result["average_seconds"]
    memory = result["operation_memory_mb"]
    elapsed_text = f"{elapsed:.4f}s" if isinstance(elapsed, (int, float)) else "n/a"
    memory_text = f"{memory:.1f}MB" if isinstance(memory, (int, float)) else "n/a"
    print(f"finished {case.label}: {result['status']} avg={elapsed_text} memory={memory_text}", flush=True)
    return result


def yjmob_total_rows(args: argparse.Namespace) -> int | None:
    data_path = yjmob_data_path(args)
    if data_path is None:
        return None
    try:
        import polars as pl

        return int(pl.scan_parquet(data_path).select(pl.len()).collect().item())
    except Exception:  # noqa: BLE001
        return None


def motif_case_sizes(args: argparse.Namespace) -> tuple[int, ...]:
    sizes = tuple(sorted({size for size in args.motif_sizes if size > 0}))
    if args.motif_dataset != "yjmob":
        return sizes
    total_rows = yjmob_total_rows(args)
    if total_rows is not None and sizes and total_rows > max(sizes):
        return (*sizes, FULL_SIZE)
    return sizes


def build_cases(args: argparse.Namespace) -> list[Case]:
    cases = [Case("fastmob", size, backend) for size in motif_case_sizes(args) for backend in FASTMOB_BACKENDS]
    return [case for case in cases if case_matches_filters(case, args)]


def case_matches_filters(case: Case, args: argparse.Namespace) -> bool:
    return not (args.case_backends and (case.backend or "none") not in args.case_backends)


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or Path(__file__).resolve().parent / "results" / build_env_slug(threads=args.threads)
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    print(f"checkpoint dir: {checkpoint_dir}", flush=True)
    results = []
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / case.checkpoint_name
        should_rerun = args.rerun or should_rerun_status(checkpoint_path, args)
        old = json.loads(checkpoint_path.read_text(encoding="utf-8")) if checkpoint_path.exists() else None
        if old is not None and not should_rerun and not common_runner.is_current_checkpoint(old, threads=args.threads):
            print(f"[{idx}/{len(cases)}] stale checkpoint (older methodology) -> rerunning {case.label}", flush=True)
            old = None
        if old is not None and not should_rerun:
            result = old
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            print(f"[{idx}/{len(cases)}]", flush=True)
            result = measure_case(case, args)
            atomic_write_json(result, checkpoint_path)
        results.append(result)
        partial_payload = build_payload(args, results)
        write_json(partial_payload, output_dir / "motif_benchmarks_partial.json")
        write_tables(partial_payload, output_dir / "tables_partial")

    payload = build_payload(args, results)
    json_path = output_dir / "motif_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "motif_benchmarks",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": sys.version,
            "platform": platform.platform(),
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],
            "data_path": str(args.data_path),
            "yjmob_data_path": str(yjmob_data_path(args)) if yjmob_data_path(args) else None,
            "motif_sizes": args.motif_sizes,
            "iterations": args.iterations,
            "motif_dataset": args.motif_dataset,
            "host": common_metadata.host_provenance(cpu["model"]),
            "threads": args.threads,
            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
            "memory_method": common_runner.MEMORY_METHOD_NAME,
            "large_input_rows_reuse_input": LARGE_INPUT_ROWS,
            "yjmob_h3_resolution": args.yjmob_h3_resolution,
        },
        "results": results,
    }


def should_rerun_status(checkpoint_path: Path, args: argparse.Namespace) -> bool:
    if not args.rerun_statuses or not checkpoint_path.exists():
        return False
    try:
        status = json.loads(checkpoint_path.read_text(encoding="utf-8")).get("status")
    except (OSError, json.JSONDecodeError):
        return True
    return status in args.rerun_statuses


def row_map(rows: list[dict[str, Any]]) -> dict[tuple[str, str | None, int], dict[str, Any]]:
    return {(r["library"], r.get("backend"), int(r["size"])): r for r in rows}


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    tables_dir.mkdir(parents=True, exist_ok=True)
    rows = payload.get("results", [])
    if not rows:
        return
    by_key = row_map(rows)
    sizes = sorted({int(r["size"]) for r in rows}, key=lambda value: (value == FULL_SIZE, value))
    table_rows = []
    for size in sizes:
        pandas_row = by_key.get(("fastmob", "pandas", size))
        polars_row = by_key.get(("fastmob", "polars", size))
        table_rows.append(
            {"size": case_size_label(size), "fastmob_pandas": common_fmt.fmt_pair(pandas_row), "fastmob_polars": common_fmt.fmt_pair(polars_row)}
        )
    common_output.write_csv_rows(tables_dir / "motif_creation_table.csv", table_rows)
    common_output.write_latex_table(
        tables_dir / "motif_creation_table.tex",
        caption="Runtime and memory benchmark for daily motif creation on YJMob-backed inputs.",
        label="tab:motif_creation_benchmark",
        columns=[("size", "Size"), ("fastmob_pandas", "Fastmob pandas s / MB"), ("fastmob_polars", "Fastmob polars s / MB")],
        rows=table_rows,
        note="Cell format: mean seconds / peak-RSS increase in MB (operation-only, single call for memory).",
    )


def regenerate_tables(args: argparse.Namespace) -> int:
    payload = json.loads(args.results_json.read_text(encoding="utf-8"))
    write_tables(payload, args.output_dir or args.results_json.parent / "tables")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--child-mode", choices=["run", "memory"], default=None)
    parser.add_argument("--library", choices=["fastmob"], default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--size", type=int, default=4_000_000)
    parser.add_argument("--motif-sizes", type=int, nargs="+", default=list(DEFAULT_MOTIF_SIZES))
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--yjmob-data-path", type=Path, default=None)
    parser.add_argument("--yjmob-h3-resolution", type=int, default=9)
    parser.add_argument("--motif-dataset", choices=["yjmob", "brightkite"], default="yjmob")
    common_runner.add_protocol_args(parser)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--case-backends", choices=[*FASTMOB_BACKENDS, "none"], nargs="+", default=None)
    parser.add_argument("--tables-from", dest="results_json", type=Path, default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true", help="Recompute cases even when checkpoint JSON exists.")
    parser.add_argument(
        "--rerun-statuses",
        choices=["ok", "skipped", "error", "timeout"],
        nargs="+",
        default=None,
        help="Recompute only existing checkpoints with one of these statuses.",
    )
    parser.add_argument("--case-timeout-seconds", type=float, default=1800.0)
    parser.add_argument("--list-cases", action="store_true", help="List planned cases and exit")
    return parser.parse_args(argv)


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        return common_runner.show_case_list(build_cases(args))
    if args.child_mode:
        return run_child(args)
    if args.results_json:
        return regenerate_tables(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
