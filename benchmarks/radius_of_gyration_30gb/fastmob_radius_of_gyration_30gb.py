import time
import polars as pl
import fastmob

path = 'data/geolife_full_locid_30gb.csv'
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
