import time
from pathlib import Path
import polars as pl
import fastmob

path = Path('data/geolife_full_locid_30gb.csv')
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
started = time.perf_counter()
result = fastmob.radius_of_gyration_lazy(
    scan,
    datetime_col='datetime',
    lat_col='latitude',
    lng_col='longitude',
    uid_col='user',
)
elapsed = time.perf_counter() - started
with open('/proc/self/status') as status:
    peak_kib = next(int(line.split()[1]) for line in status if line.startswith('VmHWM:'))
print(f'input_bytes={path.stat().st_size}')
print(f'computation_seconds={elapsed:.3f}')
print(f'peak_rss_gib={peak_kib / 1024 / 1024:.3f}')
print(f'users={result.height}')
