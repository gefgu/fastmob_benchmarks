"""RECAST social-relationship classification benchmark against real YJMob100K data.

Measures `fastmob.social.recast_from_staypoints` (nightly branch) across a
fixed-row-count sweep sliced directly off the YJMob100K parquet (not per-user
subsampling), comparing fastmob's pandas and polars backends. There is no
comparison-library analogue for RECAST (it is a novel classifier), so unlike
`../jump_lengths` or `../trajectory_hierarchy` this only ever has two library
columns.

Self-contained rather than cross-imported from `../../fastmob/benchmarks`
(see `../trajectory_hierarchy/utils.py`'s docstring for why every benchmark
in this repo runs standalone through its own library's interpreter). Run
through a fastmob nightly build's interpreter, e.g.:

    /mnt/raid5/gustavo/fastmob/.venv/bin/python \
        benchmarks/social_recast/run_recast_benchmark.py --rows 1000000

Per row-count case, the untimed input-construction step builds one daily
event-graph input: H3-cell location assignment (`fastmob.preprocessing.
latlng_to_h3`), sorted by (uid, timestamp), with each row's `finished_at`
taken from the same user's next ping (or +30 minutes for a user's last ping
in the slice). That yields the `Staypoints`/global `Locations` pair RECAST
requires. Only `recast_from_staypoints` itself is timed.

**Scaling caution, carried over from `../../fastmob/benchmarks/
collective_yjmob_large_scale.py`'s own finding**: YJMob100K's day-level
co-presence structure is extremely dense (that benchmark saw average degree
grow roughly quadratically with user count on the older contact-network
API). RECAST's own daily event graphs are a different construction (built
from actual encounter-interval overlap at a location, not raw day+cell
co-presence, and gated by `min_minutes_for_encounter`), but a similar
density risk applies at large row counts on this dataset -- watch wall time
closely when sweeping past 10M rows rather than assuming linear scaling.

Dataset: 100,000 users, ~111.5M rows, real WGS84 coordinates, 75 days. The
parquet itself (~572 MB) lives at `../../data/raw/yjmob_wgs84_simple.parquet`
in this repo (see `../../README.md`); override via --data-path if needed.
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
import sys
import time
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / "yjmob_wgs84_simple.parquet"
RESULTS_DIR = HERE / "results"

DEFAULT_ROWS = [100_000, 1_000_000, 10_000_000, 100_000_000]
H3_RESOLUTION = 9
FULL_ROWS = -1


def size_label(n: int) -> str:
    if n == FULL_ROWS:
        return "full"
    if n >= 1_000_000 and n % 1_000_000 == 0:
        return f"{n // 1_000_000}M"
    if n >= 1_000 and n % 1_000 == 0:
        return f"{n // 1_000}k"
    return str(n)


def summarize_times(times: list[float]) -> dict[str, float | None]:
    if not times:
        return {"average_seconds": None, "minimum_seconds": None}
    return {"average_seconds": sum(times) / len(times), "minimum_seconds": min(times)}


def write_json(payload: dict[str, Any], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return output_path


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


def benchmark_recast(
    data_path: Path,
    rows: int,
    backend: str,
    iterations: int,
    *,
    h3_resolution: int = H3_RESOLUTION,
    min_minutes_for_encounter: int = 5,
    p_rnd: float = 1e-3,
    random_replicates: int = 5,
    seed: int = 42,
) -> dict[str, Any]:
    from fastmob.social import recast_from_staypoints

    build_start = time.perf_counter()
    prepared = build_recast_input(data_path, rows, backend, h3_resolution)
    build_seconds = time.perf_counter() - build_start
    staypoints, locations = prepared["staypoints"], prepared["locations"]

    times: list[float] = []
    result = None
    for _ in range(iterations):
        start = time.perf_counter()
        result = recast_from_staypoints(
            staypoints,
            locations,
            min_minutes_for_encounter=min_minutes_for_encounter,
            p_rnd=p_rnd,
            random_replicates=random_replicates,
            seed=seed,
        )
        times.append(time.perf_counter() - start)

    n_rows = prepared["n_rows"]
    stats = summarize_times(times)
    rows_per_second = n_rows / stats["average_seconds"] if stats["average_seconds"] else None
    return {
        "benchmark": "recast_from_staypoints",
        "backend": backend,
        "rows": rows,
        "n_rows": n_rows,
        "size_label": size_label(rows),
        "n_locations": prepared["n_locations"],
        "time_steps": result.time_steps if result is not None else 0,
        "edge_count": len(result.classes) if result is not None else 0,
        "build_seconds": build_seconds,
        **stats,
        "rows_per_second": rows_per_second,
    }


def tex_escape(value: Any) -> str:
    return (
        str(value)
        .replace("\\", r"\textbackslash{}")
        .replace("&", r"\&")
        .replace("%", r"\%")
        .replace("$", r"\$")
        .replace("#", r"\#")
        .replace("_", r"\_")
    )


def write_csv_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_latex_table(
    path: Path, *, caption: str, label: str, columns: list[tuple[str, str]], rows: list[dict[str, Any]], note: str
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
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


def fmt_seconds(row: dict[str, Any] | None) -> str:
    if row is None or row.get("average_seconds") is None:
        return "n/a"
    return f"{row['average_seconds']:.4f}"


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
                "fastmob_pandas_seconds": fmt_seconds(pandas_row),
                "fastmob_polars_seconds": fmt_seconds(polars_row),
            }
        )
    write_csv_rows(results_dir / "social_recast_benchmark.csv", table_rows)
    write_latex_table(
        results_dir / "social_recast_benchmark.tex",
        caption="Runtime benchmark for RECAST social-relationship classification on YJMob-backed inputs.",
        label="tab:social_recast_benchmark",
        columns=[
            ("size", "Size"),
            ("fastmob_pandas_seconds", "Fastmob pandas s"),
            ("fastmob_polars_seconds", "Fastmob polars s"),
        ],
        rows=table_rows,
        note=(
            "Timings are the average across iterations, profiler-free, operation-only "
            "perf_counter measurements of recast_from_staypoints after input construction "
            "(H3 location assignment and Staypoints/global-Locations framing); there is no "
            "comparison-library analogue for RECAST."
        ),
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--rows", type=int, nargs="+", default=DEFAULT_ROWS)
    parser.add_argument("--backend", choices=["pandas", "polars", "both"], default="both")
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--h3-resolution", type=int, default=H3_RESOLUTION)
    parser.add_argument("--min-minutes-for-encounter", type=int, default=5)
    parser.add_argument("--p-rnd", type=float, default=1e-3)
    parser.add_argument("--random-replicates", type=int, default=5)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--results-dir", type=Path, default=RESULTS_DIR)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if not args.data_path.is_file():
        print(f"skipped: YJMob100K parquet not found at {args.data_path} (pass --data-path)")
        return 0

    try:
        import fastmob  # noqa: F401
    except ImportError:
        print(
            "skipped: 'fastmob' is not importable in this interpreter -- run this script "
            "through a fastmob nightly build's own .venv (see module docstring)"
        )
        return 0

    backends = ["pandas", "polars"] if args.backend == "both" else [args.backend]
    results = []
    for rows in sorted(args.rows, key=lambda value: (value == FULL_ROWS, value)):
        for backend in backends:
            print(f"Benchmarking recast_from_staypoints: rows={size_label(rows)}, backend={backend}...", flush=True)
            result = benchmark_recast(
                args.data_path,
                rows,
                backend,
                args.iterations,
                h3_resolution=args.h3_resolution,
                min_minutes_for_encounter=args.min_minutes_for_encounter,
                p_rnd=args.p_rnd,
                random_replicates=args.random_replicates,
                seed=args.seed,
            )
            results.append(result)
            print(
                f"  size={result['size_label']:>6} backend={backend:<7} rows={result['n_rows']:>10} "
                f"edges={result['edge_count']:>8} build_s={result['build_seconds']:.4f} "
                f"avg_seconds={result['average_seconds']:.4f}",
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
            "python_version": sys.version,
            "platform": platform.platform(),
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
