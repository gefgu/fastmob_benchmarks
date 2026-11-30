"""One-time data prep for the MoveTK simplify benchmark's `data/geolife_4M.csv`.

Same situation as `../../outliers/movetk_cpp/prepare_data.py` (see that
file's docstring): the file was never committed and no prep script for it
was found, so this reconstructs it from the schema `simplify_baseline.cpp`/
`simplify_douglas_peucker.cpp`/`simplify_chan_chin.cpp`/`simplify_imai_iri.cpp`
hand-parse: `uid,row_index,x_km,y_km` -- already projected to local planar
kilometre coordinates ("already projected ... the same way fastmob's own
project_local_planar_km does", per `run_benchmarks.py`'s module docstring),
NOT raw WGS84 like the outliers variant.

Projection matches fastmob-core's `project_local_planar_km`
(`fastmob-core/src/utils/haversine.rs`) exactly, computed **per user** (each
user's own mean latitude as projection reference), since that is how every
fastmob simplify_* caller uses it (per-user trajectory slices, not one
global reference):
    mean_lat_rad = mean(latitudes in radians) over that user's rows
    x_km = EARTH_RADIUS_KM * lng_rad * cos(mean_lat_rad)
    y_km = EARTH_RADIUS_KM * lat_rad
    EARTH_RADIUS_KM = 6371.0088

Source: the first 4,000,000 rows of `data/geolife_sorted_full.csv` (same
slice `../../outliers/movetk_cpp/prepare_data.py` uses, for a consistent
comparison base across the two MoveTK suites).

Run once, untimed (needs `data/geolife_sorted_full.csv`, built by
`scripts/build_derived_data.py`):
    python benchmarks/simplify/movetk_cpp/prepare_data.py [--source CSV] [--out CSV]
"""
import argparse
import sys
import math
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

SOURCE = datasets.GEOLIFE_SORTED_FULL
OUT = HERE / "data" / "geolife_4M.csv"
SIZE = 4_000_000
EARTH_RADIUS_KM = 6371.0088


def project_group(g: pd.DataFrame) -> pd.DataFrame:
    lat_rad = np.radians(g["latitude"].to_numpy())
    lon_rad = np.radians(g["longitude"].to_numpy())
    mean_lat_rad = lat_rad.mean()
    x_km = EARTH_RADIUS_KM * lon_rad * math.cos(mean_lat_rad)
    y_km = EARTH_RADIUS_KM * lat_rad
    return pd.DataFrame({"x_km": x_km, "y_km": y_km}, index=g.index)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=SOURCE, help="geolife_sorted_full.csv")
    parser.add_argument("--out", type=Path, default=OUT, help="Output CSV")
    args = parser.parse_args(argv)
    source, out_path = args.source, args.out
    if not source.is_file():
        raise SystemExit(f"{source} not found; run scripts/fetch_data.sh --full (or scripts/build_derived_data.py) first")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"Reading {source}...")
    df = pd.read_csv(source, nrows=SIZE)
    print(f"Loaded {len(df):,} rows")

    projected = df.groupby("user", sort=False, group_keys=False).apply(project_group)
    out = pd.DataFrame(
        {
            "uid": df["user"],
            "row_index": range(len(df)),
            "x_km": projected["x_km"],
            "y_km": projected["y_km"],
        }
    )
    out.to_csv(out_path, index=False)
    print(f"Wrote {out_path} ({len(out):,} rows)")


if __name__ == "__main__":
    main()
