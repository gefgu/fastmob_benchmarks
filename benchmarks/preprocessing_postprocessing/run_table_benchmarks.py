"""Run simple table-oriented benchmarks with process and Memray memory measurements.

This script is intentionally separate from the richer benchmark suites.  It
measures preprocessing cases with ``/usr/bin/time -v`` max RSS minus an
operation-specific load-only baseline.  Motif cases use Memray native-trace
peak allocated memory for more stable operation-level comparison tables.
"""

from __future__ import annotations

import argparse
import csv
import importlib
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
from benchmarks.preprocessing import speed_suite as prep_suite
from benchmarks.utils import (
    call_benchmark_func,
    size_label,
    summarize_times,
    write_json,
)

BRIGHTKITE_FILE = "loc-brightkite_totalCheckins.txt.gz"
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / BRIGHTKITE_FILE
if not DEFAULT_DATA_PATH.exists():
    DEFAULT_DATA_PATH = REPO_ROOT.parent / "fastmob" / "tests" / "shared" / "data" / BRIGHTKITE_FILE
TIME_BIN = Path("/usr/bin/time")
RESULT_MARKER = "__FASTMOB_TABLE_BENCH_RESULT__="

FASTMOB_BACKENDS = ("pandas", "polars")
LIBRARIES = ("fastmob", "skmob", "movingpandas", "ptrail")
DEFAULT_SIZES = (1_000, 10_000, 100_000, 1_000_000, 4_000_000)
DEFAULT_MOTIF_SIZES = (100_000, 1_000_000, 10_000_000, 100_000_000)
FULL_SIZE = -1
YJMOB_ENV_VAR = "FASTMOB_YJMOB_DATA_PATH"

INPUT_OUTPUT = {
    "filter": "Trajectory -> Filtered trajectory",
    "compress": "Trajectory -> Compressed trajectory",
    "stay_locations": "Trajectory -> Staypoints",
    "cluster": "Staypoints/trajectory -> Cluster labels",
    "simplify_douglas_peucker": "Trajectory -> Simplified trajectory",
    "simplify_top_down_time_ratio": "Trajectory -> Simplified trajectory",
    "simplify_min_distance": "Trajectory -> Simplified trajectory",
    "simplify_min_time_delta": "Trajectory -> Simplified trajectory",
    "simplify_max_distance": "Trajectory -> Simplified trajectory",
    "outlier_hampel": "Trajectory -> Outlier-filtered trajectory",
    "outlier_greedy": "Trajectory -> Outlier-filtered trajectory",
    "outlier_smart_greedy": "Trajectory -> Outlier-filtered trajectory",
    "outlier_zheng": "Trajectory -> Outlier-filtered trajectory",
    "segment_angle_change": "Trajectory -> Segments",
    "segment_observation_gap": "Trajectory -> Segments",
    "segment_speed": "Trajectory -> Segments",
    "segment_stop": "Trajectory -> Segments",
    "segment_value_change": "Trajectory -> Segments",
    "segment_temporal": "Trajectory -> Segments",
}


class MissingYJMobDataError(FileNotFoundError):
    pass


@dataclass(frozen=True)
class Case:
    suite: str
    library: str
    operation: str
    size: int
    backend: str | None = None

    @property
    def key(self) -> str:
        backend = self.backend or "none"
        return f"{self.suite}:{self.library}:{backend}:{self.operation}:{self.size}"

    @property
    def label(self) -> str:
        parts = [self.suite, self.library]
        if self.backend:
            parts.append(self.backend)
        parts.extend([self.operation, case_size_label(self.size)])
        return "_".join(parts)

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def case_size_label(size: int) -> str:
    return "full" if size == FULL_SIZE else size_label(size)


def find_spec(operation: str) -> prep_suite.BenchmarkSpec:
    for spec in prep_suite.PREPROCESSING_METRICS:
        if spec.name == operation:
            return spec
    raise ValueError(f"Unknown preprocessing operation: {operation}")


