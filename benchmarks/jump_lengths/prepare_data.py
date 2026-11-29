"""One-time data prep for the jump_lengths cross-library benchmark.

1. Copy the Brightkite check-in dataset (reusing an existing local copy
   rather than re-downloading from snap.stanford.edu).
2. Load it with fastmob's own column contract, stable-sort by
   (user, check-in_time) mirroring fastmob's benchmarks/sorted_input_cache.py
   (this is the "sorted"/"presorted" variant fastmob's own benchmarks use).
3. Slice at fastmob's own DEFAULT_SIZES via .head(size) on the sorted frame.
4. Write each slice as a plain headered CSV, keeping the original ISO-8601
   check-in_time string (not pandas' re-serialized form) so every
   downstream reader (7 Python libs + a hand-rolled C++ parser) gets
   byte-identical timestamps with zero ambiguity.

Run once, untimed, with any modern Python (not part of the hyperfine sweep):
    movingpandas/.venv/bin/python benchmarks/jump_lengths/prepare_data.py
"""
import argparse
import shutil
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCE_GZ = REPO_ROOT / "data" / "loc-brightkite_totalCheckins.txt.gz"
RAW_DIR = REPO_ROOT / "data" / "raw"
RAW_GZ = RAW_DIR / "loc-brightkite_totalCheckins.txt.gz"
DATA_DIR = REPO_ROOT / "data"

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location_id"]

SIZES = [
    (1_000, "1k"),
    (10_000, "10k"),
    (100_000, "100k"),
    (1_000_000, "1M"),
    (4_000_000, "4M"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE_GZ, help="Path to the Brightkite gzip file")
    args = parser.parse_args()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    if not RAW_GZ.exists():
        print(f"Copying {args.source} -> {RAW_GZ}")
        shutil.copy2(args.source, RAW_GZ)
    else:
        print(f"Reusing existing {RAW_GZ}")

    print("Loading raw TSV...")
    df = pd.read_csv(RAW_GZ, sep="\t", header=None, names=BRIGHTKITE_COLUMNS)
    print(f"Loaded {len(df):,} rows")

    # Parse only for sort keying; keep the original ISO-8601 string column
    # for the emitted CSVs so every downstream reader gets identical text.
    sort_key = pd.to_datetime(df["check-in_time"], errors="coerce", utc=True)
    df = df.assign(__sort_key__=sort_key, __row_order__=range(len(df)))

    # Drop rows with unparseable/null fields, mirroring fastmob's own
    # clean_sorted_trajectory_input (a handful of blank lines in the raw
    # source file have null user/time/lat/lon entirely).
    before = len(df)
    df = df.dropna(subset=["user", "__sort_key__", "latitude", "longitude"])
    dropped = before - len(df)
    if dropped:
        print(f"Dropped {dropped} rows with null/unparseable fields")

    df = df.sort_values(
        ["user", "__sort_key__", "__row_order__"], kind="mergesort"
    ).drop(columns=["__sort_key__", "__row_order__"])
    df = df.reset_index(drop=True)
    print("Stable-sorted by (user, check-in_time)")

    for size, label in SIZES:
        out_path = DATA_DIR / f"brightkite_sorted_{label}.csv"
        sliced = df.head(size)
        sliced.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(sliced):,} rows)")

    print("\nSample rows (first size, 1k):")
    print(df.head(3).to_string())


if __name__ == "__main__":
    main()
