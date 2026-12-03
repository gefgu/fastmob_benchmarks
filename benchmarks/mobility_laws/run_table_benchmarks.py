"""Run fastmob mobility-law fitting benchmarks against real YJMob100K data.

Mirrors the motif suite (``../motifs/run_table_benchmarks.py``): the same
YJMob100K row-count size ladder (100k / 1M / 10M / 100M / full), pandas and
polars backends, one subprocess-isolated case per (law, size, backend), and
peak memory from a separate single-call pass (see METHODOLOGY.md).

Shared-helper output notes: memory cells print one decimal (``fmt_pair``) and timeouts print ``>timeout``.

Benchmarks all three laws in ``fastmob.measures.fitting``:

- ``daily_lognormal``: ``fit_daily_location_lognormal`` on H3-tessellated visits.
- ``truncated_powerlaw``: ``fit_values_to_truncated_powerlaw`` on jump lengths.
- ``visitation_law``: ``fit_visitation_law`` on raw per-user pings.

Only the fit call itself is timed/profiled; input loading and any per-law prep
(H3 tessellation, jump-length extraction) happen once beforehand, matching the
"operation-only" convention used by every other benchmark in this repo.

Usage:
    export FASTMOB_YJMOB_DATA_PATH=/path/to/yjmob_wgs84_simple.parquet  # default: <data>/raw/
    python benchmarks/mobility_laws/run_table_benchmarks.py
    python benchmarks/mobility_laws/run_table_benchmarks.py --tables-from <results.json>
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import datasets as common_datasets  # noqa: E402
from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common.fmt import fmt_pair  # noqa: E402
from benchmarks._common.output import FULL_SIZE, atomic_write_json, size_label, write_csv_rows, write_json, write_latex_table  # noqa: E402
from benchmarks._common.sysinfo import build_env_slug, detect_cpu_info  # noqa: E402

RESULT_MARKER = "__FASTMOB_MOBILITY_LAW_BENCH_RESULT__="

YJMOB_ENV_VAR = "FASTMOB_YJMOB_DATA_PATH"

LAWS = ("daily_lognormal", "truncated_powerlaw", "visitation_law")
LAW_LABELS = {
    "daily_lognormal": "fit_daily_location_lognormal",
    "truncated_powerlaw": "fit_values_to_truncated_powerlaw",
    "visitation_law": "fit_visitation_law",
}
BACKENDS = ("pandas", "polars")
DEFAULT_SIZES = (100_000, 1_000_000, 10_000_000, 100_000_000)
DEFAULT_H3_RESOLUTION = 9


class MissingYJMobDataError(FileNotFoundError):
    pass


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------


def get_default_output_dir(threads: str = "default") -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(library="fastmob", threads=threads)


def fastmob_python() -> Path:
    python = common_env.resolve_python("fastmob")
    if python is None:
        raise SystemExit("fastmob interpreter not found: run scripts/setup_env.sh or set FASTMOB_PYTHON")
    return python


def yjmob_data_path(args: argparse.Namespace) -> Path | None:
    path = args.yjmob_data_path or common_datasets.yjmob_path()
    return path if path.is_file() else None


def yjmob_total_rows(data_path: Path) -> int:
    import polars as pl

    return int(pl.scan_parquet(data_path).select(pl.len()).collect().item())


# --------------------------------------------------------------------------
# Case model
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Case:
    law: str
    size: int
    backend: str

    @property
    def label(self) -> str:
        return f"{self.law}_{self.backend}_{size_label(self.size)}"

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def case_sizes(args: argparse.Namespace, data_path: Path) -> tuple[int, ...]:
    sizes = tuple(sorted({size for size in args.sizes if size > 0}))
    total_rows = yjmob_total_rows(data_path)
    if sizes and total_rows > max(sizes):
        return (*sizes, FULL_SIZE)
    return sizes


def build_cases(args: argparse.Namespace, data_path: Path) -> list[Case]:
    laws = args.laws or list(LAWS)
    backends = args.backends or list(BACKENDS)
    return [Case(law, size, backend) for size in case_sizes(args, data_path) for law in laws for backend in backends]


# --------------------------------------------------------------------------
# Child process: load + prepare + time (pass "run") or peak-RSS-measure (pass "memory") one case
# --------------------------------------------------------------------------


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def load_yjmob_slice(data_path: Path, size: int, backend: str) -> Any:
    import polars as pl

    scan = pl.scan_parquet(data_path).select(["uid", "timestamp", "lat", "lon"])
    df = scan.collect() if size == FULL_SIZE else scan.head(size).collect()
    df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
    return df.to_pandas() if backend == "pandas" else df


def prepare_law_call(law: str, raw_df: Any, h3_resolution: int) -> tuple[Any, dict[str, Any]]:
    """Return (fit_function, kwargs) with all per-law prep done outside the timed region."""
    if law == "daily_lognormal":
        from fastmob.measures.fitting import fit_daily_location_lognormal
        from fastmob.preprocessing import latlng_to_h3

        visits = latlng_to_h3(raw_df, resolution=h3_resolution, output_col="location_id")
        kwargs = {"user_id_col": "uid", "location_id_col": "location_id", "timestamp_col": "timestamp"}
        return lambda: fit_daily_location_lognormal(visits, **kwargs), {"rows": len(visits)}

    if law == "truncated_powerlaw":
        import numpy as np

        from fastmob.measures.fitting import fit_values_to_truncated_powerlaw
        from fastmob.measures.individual import jump_lengths

        jumps = jump_lengths(raw_df, merge=True, uid_col="uid", datetime_col="timestamp", lat_col="lat", lng_col="lon")
        jumps = np.asarray(jumps)
        jumps = jumps[jumps > 0]
        return lambda: fit_values_to_truncated_powerlaw(jumps, bins=100), {"rows": int(jumps.shape[0])}

    if law == "visitation_law":
        from fastmob.measures.fitting import fit_visitation_law

        kwargs = {"user_id_col": "uid", "timestamp_col": "timestamp", "lat_col": "lat", "lng_col": "lon"}
        return lambda: fit_visitation_law(raw_df, **kwargs), {"rows": len(raw_df)}

    raise ValueError(f"Unknown law: {law}")


def run_child(args: argparse.Namespace) -> int:
    data_path = yjmob_data_path(args)
    if data_path is None:
        emit_child_result({"status": "skipped", "reason": f"set {YJMOB_ENV_VAR} to a YJMob100K parquet", "rows": 0})
        return 0
    try:
        raw_df = load_yjmob_slice(data_path, args.size, args.backend)
        call, meta = prepare_law_call(args.law, raw_df, args.h3_resolution)
        # The fits are pure functions of inputs captured in the closure, so the input is reused (recorded in the result).
        payload = common_runner.child_payload(
            args.child_mode, lambda _value: call(), iterations=args.iterations, fresh_input=False,
            packages=["fastmob", "polars", "pandas", "numpy"], rows=meta["rows"],
        )
        emit_child_result(payload)
        return 0
    except Exception as exc:  # noqa: BLE001
        emit_child_result(common_runner.error_payload(exc))
        return 0


# --------------------------------------------------------------------------
# Parent orchestration
# --------------------------------------------------------------------------


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def run_case_subprocess(case: Case, args: argparse.Namespace) -> tuple[dict[str, Any], dict[str, Any]]:
    python = fastmob_python()

    def build_cmd(mode: str) -> list[str]:
        cmd = [
            str(python), str(Path(__file__).resolve()), "--child-mode", mode, "--law", case.law,
            "--size", str(case.size), "--backend", case.backend, "--iterations", str(args.iterations),
            "--h3-resolution", str(args.h3_resolution),
        ]
        if args.yjmob_data_path:
            cmd.extend(["--yjmob-data-path", str(args.yjmob_data_path)])
        return cmd

    return common_runner.two_pass(
        build_cmd, RESULT_MARKER, timeout=args.case_timeout_seconds,
        env=common_runner.child_env(python, args.threads), cwd=REPO_ROOT,
    )


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    run, mem = run_case_subprocess(case, args)
    result = {
        "law": case.law, "backend": case.backend, "size": case.size, "label": size_label(case.size),
        **common_runner.result_fields(run, mem, threads=args.threads, python=fastmob_python()),
    }
    elapsed = result["average_seconds"]
    memory = result["operation_memory_mb"]
    elapsed_text = f"{elapsed:.4f}s" if isinstance(elapsed, (int, float)) else "n/a"
    memory_text = f"{memory:.2f}MB" if isinstance(memory, (int, float)) else "n/a"
    print(f"finished {case.label}: {result['status']} avg={elapsed_text} memory={memory_text}", flush=True)
    return result


def run_suite(args: argparse.Namespace) -> int:
    data_path = yjmob_data_path(args)
    if data_path is None:
        print(f"skipped: set {YJMOB_ENV_VAR} or --yjmob-data-path to a YJMob100K parquet")
        return 0

    output_dir = args.output_dir or get_default_output_dir(args.threads)
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)

    cases = build_cases(args, data_path)
    print(f"{len(cases)} cases; checkpoint dir: {checkpoint_dir}", flush=True)

    results = []
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / case.checkpoint_name
        old = json.loads(checkpoint_path.read_text(encoding="utf-8")) if checkpoint_path.exists() else None
        if old is not None and not args.rerun and not common_runner.is_current_checkpoint(old, threads=args.threads):
            print(f"[{idx}/{len(cases)}] stale checkpoint (older methodology) -> rerunning {case.label}", flush=True)
            old = None
        if old is not None and not args.rerun:
            result = old
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            print(f"[{idx}/{len(cases)}]", flush=True)
            result = measure_case(case, args)
            atomic_write_json(result, checkpoint_path)
        results.append(result)
        payload = build_payload(args, data_path, results)
        write_json(payload, output_dir / "mobility_laws_benchmarks_partial.json")
        write_tables(payload, output_dir / "tables_partial")

    payload = build_payload(args, data_path, results)
    json_path = output_dir / "mobility_laws_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, data_path: Path, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "mobility_laws",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": sys.version,
            "platform": platform.platform(),
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],
            "yjmob_data_path": str(data_path),
            "sizes": args.sizes,
            "iterations": args.iterations,
            "h3_resolution": args.h3_resolution,
            "host": common_metadata.host_provenance(cpu["model"]),
            "threads": args.threads,
            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
            "memory_method": common_runner.MEMORY_METHOD_NAME,
            "fresh_input_per_call": False,
        },
        "results": results,
    }


# --------------------------------------------------------------------------
# Table rendering
# --------------------------------------------------------------------------


def row_map(rows: list[dict[str, Any]]) -> dict[tuple[str, str, int], dict[str, Any]]:
    return {(r["law"], r["backend"], int(r["size"])): r for r in rows}


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    rows = payload.get("results", [])
    if not rows:
        return
    tables_dir.mkdir(parents=True, exist_ok=True)
    by_key = row_map(rows)
    sizes = sorted({int(r["size"]) for r in rows}, key=lambda value: (value == FULL_SIZE, value))
    table_rows = []
    for law in LAWS:
        for size in sizes:
            pandas_row = by_key.get((law, "pandas", size))
            polars_row = by_key.get((law, "polars", size))
            if pandas_row is None and polars_row is None:
                continue
            table_rows.append(
                {
                    "law": LAW_LABELS[law],
                    "size": size_label(size),
                    "fastmob_pandas": fmt_pair(pandas_row),
                    "fastmob_polars": fmt_pair(polars_row),
                }
            )
    write_csv_rows(tables_dir / "mobility_laws_table.csv", table_rows)
    write_latex_table(
        tables_dir / "mobility_laws_table.tex",
        caption="Runtime and memory benchmark for the three mobility-law fits on YJMob-backed inputs.",
        label="tab:mobility_laws_benchmark",
        columns=[
            ("law", "Law"),
            ("size", "Size"),
            ("fastmob_pandas", "Fastmob pandas s / MB"),
            ("fastmob_polars", "Fastmob polars s / MB"),
        ],
        rows=table_rows,
        note=(
            "Memory is the peak-RSS increase of one call in a separate child pass. Timings are "
            "profiler-free operation-only perf_counter measurements after input construction "
            "and any per-law preparation (H3 tessellation for daily_lognormal, jump-length "
            "extraction for truncated_powerlaw); only the fit call itself is timed."
        ),
    )


def regenerate_tables(args: argparse.Namespace) -> int:
    payload = json.loads(args.results_json.read_text(encoding="utf-8"))
    write_tables(payload, args.output_dir or args.results_json.parent / "tables")
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--child-mode", choices=["run", "memory"], default=None)
    parser.add_argument("--law", choices=LAWS, default=LAWS[0])
    parser.add_argument("--backend", choices=BACKENDS, default=BACKENDS[0])
    parser.add_argument("--size", type=int, default=1_000_000)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(DEFAULT_SIZES))
    parser.add_argument("--laws", choices=LAWS, nargs="+", default=None)
    parser.add_argument("--backends", choices=BACKENDS, nargs="+", default=None)
    parser.add_argument("--h3-resolution", type=int, default=DEFAULT_H3_RESOLUTION)
    parser.add_argument("--yjmob-data-path", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--case-timeout-seconds", type=float, default=1800.0)
    parser.add_argument("--tables-from", dest="results_json", type=Path, default=None)
    common_runner.add_protocol_args(parser)
    parser.add_argument("--list-cases", action="store_true", help="List planned cases and exit")
    return parser.parse_args(argv)


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        data_path = args.yjmob_data_path or common_datasets.yjmob_path()
        return common_runner.show_case_list(build_cases(args, data_path) if data_path.is_file() else [])
    if args.child_mode:
        return run_child(args)
    if args.results_json:
        return regenerate_tables(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
