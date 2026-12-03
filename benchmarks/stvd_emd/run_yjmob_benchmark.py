"""Reproducible STVD construction and EMD benchmark on YJMob100K.

Run this script once from a baseline fastmob checkout and once from the
optimized checkout. Pass the baseline JSON to the second run to produce a
before/after Markdown report. Input preparation is deliberately excluded from
timings; only ``build_stvd`` and ``stvd_emd`` are measured.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable


ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import datasets as common_datasets  # noqa: E402
from benchmarks._common import measure as common_measure  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402


def _git_sha(repo: Path) -> str | None:
    try:
        return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def _measure(call: Callable[[], Any], runs: int) -> tuple[Any, dict[str, float]]:
    """Protocol timing (METHODOLOGY.md section 3): one warm-up, ``runs`` timed calls, mean reported.

    The operations are pure functions of prepared frames, so the input is reused; min/median/max are kept for the
    before/after report. Memory is not measured: this is a two-build regression tool, not a cross-library table.
    """
    times, warmup, result = common_measure.time_calls(lambda _value: call(), None, iterations=runs, fresh_input=False)
    summary = common_measure.summarize_times(times)
    return result, {
        "average_seconds": summary["average_seconds"],
        "stdev_seconds": summary["stdev_seconds"],
        "warmup_seconds": warmup,
        "min_seconds": min(times),
        "median_seconds": statistics.median(times),
        "max_seconds": max(times),
        "times_seconds": times,
    }


def _time_bin_30m(value: str) -> str:
    hours, minutes = map(int, value.split(":"))
    return f"{hours:02d}:{(minutes // 30) * 30:02d}"


def _prepare(data_path: Path, rows: int):
    import polars as pl

    frame = pl.read_parquet(data_path).head(rows).select(["uid", "timestamp", "lat", "lon"])
    # The benchmark's location catalogue is a deterministic 0.1° grid. It
    # leaves build_stvd's 10-minute semantics unchanged; only EMD inputs are
    # subsequently coarsened from 10 to 30 minutes.
    frame = frame.with_columns(
        pl.col("lat").round(1).alias("center_lat"),
        pl.col("lon").round(1).alias("center_lng"),
    ).with_columns(
        (pl.col("center_lat").cast(pl.String) + pl.lit(":") + pl.col("center_lng").cast(pl.String)).alias(
            "location_id"
        ),
        pl.col("timestamp").alias("started_at"),
        (pl.col("timestamp") + pl.duration(minutes=30)).alias("finished_at"),
    )
    locations = frame.select(["location_id", "center_lat", "center_lng"]).unique(maintain_order=True)
    split_at = frame.get_column("timestamp").sort()[len(frame) // 2]
    left = frame.filter(pl.col("timestamp") <= split_at)
    right = frame.filter(pl.col("timestamp") > split_at)
    return left, right, locations


def _coarsen(stvd):
    import polars as pl

    return (
        stvd.with_columns(pl.col("time_bin").map_elements(_time_bin_30m, return_dtype=pl.String))
        .group_by(["location_id", "time_bin", "center_lat", "center_lng"])
        .agg(pl.col("mean_volume").sum())
        .sort(["location_id", "time_bin"])
    )


def _comparison_markdown(baseline: dict[str, Any], current: dict[str, Any]) -> str:
    lines = [
        f"# YJMob {current['input_rows']:,}-row STVD before/after",
        "",
        "| Operation | Before median (s) | After median (s) | Speedup |",
        "|---|---:|---:|---:|",
    ]
    for key in ("build_left", "build_right", "emd"):
        before = baseline["timings"][key]["median_seconds"]
        after = current["timings"][key]["median_seconds"]
        lines.append(f"| {key} | {before:.6f} | {after:.6f} | {before / after:.2f}× |")
    lines.extend(
        [
            "",
            f"- Input rows: {current['input_rows']:,}",
            f"- STVD cells: {current['stvd_cells']['left']:,} / {current['stvd_cells']['right']:,}",
            f"- Coarsened EMD cells: {current['emd_cells']['left']:,} / {current['emd_cells']['right']:,}",
            f"- Dense cost matrix: {current['emd_cells']['left'] * current['emd_cells']['right']:,} f32 entries",
            f"- Baseline SHA: {baseline.get('fastmob_sha') or 'unknown'}",
            f"- Optimized SHA: {current.get('fastmob_sha') or 'unknown'}",
        ]
    )
    return "\n".join(lines) + "\n"


@campaign_entrypoint
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-path", type=Path, default=common_datasets.yjmob_path())
    parser.add_argument("--rows", type=int, default=1_000_000)
    parser.add_argument("--runs", type=int, default=5)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument(
        "--core-extension",
        type=Path,
        help="Optional freshly built fastmob extension (.so) to benchmark without installing it.",
    )
    args = parser.parse_args()
    if not args.data_path.is_file():
        raise SystemExit(f"YJMob parquet not found: {args.data_path}")
    if args.core_extension:
        spec = importlib.util.spec_from_file_location("fastmob._core", args.core_extension)
        if spec is None or spec.loader is None:
            raise SystemExit(f"cannot load extension: {args.core_extension}")
        core = importlib.util.module_from_spec(spec)
        sys.modules["fastmob._core"] = core
        spec.loader.exec_module(core)

    import fastmob
    from fastmob.core import Locations, Staypoints
    from fastmob.measures.collective import build_stvd
    from fastmob.measures.evaluation import stvd_emd

    left, right, catalogue = _prepare(args.data_path, args.rows)
    locations = Locations(catalogue, scope="global")
    left_stays = Staypoints(left)
    right_stays = Staypoints(right)
    stvd_left, build_left = _measure(lambda: build_stvd(left_stays, locations), args.runs)
    stvd_right, build_right = _measure(lambda: build_stvd(right_stays, locations), args.runs)
    emd_left, emd_right = _coarsen(stvd_left), _coarsen(stvd_right)
    _, emd = _measure(lambda: stvd_emd(emd_left, emd_right), args.runs)
    result = {
        "fastmob_sha": _git_sha(Path(fastmob.__file__).resolve().parents[1]),
        "python": sys.version,
        "platform": platform.platform(),
        "host": common_metadata.host_provenance(),
        "provenance": common_metadata.child_provenance(["fastmob", "polars", "numpy"]),
        "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
        "input_rows": args.rows,
        "coarsening": {"spatial_grid_degrees": 0.1, "emd_time_bin_minutes": 30},
        "stvd_cells": {"left": len(stvd_left), "right": len(stvd_right)},
        "emd_cells": {"left": len(emd_left), "right": len(emd_right)},
        "timings": {"build_left": build_left, "build_right": build_right, "emd": emd},
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if args.baseline:
        baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
        args.output.with_suffix(".md").write_text(_comparison_markdown(baseline, result), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