def load_preprocessing_input(case: Case, data_path: Path) -> Any:
    size = case.size
    if case.library == "fastmob":
        if case.backend == "polars":
            return prep_suite.load_brightkite_polars(data_path).head(size)
        return prep_suite.load_brightkite_pandas(data_path).head(size)

    if case.library == "skmob":
        skmob_module = importlib.import_module("skmob")
        raw_df = clean_comparison_pandas(prep_suite.load_brightkite_pandas(data_path).head(size).copy())
        if case.operation == "cluster":
            return prep_suite.make_skmob_cluster_tdf(skmob_module, raw_df)
        return prep_suite.make_skmob_tdf(skmob_module, raw_df)

    if case.library == "movingpandas":
        return load_clean_brightkite_movingpandas(data_path, size)

    if case.library == "ptrail":
        return load_clean_brightkite_ptrail(data_path, size)

    raise ValueError(f"Unsupported library: {case.library}")


def clean_comparison_pandas(df: Any) -> Any:
    """Drop rows that strict comparison libraries reject before timing them."""
    required = ["user", "check-in_time", "latitude", "longitude", "location id"]
    cleaned = df.dropna(subset=required).copy()
    cleaned = cleaned[
        cleaned["latitude"].between(-90, 90) & cleaned["longitude"].between(-180, 180)
    ].reset_index(drop=True)
    return cleaned


def load_clean_brightkite_movingpandas(data_path: Path, size: int) -> Any:
    import geopandas as gpd
    import pandas as pd

    import movingpandas as mpd

    df = clean_comparison_pandas(prep_suite.load_brightkite_pandas(data_path).head(size))
    gdf = gpd.GeoDataFrame(
        df,
        geometry=gpd.points_from_xy(df["longitude"], df["latitude"]),
        crs="EPSG:4326",
    )
    gdf["check-in_time"] = pd.to_datetime(gdf["check-in_time"])
    gdf = gdf.set_index("check-in_time")
    return mpd.TrajectoryCollection(gdf, traj_id_col="user")


def load_clean_brightkite_ptrail(data_path: Path, size: int) -> Any:
    from ptrail.core.TrajectoryDF import PTRAILDataFrame
    from ptrail.features.kinematic_features import KinematicFeatures

    df = clean_comparison_pandas(prep_suite.load_brightkite_pandas(data_path).head(size))
    if df["check-in_time"].dt.tz is not None:
        df["check-in_time"] = df["check-in_time"].dt.tz_localize(None)
    tdf = PTRAILDataFrame(
        df,
        latitude="latitude",
        longitude="longitude",
        datetime="check-in_time",
        traj_id="user",
    )
    return KinematicFeatures.create_speed_column(tdf)


def preprocessing_callable(case: Case) -> tuple[Any, dict[str, Any]]:
    spec = find_spec(case.operation)
    if case.library == "movingpandas":
        return prep_suite.movingpandas_callable_for_spec(spec)
    if case.library == "ptrail":
        return prep_suite.ptrail_callable_for_spec(spec)
    func = prep_suite.import_metric(spec, case.library)
    return func, prep_suite.metric_kwargs_for_library(spec, case.library, func)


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
        raise MissingYJMobDataError(
            f"set {YJMOB_ENV_VAR} or --yjmob-data-path to a YJMob100K parquet file"
        )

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


def motif_callable() -> tuple[Any, dict[str, Any]]:
    from fastmob.measures.individual.motifs import daily_motifs

    return daily_motifs, {"presorted": True}


def load_case_input(case: Case, args: argparse.Namespace) -> Any:
    if case.suite == "preprocessing":
        return load_preprocessing_input(case, args.data_path)
    if case.suite == "motif":
        if args.motif_dataset == "yjmob":
            return load_yjmob_motif_input(case, args)
        return load_motif_input(case, args.data_path)
    raise ValueError(f"Unsupported suite: {case.suite}")


