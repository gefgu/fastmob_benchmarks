"""One-time data prep for the trajectory_hierarchy benchmark.

Unlike `../jump_lengths/prepare_data.py` (which slices Brightkite by row count via
`.head(size)`), this slices GeoLife by *complete user count*: hierarchy generation
(staypoints/triplegs/trips/tours) is a per-user grouped operation over a continuous
timeline, so cutting a user's trajectory mid-stream would create spurious "trip never
returns"/"never reaches a staypoint" artifacts at the truncation point. See the plan's
"Sizing: by user count, not row count" section.

1. Read the extracted GeoLife Trajectories 1.3 dataset (182 real users, real dense GPS
   traces) from `data/raw/Geolife Trajectories 1.3/Data` -- downloaded, checksum-verified
   and unzipped by `scripts/fetch_data.sh --full` (override with `--source` or the
   `GEOLIFE_RAW_DIR` environment variable).
2. Parse every user's `.plt` files (skipping the 6-line PLT header), normalizing to
   `user, check-in_time, latitude, longitude` columns -- the same column contract
   `jump_lengths` and fastmob's own benchmarks use, so downstream compute scripts need no
   library-specific renaming beyond what they already do.
3. Stable-sort by (user, check-in_time).
4. Slice by the first N users (sorted by user id, zero-padded 3-digit strings, so lexical
   sort == numeric sort) at each tier, write each as a plain headered CSV.

Run once, untimed:
    python benchmarks/trajectory_hierarchy/prepare_data.py [--source DATA_DIR] [--data-dir DIR]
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

PLT_COLUMNS = ["latitude", "longitude", "unused", "altitude", "days_since_1899", "date", "time"]

# n_users tiers: cumulative counts of complete, real users (not row-count slices -- see
# module docstring). 182 = every user in the dataset (the "full" tier).
TIERS = [
    (5, "n5"),
    (20, "n20"),
    (60, "n60"),
    (182, "full"),
]


def iter_geolife_plt_files(root: Path, user_ids: list[str]):
    for user_id in user_ids:
        traj_dir = root / user_id / "Trajectory"
        if not traj_dir.is_dir():
            continue
        yield from sorted(traj_dir.glob("*.plt"), key=lambda path: path.name)


def read_geolife_plt(path: Path, user_id: str) -> pd.DataFrame:
    df = pd.read_csv(
        path,
        skiprows=6,
        header=None,
        names=PLT_COLUMNS,
        usecols=["latitude", "longitude", "date", "time"],
    )
    if df.empty:
        return pd.DataFrame(columns=["user", "check-in_time", "latitude", "longitude"])

    timestamp_text = df["date"].astype("string") + " " + df["time"].astype("string")
    return pd.DataFrame(
        {
            "user": user_id,
            "check-in_time": pd.to_datetime(timestamp_text, errors="coerce"),
            "latitude": pd.to_numeric(df["latitude"], errors="coerce"),
            "longitude": pd.to_numeric(df["longitude"], errors="coerce"),
        }
    ).dropna(subset=["check-in_time", "latitude", "longitude"])


def load_users(root: Path, user_ids: list[str]) -> pd.DataFrame:
    frames = [read_geolife_plt(path, path.parent.parent.name) for path in iter_geolife_plt_files(root, user_ids)]
    frames = [f for f in frames if not f.empty]
    if not frames:
        raise FileNotFoundError(f"No GeoLife .plt files found for users {user_ids} under {root}")
    df = pd.concat(frames, ignore_index=True)
    df = df.assign(__row_order__=range(len(df)))
    df = df.sort_values(["user", "check-in_time", "__row_order__"], kind="mergesort")
    return df.drop(columns=["__row_order__"]).reset_index(drop=True)


def write_user_tiers(source: Path, data_dir: Path) -> list[Path]:
    """Write ``geolife_sorted_{n5,n20,n60,full}.csv``; every tier is a prefix of the full sorted frame."""
    if not source.is_dir():
        raise SystemExit(f"GeoLife dataset not found at {source}; run scripts/fetch_data.sh --full first")
    all_user_ids = sorted(p.name for p in source.iterdir() if p.is_dir())
    print(f"Found {len(all_user_ids)} GeoLife users under {source}")

    full = load_users(source, all_user_ids)
    written = []
    for n_users, label in TIERS:
        user_ids = all_user_ids[:n_users]
        df = full if len(user_ids) == len(all_user_ids) else full[full["user"].isin(set(user_ids))]
        out_path = Path(data_dir) / f"geolife_sorted_{label}.csv"
        df.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(df):,} rows, {len(user_ids)} users)")
        written.append(out_path)
    return written


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=datasets.GEOLIFE_RAW_DIR, help="GeoLife Data/ directory")
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR, help="Output directory")
    args = parser.parse_args(argv)
    args.data_dir.mkdir(parents=True, exist_ok=True)
    write_user_tiers(args.source, args.data_dir)
    print("\nDone.")


if __name__ == "__main__":
    main()
