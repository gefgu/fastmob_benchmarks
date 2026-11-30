"""Data prep for the next_location benchmark's large-scale (>4.75M-row) tiers.

`prepare_data.py`'s Brightkite tiers top out at the **entire** dataset (~4.75M
rows, 51,406 users) -- there's no way to reach the 100M-row scale
`../social_recast`/`../mobility_laws` sweep
without a bigger source dataset. This script slices YJMob100K instead, at the
same `.head(n)` row-count ladder those benchmarks already use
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

YJMOB100K is not auto-downloadable; supply the WGS84 parquet (columns `uid`,
`timestamp`, `lat`, `lon`) with `--source`, `FASTMOB_YJMOB_DATA_PATH`, or place it at
`data/raw/yjmob_wgs84_simple.parquet` (`datasets.yjmob_path()`). Obtaining it is a manual
download plus a manual conversion from the raw HuMob CSV; no converter exists in this repo
(see `scripts/data_manifest.json`).
H3 ids come from `fastmob.preprocessing.latlng_to_h3` when fastmob is
installed, otherwise from the `h3` package (same resolution-9 cells); needs polars.

    python benchmarks/next_location/prepare_yjmob_data.py [--source PARQUET] [--data-dir DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402
from benchmarks._common import output as datasets_output  # noqa: E402

DEFAULT_DATA_PATH = datasets.yjmob_path()

H3_RESOLUTION = 9
FULL_ROWS = datasets_output.FULL_SIZE

# Matches ../social_recast and ../mobility_laws's own
# DEFAULT_SIZES ladder, so this benchmark's large-scale tiers sit on the same
# axis as every other YJMob-backed benchmark in this repo.
SIZES = [
    (100_000, "yjmob100k"),
    (1_000_000, "yjmob1M"),
    (10_000_000, "yjmob10M"),
    (100_000_000, "yjmob100M"),
    (FULL_ROWS, "yjmobfull"),
]


def _h3_ids(df, resolution: int):
    """Append ``location_id`` (H3 cell) using fastmob when present, else the h3 package."""
    import polars as pl

    try:
        from fastmob.preprocessing import latlng_to_h3
    except ImportError:
        import h3

        cells = [h3.latlng_to_cell(lat, lon, resolution) for lat, lon in zip(df["lat"].to_list(), df["lon"].to_list())]
        return df.with_columns(pl.Series("location_id", cells))
    return latlng_to_h3(df, resolution=resolution, output_col="location_id")


def main(argv: list[str] | None = None) -> None:
    import polars as pl

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=DEFAULT_DATA_PATH, help="YJMOB100K WGS84 parquet")
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR, help="Output directory")
    args = parser.parse_args(argv)

    if not args.source.is_file():
        raise SystemExit(
            f"YJMOB100K parquet not found at {args.source}; it cannot be downloaded automatically "
            "(see the yjmob100k entry in scripts/data_manifest.json) -- pass --source PATH"
        )

    args.data_dir.mkdir(parents=True, exist_ok=True)
    for rows, label in SIZES:
        out_path = args.data_dir / f"brightkite_users_{label}.csv"
        if out_path.is_file():
            print(f"Reusing existing {out_path}")
            continue

        print(f"Loading {'full dataset' if rows == FULL_ROWS else f'{rows:,} rows'}...")
        scan = pl.scan_parquet(args.source).select(["uid", "timestamp", "lat", "lon"])
        df = scan.collect() if rows == FULL_ROWS else scan.head(rows).collect()
        df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
        df = _h3_ids(df, H3_RESOLUTION)
        df = df.sort(["uid", "timestamp"])
        df = df.rename({"uid": "user", "timestamp": "check-in_time", "lat": "latitude", "lon": "longitude"})
        df = df.select(["user", "check-in_time", "latitude", "longitude", "location_id"])

        n_users = df.select(pl.col("user").n_unique()).item()
        df.write_csv(out_path)
        print(f"Wrote {out_path} ({len(df):,} rows, {n_users:,} users)")

    print("\nDone.")


if __name__ == "__main__":
    main()
