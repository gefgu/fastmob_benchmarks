"""One-time data prep for the MoveTK outliers benchmark's `data/geolife_4M.csv`.

This file was never committed (data/ is gitignored) and, as far as could be
found, no prep script for it was committed either -- the original Xeon
session that produced `results/intel_xeon_silver_4316_40c/` must have
generated it by hand and not saved the step. Reconstructed here from the
exact schema `outliers_baseline.cpp`/`outliers_greedy.cpp`/`outliers_zheng.cpp`
hand-parse (`src/outliers_baseline.cpp`'s `Row` struct and header comment):
`uid,row_index,lat,lon,timestamp_s` -- raw WGS84 degrees, epoch seconds.

Source: the first 4,000,000 rows of `data/geolife_sorted_full.csv` (already
stable-sorted by (user, check-in_time), same convention as this repo's other
GeoLife tiers -- see `benchmarks/preprocessing/run_table_benchmarks.py`'s
`GEOLIFE_FILE`/`head_or_full`). `row_index` is the row's 0-based position in
this slice (not used for any computation by the C++ drivers -- only carried
through -- so a simple global sequential index is sufficient).

Run once, untimed:
    movingpandas/.venv/bin/python benchmarks/outliers/movetk_cpp/prepare_data.py
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
SOURCE = REPO_ROOT / "data" / "geolife_sorted_full.csv"
OUT = HERE / "data" / "geolife_4M.csv"
SIZE = 4_000_000


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    print(f"Reading {SOURCE}...")
    df = pd.read_csv(SOURCE, nrows=SIZE)
    print(f"Loaded {len(df):,} rows")

    ts = pd.to_datetime(df["check-in_time"], utc=True)
    out = pd.DataFrame(
        {
            "uid": df["user"],
            "row_index": range(len(df)),
            "lat": df["latitude"],
            "lon": df["longitude"],
            "timestamp_s": (ts.astype("int64") // 1_000_000_000),
        }
    )
    out.to_csv(OUT, index=False)
    print(f"Wrote {OUT} ({len(out):,} rows)")


if __name__ == "__main__":
    main()