def callable_for_case(case: Case) -> tuple[Any, dict[str, Any]]:
    if case.suite == "preprocessing":
        return preprocessing_callable(case)
    if case.suite == "motif":
        return motif_callable()
    raise ValueError(f"Unsupported suite: {case.suite}")


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.case_suite, args.library, args.operation, args.size, args.backend)
    try:
        input_value = load_case_input(case, args)
        rows = len(input_value)
        if args.child_mode == "load-only":
            emit_child_result({"status": "ok", "rows": rows, "times_seconds": [], "iterations_completed": 0})
            return 0

        func, kwargs = callable_for_case(case)
        times: list[float] = []
        peak_memory_mb = None
        if case.suite == "motif" and args.motif_memory_method == "memray":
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
            {
                "status": "skipped",
                "reason": str(exc),
                "rows": 0,
                "times_seconds": [],
                "iterations_completed": 0,
                **summarize_times([]),
            }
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


def venv_python(library: str, backend: str | None) -> Path | None:
    if library == "fastmob":
        candidates = [
            os.environ.get("FASTMOB_BENCH_VENV"),
            str(REPO_ROOT / ".venv"),
            str(REPO_ROOT.parent / "fastmob" / ".venv"),
        ]
    elif library == "movingpandas":
        candidates = [
            os.environ.get("MOVINGPANDAS_VENV"),
            str(REPO_ROOT / ".venv-movingpandas"),
            str(REPO_ROOT / "movingpandas" / ".venv"),
        ]
    elif library == "ptrail":
        candidates = [
            os.environ.get("PTRAIL_VENV"),
            str(REPO_ROOT / ".venv-ptrail"),
            str(REPO_ROOT / "ptrail" / ".venv"),
        ]
    elif library == "skmob":
        candidates = [
            os.environ.get("SKMOB_VENV"),
            str(REPO_ROOT / ".venv-skmob"),
            str(REPO_ROOT / "scikitmobility" / ".venv"),
        ]
    else:
        return None
    for env in candidates:
        if not env:
            continue
        python = Path(env) / "bin" / "python"
        if python.exists():
            return python
    return None


def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace) -> dict[str, Any]:
    python = venv_python(case.library, case.backend)
    if python is None:
        return {
            "status": "skipped",
            "reason": f"venv python not found for {case.library}",
            "maximum_rss_kb": None,
            "child": {},
        }
    if not TIME_BIN.exists():
        return {"status": "skipped", "reason": "/usr/bin/time not found", "maximum_rss_kb": None, "child": {}}

    cmd = [
        str(TIME_BIN),
        "-v",
        str(python),
        str(Path(__file__).resolve()),
        "--child-mode",
        child_mode,
        "--case-suite",
        case.suite,
        "--library",
        case.library,
        "--operation",
        case.operation,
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

    proc = subprocess.Popen(
        cmd,
        cwd=REPO_ROOT,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=True,
    )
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
    if run_status == "ok":
        operation_memory_mb = memray_peak_mb if case.suite == "motif" and memray_peak_mb is not None else delta_mb
    else:
        operation_memory_mb = None
    result = {
        "suite": case.suite,
        "library": case.library,
        "backend": case.backend,
        "operation": case.operation,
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


def comparison_libraries(operation: str) -> list[str]:
    spec = find_spec(operation)
    libs = []
    skmob_available_here = operation in {"filter", "compress", "cluster"}
    if skmob_available_here and not spec.skmob_module_path.endswith(
        ("no_hampel_analogue", "no_greedy_analogue", "no_smart_greedy_analogue", "no_zheng_analogue", "no_segment_analogue")
    ):
        libs.append("skmob")
    if spec.movingpandas_api:
        libs.append("movingpandas")
    if spec.ptrail_api:
        libs.append("ptrail")
    return libs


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
    cases: list[Case] = []
    sizes = tuple(args.sizes)
    if args.include_preprocessing:
        operations = args.operations or [spec.name for spec in prep_suite.PREPROCESSING_METRICS]
        for size in sizes:
            for operation in operations:
                for backend in FASTMOB_BACKENDS:
                    cases.append(Case("preprocessing", "fastmob", operation, size, backend))
                for library in comparison_libraries(operation):
                    cases.append(Case("preprocessing", library, operation, size))
    if args.include_motif:
        for size in motif_case_sizes(args):
            for backend in FASTMOB_BACKENDS:
                cases.append(Case("motif", "fastmob", "daily_motifs", size, backend))
    return [case for case in cases if case_matches_filters(case, args)]


def case_matches_filters(case: Case, args: argparse.Namespace) -> bool:
    if args.case_libraries and case.library not in args.case_libraries:
        return False
    return not (args.case_backends and (case.backend or "none") not in args.case_backends)


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or get_default_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "table_benchmark_checkpoints")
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
        write_json(partial_payload, output_dir / "table_benchmarks_partial.json")
        write_tables(partial_payload, output_dir / "tables_partial")

    payload = build_payload(args, results)
    json_path = output_dir / "table_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "table_benchmarks",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": sys.version,
            "platform": platform.platform(),
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],
            "data_path": str(args.data_path),
            "yjmob_data_path": str(yjmob_data_path(args)) if yjmob_data_path(args) else None,
            "sizes": args.sizes,
            "motif_sizes": args.motif_sizes,
            "iterations": args.iterations,
            "memory_method": "gnu_time_max_rss_minus_load_only_baseline",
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


