"""fastmob.radius_of_gyration (eager polars) on the 30 GB GeoLife scale-up.

Input: ``--data-path`` (default ``datasets.DATA_DIR / "geolife_full_locid_30gb.csv"``), a synthetic
scale-up of GeoLife built by ``make_input.py`` in this directory.
"""
import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data-path", type=Path, default=datasets.DATA_DIR / "geolife_full_locid_30gb.csv")
args = parser.parse_args()
if not args.data_path.exists():
    raise SystemExit(f"input {args.data_path} not found; build it with benchmarks/radius_of_gyration_30gb/make_input.py")

import time
import polars as pl
import fastmob

path = args.data_path
load_start = time.perf_counter()
points = pl.read_csv(
    path,
    columns=['user', 'latitude', 'longitude'],
    schema_overrides={'latitude': pl.Float64, 'longitude': pl.Float64},
    ignore_errors=True,
    low_memory=False,
    rechunk=True,
)
# fastmob's trajectory API requires a datetime column; this metric does not use it.
points = points.with_columns(pl.lit(None, dtype=pl.Datetime).alias('datetime'))
load_seconds = time.perf_counter() - load_start

process_start = time.perf_counter()
result = fastmob.radius_of_gyration(
    points,
    datetime_col='datetime',
    lat_col='latitude',
    lng_col='longitude',
    uid_col='user',
)
process_seconds = time.perf_counter() - process_start
print(f'load_seconds={load_seconds:.3f}')
print(f'process_seconds={process_seconds:.3f}')
print(f'total_seconds={load_seconds + process_seconds:.3f}')
print(f'users={result.height}')
