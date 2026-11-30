"""One-time data prep for the MoveTK distance_frechet/distance_hausdorff
benchmark's two trajectory files.

Unlike ../../outliers/movetk_cpp/prepare_data.py and
../../simplify/movetk_cpp/prepare_data.py (both of which slice a flat
multi-user GeoLife CSV for their drivers to re-split by user), the
distance_frechet/distance_hausdorff operations in
../run_table_benchmarks.py compare exactly ONE pair of single-user
trajectories, picked by `load_distance_pair()` in that file. This script
reproduces that exact selection so the MoveTK driver is timed against the
literal same two trajectories fastmob was measured against:

1. Read `data/geolife_sorted_full.csv` (`DEFAULT_DATA_PATH`), columns
   `user,check-in_time,latitude,longitude`, only the first 1,000,000 rows
   (`DISTANCE_PAIR_SCAN_ROWS` in run_table_benchmarks.py).
2. Parse `check-in_time` as datetime (`errors="coerce"`), drop rows with
   any NA in user/time/lat/lon.
3. `value_counts()` on `user`; take the two most frequent users
   (`counts.index[0]`, `counts.index[1]` -- pandas orders ties by first
   appearance, so this must use the exact same `value_counts()` call to
   land on the same two users on a tie).
4. For each of those two users: filter to that user, sort by
   `check-in_time` ascending, take the first 3000 rows
   (`DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY`) -- fixed regardless of size
   tier (distance_* ops don't have a size-tier axis at all; see that
   constant's comment in run_table_benchmarks.py for why: a naive DP table
   between two full ~100k-250k-point GeoLife users would need ~320GB).

Output: two flat `lat,lon` CSVs (no header needed by the C++ driver, but
included for readability), one per trajectory, in this directory's `data/`:
    data/trajectory_a.csv
    data/trajectory_b.csv

Run once, untimed (needs `data/geolife_sorted_full.csv`, built by
`scripts/build_derived_data.py`; any environment with pandas works):
    python benchmarks/preprocessing/movetk_cpp/prepare_data.py [--source CSV] [--out-dir DIR]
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

SOURCE = datasets.GEOLIFE_SORTED_FULL
OUT_DIR = HERE / "data"

GEOLIFE_COLUMNS = ["user", "check-in_time", "latitude", "longitude"]
DISTANCE_PAIR_SCAN_ROWS = 1_000_000
DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY = 3_000


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=SOURCE, help="geolife_sorted_full.csv")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="Output directory")
    args = parser.parse_args(argv)
    source, out_dir = args.source, args.out_dir
    if not source.is_file():
        raise SystemExit(f"{source} not found; run scripts/fetch_data.sh --full (or scripts/build_derived_data.py) first")
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"Reading first {DISTANCE_PAIR_SCAN_ROWS:,} rows of {source}...")
    raw = pd.read_csv(source, usecols=GEOLIFE_COLUMNS, nrows=DISTANCE_PAIR_SCAN_ROWS)
    raw["check-in_time"] = pd.to_datetime(raw["check-in_time"], errors="coerce")
    raw = raw.dropna(subset=["user", "check-in_time", "latitude", "longitude"])

    counts = raw["user"].value_counts()
    user_a, user_b = counts.index[0], counts.index[1]
    print(f"Most-active users in scan window: {user_a} ({counts.iloc[0]} rows), "
          f"{user_b} ({counts.iloc[1]} rows)")

    per_user = DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY

    def user_slice(user_id):
        rows = (
            raw[raw["user"] == user_id]
            .drop(columns=["user"])
            .sort_values("check-in_time")
            .reset_index(drop=True)
        )
        return rows.head(per_user)

    for label, user_id in (("trajectory_a", user_a), ("trajectory_b", user_b)):
        traj = user_slice(user_id)
        out_path = out_dir / f"{label}.csv"
        traj[["latitude", "longitude"]].to_csv(out_path, index=False, header=["lat", "lon"])
        print(f"Wrote {out_path} ({len(traj):,} rows, user {user_id})")


if __name__ == "__main__":
    main()