def select_largest_size(rows: list[dict[str, Any]]) -> int | None:
    completed_sizes = [int(r["size"]) for r in rows if r.get("status") == "ok"]
    return max(completed_sizes) if completed_sizes else None


def row_map(rows: list[dict[str, Any]], suite: str) -> dict[tuple[str, str | None, str, int], dict[str, Any]]:
    return {
        (r["library"], r.get("backend"), r["operation"], int(r["size"])): r
        for r in rows
        if r.get("suite") == suite
    }


def best_comparison(
    operation: str,
    size: int,
    rows_by_key: dict[tuple[str, str | None, str, int], dict[str, Any]],
) -> tuple[str, dict[str, Any] | None]:
    candidates = [
        (library, rows_by_key.get((library, None, operation, size))) for library in comparison_libraries(operation)
    ]
    candidates = [(library, row) for library, row in candidates if row is not None]
    for wanted_statuses in ({"ok"}, {"timeout", "error"}, {"skipped"}):
        for library, row in candidates:
            if row.get("status") in wanted_statuses:
                return library, row
    for library in comparison_libraries(operation):
        row = rows_by_key.get((library, None, operation, size))
        if row is not None:
            return library, row
    return "n/a", None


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


def fmt_speedup(base: dict[str, Any] | None, fast: dict[str, Any] | None) -> str:
    if base is None or fast is None or base.get("status") != "ok" or fast.get("status") != "ok":
        return "n/a"
    base_s = base.get("minimum_seconds")
    fast_s = fast.get("minimum_seconds")
    if not isinstance(base_s, (int, float)) or not isinstance(fast_s, (int, float)) or fast_s <= 0:
        return "n/a"
    return f"{base_s / fast_s:.1f}x"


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


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    tables_dir.mkdir(parents=True, exist_ok=True)
    rows = payload.get("results", [])
    write_preprocessing_tables(rows, tables_dir)
    write_motif_tables(rows, tables_dir)


