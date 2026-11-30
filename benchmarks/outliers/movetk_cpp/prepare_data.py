"""Data prep for the MoveTK outliers benchmark: generates `data/geolife_4M.csv` and `data/brightkite.csv`.

Both files use the schema `outliers_baseline.cpp`/`outliers_greedy.cpp`/`outliers_zheng.cpp`
hand-parse (see `src/outliers_baseline.cpp`'s `Row` struct and header comment):
`uid,row_index,lat,lon,timestamp_s` -- raw WGS84 degrees, epoch seconds. Neither is
committed (`data/` is git-ignored); both are regenerated from the derived inputs
built by `scripts/build_derived_data.py`.

`geolife_4M.csv`: the first 4,000,000 rows of `data/geolife_sorted_full.csv` (already
stable-sorted by (user, check-in_time), same convention as this repo's other GeoLife
tiers -- see `benchmarks/preprocessing/run_table_benchmarks.py`'s `GEOLIFE_FILE`/
`head_or_full`). `row_index` is the row's 0-based position in the slice (carried through
by the C++ drivers, never used in a computation).

`brightkite.csv`: a small correctness slice (440 rows) of `data/brightkite_sorted_4M.csv`:
the first 8 users (ascending id) with between 30 and 500 check-ins (after dropping repeated
(user, timestamp) rows), each truncated to their first 60 rows, with `row_index` the 0-based position inside the user's
chronologically sorted trajectory. This reproduces the file that used to be committed
byte for byte (users 5, 8, 9, 20, 22, 28, 32, 33).

Run once, untimed:
    python benchmarks/outliers/movetk_cpp/prepare_data.py [--only geolife|brightkite]
        [--geolife-source CSV] [--brightkite-source CSV] [--out-dir DIR]
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

GEOLIFE_SOURCE = datasets.GEOLIFE_SORTED_FULL
BRIGHTKITE_SOURCE = datasets.BRIGHTKITE_SORTED_4M
OUT_DIR = HERE / "data"
SIZE = 4_000_000

BRIGHTKITE_USERS = 8
BRIGHTKITE_MIN_ROWS = 30
BRIGHTKITE_MAX_ROWS = 500
BRIGHTKITE_ROWS_PER_USER = 60


def _epoch_seconds(times: pd.Series) -> pd.Series:
    ts = pd.to_datetime(times, utc=True)
    return (ts - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(seconds=1)


def build_geolife(source: Path, out_path: Path) -> int:
    print(f"Reading {source}...")
    df = pd.read_csv(source, nrows=SIZE)
    out = pd.DataFrame(
        {
            "uid": df["user"],
            "row_index": range(len(df)),
            "lat": df["latitude"],
            "lon": df["longitude"],
            "timestamp_s": _epoch_seconds(df["check-in_time"]),
        }
    )
    out.to_csv(out_path, index=False)
    print(f"Wrote {out_path} ({len(out):,} rows)")
    return len(out)


def build_brightkite(source: Path, out_path: Path) -> int:
    print(f"Reading {source}...")
    df = pd.read_csv(source, usecols=["user", "check-in_time", "latitude", "longitude"])
    # trajectories need strictly increasing time: keep one row per (user, timestamp)
    df = df.drop_duplicates(subset=["user", "check-in_time"], keep="first")
    counts = df["user"].value_counts()
    eligible = sorted(counts[(counts >= BRIGHTKITE_MIN_ROWS) & (counts <= BRIGHTKITE_MAX_ROWS)].index)[:BRIGHTKITE_USERS]
    picked = df[df["user"].isin(eligible)].sort_values("user", kind="mergesort")
    picked = picked.groupby("user", sort=True).head(BRIGHTKITE_ROWS_PER_USER)
    out = pd.DataFrame(
        {
            "uid": picked["user"].to_numpy(),
            "row_index": picked.groupby("user", sort=False).cumcount().to_numpy(),
            "lat": picked["latitude"].to_numpy(),
            "lon": picked["longitude"].to_numpy(),
            "timestamp_s": _epoch_seconds(picked["check-in_time"]).to_numpy(),
        }
    )
    out.to_csv(out_path, index=False)
    print(f"Wrote {out_path} ({len(out):,} rows, users {list(eligible)})")
    return len(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", choices=("geolife", "brightkite"), help="build just one of the two files")
    parser.add_argument("--geolife-source", type=Path, default=GEOLIFE_SOURCE, help="geolife_sorted_full.csv")
    parser.add_argument("--brightkite-source", type=Path, default=BRIGHTKITE_SOURCE, help="brightkite_sorted_4M.csv")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="Output directory")
    args = parser.parse_args(argv)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    wanted = [args.only] if args.only else ["geolife", "brightkite"]
    built = 0
    for name in wanted:
        source = args.geolife_source if name == "geolife" else args.brightkite_source
        if not source.is_file():
            if args.only:
                raise SystemExit(f"{source} not found; run scripts/build_derived_data.py first")
            print(f"Skipping {name}: {source} not found")
            continue
        (build_geolife if name == "geolife" else build_brightkite)(source, args.out_dir / ("geolife_4M.csv" if name == "geolife" else "brightkite.csv"))
        built += 1
    if not built:
        raise SystemExit("nothing built: no source file found; run scripts/build_derived_data.py first")


if __name__ == "__main__":
    main()
