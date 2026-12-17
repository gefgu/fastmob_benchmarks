# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.3.5", "pandas==2.3.3", "pyarrow==24.0.0", "pyproj==3.7.2", "shapely==2.1.2"]
# ///
"""Convert the raw YJMob100K grid CSV into the WGS84 parquet the suites read.

    uv run scripts/convert_yjmob.py yjmob100k-dataset1.csv.gz data/raw/yjmob_wgs84_simple.parquet

The download is manual (scripts/data_manifest.json). The dependencies above live in their own
environment so the locked benchmark environments do not change.

YJMob100K publishes anonymised 500 m grid cells. The georeferencing below is a reconstruction, not
part of the dataset: the origin was fitted to the coastline. It reproduces the parquet the earlier
benchmarks used (columns uid, timestamp, lat, lon, d, t).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import shapely
from pyproj import Transformer

BASE_DATE = pd.Timestamp("2019-09-15")  # day d=0, a Sunday
SLOT_MINUTES = 30
X_REFERENCE, Y_REFERENCE = 85.65036401879962, 122.90786348379467  # ping-weighted means of dataset 1
STEP_METRES = 500.0
X_STRETCH, Y_STRETCH = 1.1, 0.9
ANCHOR_X_2449, ANCHOR_Y_2449 = -22110.0, -98450.0  # JGD2000 plane zone VII, fitted to the coastline


def cell_centres(cells: pd.DataFrame) -> pd.DataFrame:
    """WGS84 centroid of each grid cell, for columns x and y."""
    # The published axes are swapped relative to east and north.
    metric_x = ANCHOR_X_2449 + (cells["y"].to_numpy() - X_REFERENCE) / X_STRETCH * STEP_METRES
    metric_y = ANCHOR_Y_2449 + (cells["x"].to_numpy() - Y_REFERENCE) / Y_STRETCH * STEP_METRES
    half = STEP_METRES / 2
    corners = np.array([(-half, -half), (half, -half), (half, half), (-half, half), (-half, -half)])
    rings = np.stack([metric_x, metric_y], axis=1)[:, None, :] + corners[None, :, :]
    to_wgs84 = Transformer.from_crs(2449, 4326, always_xy=True)
    lon, lat = to_wgs84.transform(rings[..., 0], rings[..., 1])
    centroids = shapely.centroid(shapely.polygons(np.stack([lon, lat], axis=2)))
    return cells.assign(lat=shapely.get_y(centroids), lon=shapely.get_x(centroids))


def convert(frame: pd.DataFrame) -> pd.DataFrame:
    missing = {"uid", "d", "t", "x", "y"} - set(frame.columns)
    if missing:
        raise ValueError(f"raw YJMob columns missing: {sorted(missing)}")
    centres = cell_centres(frame[["x", "y"]].drop_duplicates())
    lookup = centres.set_index(["x", "y"]).loc[pd.MultiIndex.from_frame(frame[["x", "y"]])]
    timestamp = BASE_DATE + pd.to_timedelta(frame["d"], unit="D") + pd.to_timedelta(frame["t"] * SLOT_MINUTES, unit="m")
    return pd.DataFrame({
        "uid": frame["uid"].to_numpy(), "timestamp": timestamp.to_numpy().astype("datetime64[us]"),
        "lat": lookup["lat"].to_numpy(), "lon": lookup["lon"].to_numpy(),
        "d": frame["d"].to_numpy(), "t": frame["t"].to_numpy(),
    })


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="yjmob100k-dataset1.csv.gz")
    parser.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    if args.output.exists():
        parser.error(f"{args.output} exists; refusing to overwrite it")
    result = convert(pd.read_csv(args.source))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_name(args.output.name + ".part")
    pq.write_table(pa.Table.from_pandas(result, preserve_index=False), temporary, compression="zstd", row_group_size=1_000_000)
    temporary.rename(args.output)
    print(f"{len(result)} rows -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
