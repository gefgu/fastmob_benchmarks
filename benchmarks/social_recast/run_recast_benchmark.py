"""RECAST social-relationship classification benchmark against real YJMob100K data.

Measures `fastmob.social.recast_from_staypoints` (nightly branch) across a
fixed-row-count sweep sliced directly off the YJMob100K parquet (not per-user
subsampling), comparing fastmob's pandas and polars backends. There is no
comparison-library analogue for RECAST (it is a novel classifier), so unlike
`../jump_lengths` or `../trajectory_hierarchy` this only ever has two library
columns.

Run it through the fastmob interpreter (``scripts/setup_env.sh`` creates ``.venv``;
``$FASTMOB_PYTHON`` overrides it), e.g.:

    $FASTMOB_PYTHON benchmarks/social_recast/run_recast_benchmark.py --rows 1000000

Per row-count case, the untimed input-construction step builds one daily
event-graph input: H3-cell location assignment (`fastmob.preprocessing.
latlng_to_h3`), sorted by (uid, timestamp), with each row's `finished_at`
taken from the same user's next ping (or +30 minutes for a user's last ping
in the slice). That yields the `Staypoints`/global `Locations` pair RECAST
requires. Only `recast_from_staypoints` itself is timed.

**Scaling caution**: YJMob100K's day-level co-presence structure is extremely
dense (average degree grows roughly quadratically with user count in a
day+cell co-presence contact network). RECAST's daily event graphs are a
different construction (built from actual encounter-interval overlap at a
location, gated by `min_minutes_for_encounter`), but a similar density risk
applies at large row counts on this dataset -- watch wall time closely when
sweeping past 10M rows rather than assuming linear scaling.

Dataset: 100,000 users, ~111.5M rows, real WGS84 coordinates, 75 days. The
parquet (~572 MB) is a manual download, expected at
`<data>/raw/yjmob_wgs84_simple.parquet` (`benchmarks._common.datasets.yjmob_path()`;
override with `$FASTMOB_YJMOB_DATA_PATH` or --data-path).
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import datasets as common_datasets  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common.sysinfo import build_env_slug  # noqa: E402
from benchmarks._common.output import FULL_SIZE, size_label, write_csv_rows, write_json, write_latex_table  # noqa: E402

RESULT_MARKER = "__FASTMOB_RECAST_BENCH_RESULT__="
DEFAULT_DATA_PATH = common_datasets.yjmob_path()
RESULTS_DIR = HERE / "results"

DEFAULT_ROWS = [100_000, 1_000_000, 10_000_000, 100_000_000]
H3_RESOLUTION = 9
FULL_ROWS = FULL_SIZE


def _load_recast_frames(data_path: Path, rows: int, h3_resolution: int) -> tuple[Any, Any]:
    import polars as pl
    from fastmob.preprocessing import latlng_to_h3

    scan = pl.scan_parquet(data_path).select(["uid", "timestamp", "lat", "lon"])
    df = scan.collect() if rows == FULL_ROWS else scan.head(rows).collect()
    df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
    df = latlng_to_h3(df, resolution=h3_resolution, output_col="location_id")
    df = df.sort(["uid", "timestamp"])
    df = df.with_columns(
        pl.col("timestamp")
        .shift(-1)
        .over("uid")
        .fill_null(pl.col("timestamp") + pl.duration(minutes=30))
        .alias("finished_at")
    ).rename({"timestamp": "started_at"})
    staypoints_df = df.select(["uid", "lat", "lon", "started_at", "finished_at", "location_id"])
    locations_df = df.group_by("location_id").agg(
        pl.col("lat").mean().alias("center_lat"), pl.col("lon").mean().alias("center_lng")
    )
    return staypoints_df, locations_df


def build_recast_input(data_path: Path, rows: int, backend: str, h3_resolution: int) -> dict[str, Any]:
    from fastmob.core import Locations, Staypoints

    staypoints_df, locations_df = _load_recast_frames(data_path, rows, h3_resolution)
    n_rows = len(staypoints_df)
    n_locations = len(locations_df)
    if backend == "pandas":
        staypoints_df = staypoints_df.to_pandas()
        locations_df = locations_df.to_pandas()

    staypoints = Staypoints(staypoints_df)
    locations = Locations(locations_df, scope="global")
    return {"staypoints": staypoints, "locations": locations, "n_rows": n_rows, "n_locations": n_locations}


def run_child(args: argparse.Namespace) -> int:
    """One (rows, backend) case, one pass (``--child-mode run|memory``); see METHODOLOGY.md."""
    try:
        from fastmob.social import recast_from_staypoints

        build_start = time.perf_counter_ns()
        prepared = build_recast_input(args.data_path, args.rows[0], args.backend, args.h3_resolution)
        build_seconds = (time.perf_counter_ns() - build_start) / 1e9
        staypoints, locations = prepared["staypoints"], prepared["locations"]
        last: list[Any] = [None]

        def call(_value: Any) -> Any:
            last[0] = recast_from_staypoints(
                staypoints, locations, min_minutes_for_encounter=args.min_minutes_for_encounter,
                p_rnd=args.p_rnd, random_replicates=args.random_replicates, seed=args.seed,
            )
            return last[0]

        # recast_from_staypoints is a pure function of the prepared objects, so the input is reused (recorded).
        payload = common_runner.child_payload(
            args.child_mode, call, iterations=args.iterations, fresh_input=False, rows=prepared["n_rows"],
            packages=["fastmob", "polars", "pandas", "numpy"],
        )
        result = last[0]
        payload.update(
            n_rows=prepared["n_rows"], n_locations=prepared["n_locations"], build_seconds=build_seconds,
            time_steps=result.time_steps if result is not None else 0,
            edge_count=len(result.classes) if result is not None else 0,
        )
        print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True, default=str)}")
    except Exception as exc:  # noqa: BLE001
        print(f"{RESULT_MARKER}{json.dumps(common_runner.error_payload(exc))}")
    return 0


def benchmark_recast(rows: int, backend: str, args: argparse.Namespace) -> dict[str, Any]:
    """Parent: two child processes (timing, then memory) for one case."""
    def build_cmd(mode: str) -> list[str]:
        cmd = [
            sys.executable, str(Path(__file__).resolve()), "--child-mode", mode, "--rows", str(rows),
            "--backend", backend, "--iterations", str(args.iterations), "--data-path", str(args.data_path),
            "--h3-resolution", str(args.h3_resolution),
            "--min-minutes-for-encounter", str(args.min_minutes_for_encounter), "--p-rnd", str(args.p_rnd),
            "--random-replicates", str(args.random_replicates), "--seed", str(args.seed),
        ]
        return cmd

    run, mem = common_runner.two_pass(
        build_cmd, RESULT_MARKER, timeout=args.case_timeout_seconds,
        env=common_runner.child_env(None, args.threads), cwd=REPO_ROOT,
    )
    child = run.get("child", {})
    fields = common_runner.result_fields(run, mem, threads=args.threads, python=sys.executable)
    average = fields["average_seconds"]
    n_rows = child.get("n_rows")
    return {
        "benchmark": "recast_from_staypoints",
        "backend": backend,
        "rows": rows,
        "n_rows": n_rows,
        "size_label": size_label(rows),
        "n_locations": child.get("n_locations"),
        "time_steps": child.get("time_steps"),
        "edge_count": child.get("edge_count"),
        "build_seconds": child.get("build_seconds"),
        **fields,
        "rows_per_second": n_rows / average if (average and n_rows) else None,
    }


def recast_cell(row: dict[str, Any] | None) -> str:
    if row is None:
        return "n/a"
    if row.get("status") == "timeout":
        return ">timeout"
    if row.get("average_seconds") is None:
        return "n/a"
    memory = row.get("operation_memory_mb")
    memory_text = f"{memory:.1f}" if isinstance(memory, (int, float)) else "n/a"
    return f"{row['average_seconds']:.4f} / {memory_text}"


def write_recast_tables(results: list[dict[str, Any]], results_dir: Path) -> None:
    by_key = {(r["backend"], r["rows"]): r for r in results}
    sizes = sorted({r["rows"] for r in results}, key=lambda value: (value == FULL_ROWS, value))
    table_rows = []
    for rows in sizes:
        pandas_row = by_key.get(("pandas", rows))
        polars_row = by_key.get(("polars", rows))
        table_rows.append(
            {
                "size": size_label(rows),
                "fastmob_pandas_seconds": recast_cell(pandas_row),
                "fastmob_polars_seconds": recast_cell(polars_row),
            }
        )
    write_csv_rows(results_dir / "social_recast_benchmark.csv", table_rows)
    write_latex_table(
        results_dir / "social_recast_benchmark.tex",
        caption="Runtime benchmark for RECAST social-relationship classification on YJMob-backed inputs.",
        label="tab:social_recast_benchmark",
        columns=[
            ("size", "Size"),
            ("fastmob_pandas_seconds", "Fastmob pandas s / MB"),
            ("fastmob_polars_seconds", "Fastmob polars s / MB"),
        ],
        rows=table_rows,
        note=(
            "Cells: mean seconds / peak-RSS increase in MB for recast_from_staypoints after input "
            "construction (H3 assignment, Staypoints/global-Locations framing); >timeout: exceeded the case "
            "limit. There is no comparison-library analogue for RECAST."
        ),
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--rows", type=int, nargs="+", default=DEFAULT_ROWS)
    parser.add_argument("--backend", choices=["pandas", "polars", "both"], default="both")
    parser.add_argument("--child-mode", choices=["run", "memory"], default=None)
    parser.add_argument("--case-timeout-seconds", type=float, default=common_runner.DEFAULT_CHILD_TIMEOUT)
    parser.add_argument("--h3-resolution", type=int, default=H3_RESOLUTION)
    parser.add_argument("--min-minutes-for-encounter", type=int, default=5)
    parser.add_argument("--p-rnd", type=float, default=1e-3)
    parser.add_argument("--random-replicates", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--results-dir", type=Path, default=None)
    common_runner.add_protocol_args(parser)
    parser.add_argument("--list-cases", action="store_true", help="List planned cases and exit")
    return parser.parse_args(argv)


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        return common_runner.show_case_list([{"library": "fastmob", "operation": "recast_from_staypoints", "size": rows, "backend": backend} for rows in sorted(args.rows, key=lambda value: (value == FULL_ROWS, value)) for backend in (("pandas", "polars") if args.backend == "both" else (args.backend,))])
    if args.child_mode:
        return run_child(args)
    if args.results_dir is None:
        args.results_dir = RESULTS_DIR / build_env_slug(library="fastmob", threads=args.threads)

    if not args.data_path.is_file():
        print(f"skipped: YJMob100K parquet not found at {args.data_path} (pass --data-path)")
        return 0

    try:
        import fastmob  # noqa: F401
    except ImportError:
        print(
            "skipped: 'fastmob' is not importable in this interpreter -- run this script "
            "through the fastmob interpreter (see module docstring)"
        )
        return 0

    backends = ["pandas", "polars"] if args.backend == "both" else [args.backend]
    results = []
    for rows in sorted(args.rows, key=lambda value: (value == FULL_ROWS, value)):
        for backend in backends:
            print(f"Benchmarking recast_from_staypoints: rows={size_label(rows)}, backend={backend}...", flush=True)
            result = benchmark_recast(rows, backend, args)
            results.append(result)
            avg, mem = result["average_seconds"], result["operation_memory_mb"]
            print(
                f"  size={result['size_label']:>6} backend={backend:<7} status={result['status']} "
                f"avg_seconds={avg if avg is None else round(avg, 4)} memory_mb={mem if mem is None else round(mem, 1)}",
                flush=True,
            )

    payload = {
        "metadata": {
            "benchmark": "social.recast_from_staypoints",
            "dataset": "yjmob100k",
            "h3_resolution": args.h3_resolution,
            "min_minutes_for_encounter": args.min_minutes_for_encounter,
            "p_rnd": args.p_rnd,
            "random_replicates": args.random_replicates,
            "seed": args.seed,
            "data_path": str(args.data_path),
            "python_version_driver": sys.version,
            "platform": platform.platform(),
            "host": common_metadata.host_provenance(),
            "iterations": args.iterations,
            "threads": args.threads,
            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
            "memory_method": common_runner.MEMORY_METHOD_NAME,
            "fresh_input_per_call": False,
        },
        "results": results,
    }

    output_path = args.output or (args.results_dir / "social_recast_benchmark.json")
    write_json(payload, output_path)
    print(f"Wrote {output_path}")

    write_recast_tables(results, args.results_dir)
    print(f"Wrote tables under {args.results_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
