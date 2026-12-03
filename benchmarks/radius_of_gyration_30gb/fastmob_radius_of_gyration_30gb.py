"""fastmob.radius_of_gyration (eager polars) on the 30 GB GeoLife scale-up.

Input: ``--data-path`` (default ``datasets.DATA_DIR / "geolife_full_locid_30gb.csv"``), a synthetic
scale-up of GeoLife built by ``make_input.py`` in this directory.
"""
import argparse
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402


def load_points(path):
    """Read user/lat/lng; ``user`` is forced to String so replicated ids like ``000_1`` survive."""
    import polars as pl

    points = pl.read_csv(
        path,
        columns=['user', 'latitude', 'longitude'],
        schema_overrides={'user': pl.String, 'latitude': pl.Float64, 'longitude': pl.Float64},
        low_memory=False,
        rechunk=True,
    )
    # fastmob's trajectory API requires a datetime column; this metric does not use it.
    return points.with_columns(pl.lit(None, dtype=pl.Datetime).alias('datetime'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-path", type=Path, default=datasets.DATA_DIR / "geolife_full_locid_30gb.csv")
    args = parser.parse_args()
    if not args.data_path.exists():
        raise SystemExit(f"input {args.data_path} not found; build it with benchmarks/radius_of_gyration_30gb/make_input.py")
    import fastmob

    load_start = time.perf_counter_ns()
    points = load_points(args.data_path)
    load_seconds = (time.perf_counter_ns() - load_start) / 1e9

    process_start = time.perf_counter_ns()
    result = fastmob.radius_of_gyration(
        points,
        datetime_col='datetime',
        lat_col='latitude',
        lng_col='longitude',
        uid_col='user',
    )
    process_seconds = (time.perf_counter_ns() - process_start) / 1e9
    print(f'load_seconds={load_seconds:.3f}')
    print(f'process_seconds={process_seconds:.3f}')
    print(f'total_seconds={load_seconds + process_seconds:.3f}')
    print(f'users={result.height}')


if __name__ == "__main__":
    main()