def write_preprocessing_tables(rows: list[dict[str, Any]], tables_dir: Path) -> None:
    prep_rows = [r for r in rows if r.get("suite") == "preprocessing"]
    size = select_largest_size(prep_rows)
    if size is None:
        return
    by_key = row_map(prep_rows, "preprocessing")
    table_rows = []
    for spec in prep_suite.PREPROCESSING_METRICS:
        operation = spec.name
        pandas_row = by_key.get(("fastmob", "pandas", operation, size))
        polars_row = by_key.get(("fastmob", "polars", operation, size))
        comp_lib, comp_row = best_comparison(operation, size, by_key)
        fast_for_speedup = polars_row if polars_row and polars_row.get("status") == "ok" else pandas_row
        table_rows.append(
            {
                "operation": operation,
                "input_output": INPUT_OUTPUT.get(operation, "Trajectory -> Result"),
                "comparison_library": comp_lib,
                "comparison_time_memory": fmt_pair(comp_row),
                "fastmob_pandas_time_memory": fmt_pair(pandas_row),
                "fastmob_polars_time_memory": fmt_pair(polars_row),
                "speedup": fmt_speedup(comp_row, fast_for_speedup),
            }
        )
    write_csv_rows(tables_dir / "preprocessing_postprocessing_table.csv", table_rows)
    write_latex_table(
        tables_dir / "preprocessing_postprocessing_table.tex",
        caption=f"Runtime and memory benchmark for pre-processing/post-processing operations at {size_label(size)} rows.",
        label="tab:preprocessing_postprocessing_benchmark",
        columns=[
            ("operation", "Operation"),
            ("input_output", "Input $\\rightarrow$ Output"),
            ("comparison_library", "Comparison"),
            ("comparison_time_memory", "Comparison s / MB"),
            ("fastmob_pandas_time_memory", "Fastmob pandas s / MB"),
            ("fastmob_polars_time_memory", "Fastmob polars s / MB"),
            ("speedup", "Speedup"),
        ],
        rows=table_rows,
        note=(
            "Memory is GNU /usr/bin/time -v maximum RSS minus an operation-specific "
            "load-only baseline in the same virtual environment. Timings are "
            "operation-only perf_counter measurements after input construction; cells "
            "marked n/a have no real comparison-library analogue or no available venv."
        ),
    )


def write_motif_tables(rows: list[dict[str, Any]], tables_dir: Path) -> None:
    motif_rows = [r for r in rows if r.get("suite") == "motif"]
    if not motif_rows:
        return
    by_key = row_map(motif_rows, "motif")
    sizes = sorted({int(r["size"]) for r in motif_rows}, key=lambda value: (value == FULL_SIZE, value))
    table_rows = []
    for size in sizes:
        pandas_row = by_key.get(("fastmob", "pandas", "daily_motifs", size))
        polars_row = by_key.get(("fastmob", "polars", "daily_motifs", size))
        table_rows.append(
            {
                "size": case_size_label(size),
                "fastmob_pandas": fmt_pair(pandas_row),
                "fastmob_polars": fmt_pair(polars_row),
            }
        )
    write_csv_rows(tables_dir / "motif_creation_table.csv", table_rows)
    write_latex_table(
        tables_dir / "motif_creation_table.tex",
        caption="Runtime and memory benchmark for daily motif creation on YJMob-backed inputs.",
        label="tab:motif_creation_benchmark",
        columns=[
            ("size", "Size"),
            ("fastmob_pandas", "Fastmob pandas s / MB"),
            ("fastmob_polars", "Fastmob polars s / MB"),
        ],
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


def write_latex_table(
    path: Path,
    *,
    caption: str,
    label: str,
    columns: list[tuple[str, str]],
    rows: list[dict[str, Any]],
    note: str,
) -> None:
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
    parser.add_argument("--case-suite", choices=["preprocessing", "motif"], default="preprocessing")
    parser.add_argument("--library", choices=LIBRARIES, default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--operation", default="filter")
    parser.add_argument("--size", type=int, default=4_000_000)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(DEFAULT_SIZES))
    parser.add_argument("--motif-sizes", type=int, nargs="+", default=list(DEFAULT_MOTIF_SIZES))
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--yjmob-data-path", type=Path, default=None)
    parser.add_argument("--yjmob-h3-resolution", type=int, default=9)
    parser.add_argument("--motif-dataset", choices=["yjmob", "brightkite"], default="yjmob")
    parser.add_argument("--motif-memory-method", choices=["memray", "rss_delta"], default="memray")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--operations", choices=[spec.name for spec in prep_suite.PREPROCESSING_METRICS], nargs="+")
    parser.add_argument("--case-libraries", choices=LIBRARIES, nargs="+", default=None)
    parser.add_argument("--case-backends", choices=[*FASTMOB_BACKENDS, "none"], nargs="+", default=None)
    parser.add_argument("--skip-preprocessing", dest="include_preprocessing", action="store_false", default=True)
    parser.add_argument("--skip-motif", dest="include_motif", action="store_false", default=True)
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
    parser.add_argument(
        "--case-timeout-seconds",
        type=float,
        default=1800.0,
        help="Maximum wall-clock seconds for each load-only or run subprocess.",
    )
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
