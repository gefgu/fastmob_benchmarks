"""Data prep for the next_location benchmark's large-scale (>4.75M-row) tiers.

`prepare_data.py`'s Brightkite tiers top out at the **entire** dataset (~4.75M
rows, 51,406 users) -- there's no way to reach the 100M-row scale
`../social_recast`/`../mobility_laws`/`../preprocessing_postprocessing` sweep
without a bigger source dataset. This script slices YJMob100K instead, at the
same `.head(n)` row-count ladder those three benchmarks already use
(100k/1M/10M/100M/full), with the same H3-tessellation location-id assignment
(`fastmob.preprocessing.latlng_to_h3`, resolution 9) `../social_recast`/
`../mobility_laws` already establish as this repo's YJMob convention.

Unlike Brightkite (see `prepare_data.py`'s "why user-count tiering" note),
plain `.head(n)` row slicing is fine here: YJMob100K's 100,000 users each
have a full, roughly even 75-day trace (~1,115 rows/user on average, not
Brightkite's 1-to-2,100-row skew), so even the smallest 100k-row tier still
covers on the order of ~90 real, mostly-complete users rather than Brightkite's
single-user degenerate case -- confirmed by inspecting the raw parquet
(uid-major order, same shape of concern as Brightkite, but far less skewed).

Output uses the **same CSV column contract** `prepare_data.py` already writes
(`user, check-in_time, latitude, longitude, location_id`), so
`compute_fastmob.py`/`compute_humobi.py` need zero changes to consume it --
only new, larger `--data`/`--label` arguments.

Run through a fastmob nightly build's interpreter (needs `fastmob.preprocessing
.latlng_to_h3` + polars), e.g.:
    /mnt/raid5/gustavo/fastmob/.venv/bin/python \
        benchmarks/next_location/prepare_yjmob_data.py
"""
from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "raw" / "yjmob_wgs84_simple.parquet"
DATA_DIR = REPO_ROOT / "data"

H3_RESOLUTION = 9
FULL_ROWS = -1

# Matches ../social_recast/../mobility_laws/../preprocessing_postprocessing's own
# DEFAULT_SIZES ladder, so this benchmark's large-scale tiers sit on the same
# axis as every other YJMob-backed benchmark in this repo.
SIZES = [
    (100_000, "yjmob100k"),
    (1_000_000, "yjmob1M"),
    (10_000_000, "yjmob10M"),
    (100_000_000, "yjmob100M"),
    (FULL_ROWS, "yjmobfull"),
]


def main():
    import polars as pl

    from fastmob.preprocessing import latlng_to_h3

    if not DEFAULT_DATA_PATH.is_file():
        raise SystemExit(
            f"YJMob100K parquet not found at {DEFAULT_DATA_PATH} -- see "
            "../../README.md for how it's fetched."
        )

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for rows, label in SIZES:
        out_path = DATA_DIR / f"brightkite_users_{label}.csv"
        if out_path.is_file():
            print(f"Reusing existing {out_path}")
            continue

        print(f"Loading {'full dataset' if rows == FULL_ROWS else f'{rows:,} rows'}...")
        scan = pl.scan_parquet(DEFAULT_DATA_PATH).select(["uid", "timestamp", "lat", "lon"])
        df = scan.collect() if rows == FULL_ROWS else scan.head(rows).collect()
        df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
        df = latlng_to_h3(df, resolution=H3_RESOLUTION, output_col="location_id")
        df = df.sort(["uid", "timestamp"])
        df = df.rename({"uid": "user", "timestamp": "check-in_time", "lat": "latitude", "lon": "longitude"})
        df = df.select(["user", "check-in_time", "latitude", "longitude", "location_id"])

        n_users = df.select(pl.col("user").n_unique()).item()
        df.write_csv(out_path)
        print(f"Wrote {out_path} ({len(df):,} rows, {n_users:,} users)")

    print("\nDone.")


if __name__ == "__main__":
    main()
