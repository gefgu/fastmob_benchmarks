"""fastmob.radius_of_gyration_lazy (polars scan_csv) on the 30 GB GeoLife scale-up.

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
scan = pl.scan_csv(
    path,
    has_header=True,
    schema_overrides={
        'user': pl.String,
        'check-in_time': pl.String,
        'latitude': pl.Float64,
        'longitude': pl.Float64,
        'location_id': pl.String,
    },
    ignore_errors=True,
)
# The metric does not use timestamps, but the trajectory API requires this column.
scan = scan.with_columns(pl.lit(None, dtype=pl.Datetime).alias('datetime'))
started = time.perf_counter_ns()
result = fastmob.radius_of_gyration_lazy(
    scan,
    datetime_col='datetime',
    lat_col='latitude',
    lng_col='longitude',
    uid_col='user',
)
elapsed = (time.perf_counter_ns() - started) / 1e9
with open('/proc/self/status') as status:
    peak_kib = next(int(line.split()[1]) for line in status if line.startswith('VmHWM:'))
print(f'input_bytes={path.stat().st_size}')
print(f'computation_seconds={elapsed:.3f}')
print(f'peak_rss_gib={peak_kib / 1024 / 1024:.3f}')
print(f'users={result.height}')
