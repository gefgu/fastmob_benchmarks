"""Derive the ``brightkite_sorted_{1k,10k,100k,1M,4M}.csv`` size tiers.

Input is the untouched SNAP download ``data/raw/loc-brightkite_totalCheckins.txt.gz``
(fetched and checksum-verified by ``scripts/fetch_data.sh``). Steps:

1. Load it with fastmob's own column contract and drop rows with null or
   unparseable user/time/lat/lon (a handful of blank lines in the source).
2. Stable-sort by (user, check-in_time) -- the "sorted"/"presorted" variant.
3. Slice at DEFAULT_SIZES via ``.head(size)`` on the sorted frame.
4. Write each slice as a plain headered CSV, keeping the original ISO-8601
   check-in_time string (not pandas' re-serialized form) so every downstream
   reader (Python libraries and the hand-rolled C++ parser) sees identical text.

The shuffled counterpart (``brightkite_unsorted_4M.csv``) is built by
``scripts/build_derived_data.py``. Run once, untimed:

    python benchmarks/jump_lengths/prepare_data.py [--source RAW.gz] [--data-dir DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location_id"]

SIZES = [
    (1_000, "1k"),
    (10_000, "10k"),
    (100_000, "100k"),
    (1_000_000, "1M"),
    (4_000_000, "4M"),
]


def load_sorted_brightkite(source: Path) -> pd.DataFrame:
    """Raw SNAP gzip -> cleaned frame, stable-sorted by (user, check-in_time)."""
    source = Path(source)
    if not source.is_file():
        raise SystemExit(f"Brightkite download not found at {source}; run scripts/fetch_data.sh --quick first")
    df = pd.read_csv(source, sep="\t", header=None, names=BRIGHTKITE_COLUMNS)
    print(f"Loaded {len(df):,} rows from {source}")

    # Parse only for sort keying; keep the original ISO-8601 string column for the emitted CSVs.
    sort_key = pd.to_datetime(df["check-in_time"], errors="coerce", utc=True)
    df = df.assign(__sort_key__=sort_key, __row_order__=range(len(df)))

    before = len(df)
    df = df.dropna(subset=["user", "__sort_key__", "latitude", "longitude"])
    if before != len(df):
        print(f"Dropped {before - len(df)} rows with null/unparseable fields")

    df = df.sort_values(["user", "__sort_key__", "__row_order__"], kind="mergesort")
    df = df.drop(columns=["__sort_key__", "__row_order__"]).reset_index(drop=True)
    print("Stable-sorted by (user, check-in_time)")
    return df


def write_size_tiers(df: pd.DataFrame, data_dir: Path) -> list[Path]:
    written = []
    for size, label in SIZES:
        out_path = Path(data_dir) / f"brightkite_sorted_{label}.csv"
        sliced = df.head(size)
        sliced.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(sliced):,} rows)")
        written.append(out_path)
    return written


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=datasets.BRIGHTKITE_RAW, help="Brightkite .txt.gz (default: data/raw/)")
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR, help="Output directory")
    args = parser.parse_args(argv)
    args.data_dir.mkdir(parents=True, exist_ok=True)
    write_size_tiers(load_sorted_brightkite(args.source), args.data_dir)


if __name__ == "__main__":
    main()
