"""Run daily-motif-creation benchmarks with Memray peak-allocation measurements.

Split out of ``../preprocessing/run_table_benchmarks.py`` (previously
``preprocessing_postprocessing/run_table_benchmarks.py``, which combined both
suites in one script/results tree) -- see the conversation this split was
done in. fastmob-only (daily motif creation has no direct analogue in the
comparison libraries this repo benchmarks against elsewhere), so unlike the
preprocessing suite there is no external-library comparison here.

KNOWN ISSUE carried over unchanged from the pre-split script: this still
imports ``benchmarks.individual.speed_suite`` (for ``make_visit_input``),
``benchmarks.benchmark_env``, and ``benchmarks.utils`` -- all of which only
exist in the *sibling* ``../fastmob`` repo's own ``benchmarks/`` package, not
in this repo's ``benchmarks/`` package. This script currently only runs
correctly if ``sys.path``/import resolution happens to pick up fastmob's
``benchmarks`` package (e.g. via ``FASTMOB_BENCH_VENV`` pointing there, or
being invoked from within that checkout) -- unlike every other
``run_table_benchmarks.py`` in this repo (``mobility_laws``,
``generative_models``, ``network``), which were deliberately made
self-contained specifically to avoid this collision (both repos have a
top-level ``benchmarks`` package with the same name). Fixing this -- e.g. by
vendoring a local copy of the needed helpers, the same way the other suites
did -- is follow-up work, not done as part of this split.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks.benchmark_env import detect_cpu_info, get_default_output_dir
from benchmarks.utils import call_benchmark_func, size_label, summarize_times, write_json

BRIGHTKITE_FILE = "loc-brightkite_totalCheckins.txt.gz"
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / BRIGHTKITE_FILE
if not DEFAULT_DATA_PATH.exists():
    DEFAULT_DATA_PATH = REPO_ROOT.parent / "fastmob" / "tests" / "shared" / "data" / BRIGHTKITE_FILE
TIME_BIN = Path("/usr/bin/time")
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


def load_motif_input(case: Case, data_path: Path) -> Any:
    from benchmarks.individual import speed_suite as individual_suite

    if case.backend == "polars":
        df = individual_suite.load_brightkite_polars(data_path).head(case.size)
        df = df.drop_nulls(subset=["user", "check-in_time", "location id"])
    else:
        df = individual_suite.load_brightkite_pandas(data_path).head(case.size)
        df = df.dropna(subset=["user", "check-in_time", "location id"]).reset_index(drop=True)
    return individual_suite.make_visit_input(df)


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

    return daily_motifs, {"presorted": True}


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.size, args.backend)
    try:
        input_value = load_case_input(case, args)
        rows = len(input_value)
        if args.child_mode == "load-only":
            emit_child_result({"status": "ok", "rows": rows, "times_seconds": [], "iterations_completed": 0})
            return 0

        func, kwargs = motif_callable()
        times: list[float] = []
        peak_memory_mb = None
        if args.motif_memory_method == "memray":
            import memray

            call_benchmark_func(func, input_value, kwargs)
            for _ in range(args.iterations):
                start = time.perf_counter()
                call_benchmark_func(func, input_value, kwargs)
                times.append(time.perf_counter() - start)

            memray_dir = Path(tempfile.mkdtemp(prefix="fastmob-memray-"))
            memray_path = memray_dir / "profile.bin"
            try:
                with memray.Tracker(memray_path, native_traces=True):
                    call_benchmark_func(func, input_value, kwargs)
                peak_memory_mb = memray.FileReader(memray_path).metadata.peak_memory / (1024 * 1024)
            finally:
                try:
                    memray_path.unlink()
                except OSError:
                    pass
                try:
                    memray_dir.rmdir()
                except OSError:
                    pass
        else:
            call_benchmark_func(func, input_value, kwargs)
            for _ in range(args.iterations):
                start = time.perf_counter()
                call_benchmark_func(func, input_value, kwargs)
                times.append(time.perf_counter() - start)

        emit_child_result(
            {
                "status": "ok",
                "rows": rows,
                "times_seconds": times,
                "iterations_completed": len(times),
                "operation_memray_peak_mb": peak_memory_mb,
                **summarize_times(times),
            }
        )
        return 0
    except MissingYJMobDataError as exc:
        emit_child_result(
            {"status": "skipped", "reason": str(exc), "rows": 0, "times_seconds": [], "iterations_completed": 0, **summarize_times([])}
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        emit_child_result(
            {
                "status": "error",
                "reason": f"{type(exc).__name__}: {exc}",
                "rows": 0,
                "times_seconds": [],
                "iterations_completed": 0,
                **summarize_times([]),
            }
        )
        return 0


def venv_python(library: str) -> Path | None:
    if library != "fastmob":
        return None
    candidates = [
        os.environ.get("FASTMOB_BENCH_VENV"),
        str(REPO_ROOT / ".venv"),
        str(REPO_ROOT.parent / "fastmob" / ".venv"),
    ]
    for env in candidates:
        if not env:
            continue
        python = Path(env) / "bin" / "python"
        if python.exists():
            return python
    return None


def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace) -> dict[str, Any]:
    python = venv_python(case.library)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "maximum_rss_kb": None, "child": {}}
    if not TIME_BIN.exists():
        return {"status": "skipped", "reason": "/usr/bin/time not found", "maximum_rss_kb": None, "child": {}}

    cmd = [
        str(TIME_BIN),
        "-v",
        str(python),
        str(Path(__file__).resolve()),
        "--child-mode",
        child_mode,
        "--library",
        case.library,
        "--size",
        str(case.size),
        "--iterations",
        str(args.iterations),
        "--data-path",
        str(args.data_path),
        "--motif-dataset",
        args.motif_dataset,
        "--motif-memory-method",
        args.motif_memory_method,
        "--yjmob-h3-resolution",
        str(args.yjmob_h3_resolution),
    ]
    if case.backend:
        cmd.extend(["--backend", case.backend])
    if args.yjmob_data_path:
        cmd.extend(["--yjmob-data-path", str(args.yjmob_data_path)])

    env = os.environ.copy()
    venv = str(python.parents[1])
    env.pop("CONDA_PREFIX", None)
    env["VIRTUAL_ENV"] = venv
    env["PATH"] = f"{venv}/bin:{env.get('PATH', '')}"

    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=args.case_timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()

    rss = parse_max_rss_kb(stderr)
    child = parse_child_result(stdout)
    if timed_out:
        return {
            "status": "timeout",
            "reason": f"case exceeded timeout of {args.case_timeout_seconds:g} seconds",
            "maximum_rss_kb": rss,
            "stdout": stdout,
            "stderr": stderr,
            "returncode": proc.returncode,
            "child": child,
        }
    status = child.get("status", "error" if proc.returncode else "unknown")
    reason = child.get("reason")
    if proc.returncode != 0 and status == "unknown":
        status = "error"
        reason = proc.stderr.strip()[-500:]
    return {
        "status": status,
        "reason": reason,
        "maximum_rss_kb": rss,
        "stdout": stdout,
        "stderr": stderr,
        "returncode": proc.returncode,
        "child": child,
    }


def parse_max_rss_kb(stderr: str) -> int | None:
    match = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    return int(match.group(1)) if match else None


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    load = run_timed_child(case, "load-only", args)
    run = run_timed_child(case, "run", args)

    load_rss = load.get("maximum_rss_kb")
    run_rss = run.get("maximum_rss_kb")
    load_mb = load_rss / 1024 if isinstance(load_rss, int) else None
    gross_mb = run_rss / 1024 if isinstance(run_rss, int) else None
    delta_mb = max(0.0, gross_mb - load_mb) if gross_mb is not None and load_mb is not None else None
    child = run.get("child", {})
    memray_peak_mb = child.get("operation_memray_peak_mb")
    run_status = run.get("status")
    operation_memory_mb = memray_peak_mb if run_status == "ok" and memray_peak_mb is not None else (delta_mb if run_status == "ok" else None)
    result = {
        "library": case.library,
        "backend": case.backend,
        "size": case.size,
        "label": case_size_label(case.size),
        "rows": child.get("rows") or load.get("child", {}).get("rows"),
        "status": run_status,
        "reason": run.get("reason"),
        "average_seconds": child.get("average_seconds"),
        "minimum_seconds": child.get("minimum_seconds"),
        "iterations_completed": child.get("iterations_completed", 0),
        "times_seconds": child.get("times_seconds", []),
        "gross_max_rss_mb": gross_mb,
        "load_baseline_rss_mb": load_mb,
        "operation_rss_delta_mb": delta_mb,
        "operation_memray_peak_mb": memray_peak_mb,
        "operation_memory_mb": operation_memory_mb,
        "load_status": load.get("status"),
        "load_reason": load.get("reason"),
    }
    elapsed = result["minimum_seconds"]
    memory = result["operation_memory_mb"]
    elapsed_text = f"{elapsed:.4f}s" if isinstance(elapsed, (int, float)) else "n/a"
    memory_text = f"{memory:.1f}MB" if isinstance(memory, (int, float)) else "n/a"
    print(f"finished {case.label}: {result['status']} time={elapsed_text} memory={memory_text}", flush=True)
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
    output_dir = args.output_dir or get_default_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    print(f"checkpoint dir: {checkpoint_dir}", flush=True)
    results = []
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / case.checkpoint_name
        should_rerun = args.rerun or should_rerun_status(checkpoint_path, args)
        if checkpoint_path.exists() and not should_rerun:
            result = json.loads(checkpoint_path.read_text(encoding="utf-8"))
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
            "motif_memory_method": args.motif_memory_method,
            "yjmob_h3_resolution": args.yjmob_h3_resolution,
        },
        "results": results,
    }


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
        tmp_name = f.name
    Path(tmp_name).replace(path)


def should_rerun_status(checkpoint_path: Path, args: argparse.Namespace) -> bool:
    if not args.rerun_statuses or not checkpoint_path.exists():
        return False
    try:
        status = json.loads(checkpoint_path.read_text(encoding="utf-8")).get("status")
    except (OSError, json.JSONDecodeError):
        return True
    return status in args.rerun_statuses


def tex_escape(value: Any) -> str:
    text = str(value)
    return (
        text.replace("\\", r"\textbackslash{}")
        .replace("&", r"\&")
        .replace("%", r"\%")
        .replace("$", r"\$")
        .replace("#", r"\#")
        .replace("_", r"\_")
        .replace("{", r"\{")
        .replace("}", r"\}")
        .replace("~", r"\textasciitilde{}")
        .replace("^", r"\textasciicircum{}")
    )


def fmt_seconds(value: Any) -> str:
    return f"{float(value):.4f}" if isinstance(value, (int, float)) else "n/a"


def fmt_memory(value: Any) -> str:
    return f"{float(value):.1f}" if isinstance(value, (int, float)) else "n/a"


def fmt_pair(row: dict[str, Any] | None) -> str:
    if row is None:
        return "n/a"
    if row.get("status") != "ok":
        return row.get("status") or "n/a"
    memory = row.get("operation_memory_mb", row.get("operation_rss_delta_mb"))
    return f"{fmt_seconds(row.get('minimum_seconds'))} / {fmt_memory(memory)}"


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
            {"size": case_size_label(size), "fastmob_pandas": fmt_pair(pandas_row), "fastmob_polars": fmt_pair(polars_row)}
        )
    write_csv_rows(tables_dir / "motif_creation_table.csv", table_rows)
    write_latex_table(
        tables_dir / "motif_creation_table.tex",
        caption="Runtime and memory benchmark for daily motif creation on YJMob-backed inputs.",
        label="tab:motif_creation_benchmark",
        columns=[("size", "Size"), ("fastmob_pandas", "Fastmob pandas s / MB"), ("fastmob_polars", "Fastmob polars s / MB")],
        rows=table_rows,
        note=(
            "Memory is measured in a separate Memray native-trace invocation. Timings are "
            "profiler-free operation-only perf_counter measurements after input construction; "
            "YJMob uses the presorted motif path."
        ),
    )


def write_csv_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_latex_table(path: Path, *, caption: str, label: str, columns: list[tuple[str, str]], rows: list[dict[str, Any]], note: str) -> None:
    align = "l" * len(columns)
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        rf"\caption{{{tex_escape(caption)}}}",
        rf"\label{{{label}}}",
        rf"\begin{{tabular}}{{{align}}}",
        r"\toprule",
        " & ".join(rf"\textbf{{{header}}}" for _, header in columns) + r" \\",
        r"\midrule",
    ]
    for row in rows:
        lines.append(" & ".join(tex_escape(row[key]) for key, _ in columns) + r" \\")
    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabular}",
            r"\begin{minipage}{\linewidth}",
            r"\vspace{1ex}",
            rf"\footnotesize{{\textit{{Note:}} {tex_escape(note)}}}",
            r"\end{minipage}",
            r"\end{table}",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def regenerate_tables(args: argparse.Namespace) -> int:
    payload = json.loads(args.results_json.read_text(encoding="utf-8"))
    write_tables(payload, args.output_dir or args.results_json.parent / "tables")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--child-mode", choices=["load-only", "run"], default=None)
    parser.add_argument("--library", choices=["fastmob"], default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--size", type=int, default=4_000_000)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--motif-sizes", type=int, nargs="+", default=list(DEFAULT_MOTIF_SIZES))
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--yjmob-data-path", type=Path, default=None)
    parser.add_argument("--yjmob-h3-resolution", type=int, default=9)
    parser.add_argument("--motif-dataset", choices=["yjmob", "brightkite"], default="yjmob")
    parser.add_argument("--motif-memory-method", choices=["memray", "rss_delta"], default="memray")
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
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.child_mode:
        return run_child(args)
    if args.results_json:
        return regenerate_tables(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
