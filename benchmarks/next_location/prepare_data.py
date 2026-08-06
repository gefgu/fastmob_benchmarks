"""One-time data prep for the next_location benchmark.

Unlike `../jump_lengths/prepare_data.py` (which slices Brightkite by row count via
`.head(size)`), this tiers by **cumulative complete user count**, mirroring
`../trajectory_hierarchy/prepare_data.py`'s reasoning: `NextLocationPredictor`/
`MarkovChain` are both per-user *sequence* models, so a `.head(n)` row slice of the
(user, check-in_time)-sorted frame mostly just hands the benchmark a handful of
users' *entire* histories (Brightkite's per-user check-in counts are extremely
skewed -- median 27, max 2,100 across 51,406 users) rather than a realistic
population -- confirmed live: `.head(1_000)` (jump_lengths' smallest tier) covers
exactly **one** user. User-count tiering gives every tier a real, growing
population instead.

Reuses the already-downloaded Brightkite gzip at `../../data/raw/
loc-brightkite_totalCheckins.txt.gz` (see `../jump_lengths/prepare_data.py`, which
first copied it from `/mnt/raid5/gustavo/skmob2/tests/shared/data/`) -- this
dataset's native `location_id` column means, unlike `../social_recast`/
`../mobility_laws`'s YJMob100K inputs, no H3 tessellation step is needed here.

1. Load the raw TSV, drop rows with null/unparseable fields (mirrors
   `../jump_lengths/prepare_data.py`).
2. Stable-sort by (user, check-in_time).
3. Slice by the first N users (sorted by ascending numeric user ID, matching
   `../jump_lengths/prepare_data.py`'s own sort order) at each tier, write each as
   a plain headered CSV.

Run once, untimed, with any modern Python (matplotlib/pandas is enough -- this
repo's movingpandas venv is a convenient one, same as jump_lengths'/
trajectory_hierarchy's own prepare_data.py doc-comments suggest):
    movingpandas/.venv/bin/python benchmarks/next_location/prepare_data.py
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_GZ = REPO_ROOT / "data" / "raw" / "loc-brightkite_totalCheckins.txt.gz"
DATA_DIR = REPO_ROOT / "data"

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location_id"]

# n_users tiers: cumulative counts of complete, real users sorted by ascending user
# ID (not row-count slices -- see module docstring). 51406 = every user in the
# dataset (the "full" tier). Row counts from a real run: n500 -> 256,786 rows,
# n2000 -> 754,325 rows, n2757_1M -> 1,000,619 rows (smallest user count that
# crosses 1M rows -- added on request as a quick preview tier before running the
# rest of the sweep), n8000 -> 2,167,082 rows, n20000 -> 3,682,101 rows,
# full -> 4,747,281 rows.
TIERS = [
    (500, "n500"),
    (2_000, "n2000"),
    (2_757, "n2757_1M"),
    (8_000, "n8000"),
    (20_000, "n20000"),
    (51_406, "full"),
]


def main():
    if not RAW_GZ.is_file():
        raise SystemExit(
            f"Brightkite dataset not found at {RAW_GZ} -- run "
            "../jump_lengths/prepare_data.py first to fetch it."
        )

    print("Loading raw TSV...")
    df = pd.read_csv(RAW_GZ, sep="\t", header=None, names=BRIGHTKITE_COLUMNS)
    print(f"Loaded {len(df):,} rows")

    sort_key = pd.to_datetime(df["check-in_time"], errors="coerce", utc=True)
    df = df.assign(__sort_key__=sort_key, __row_order__=range(len(df)))

    before = len(df)
    df = df.dropna(subset=["user", "__sort_key__", "latitude", "longitude"])
    dropped = before - len(df)
    if dropped:
        print(f"Dropped {dropped} rows with null/unparseable fields")

    df = df.sort_values(["user", "__sort_key__", "__row_order__"], kind="mergesort").drop(
        columns=["__sort_key__", "__row_order__"]
    )
    df = df.reset_index(drop=True)
    print("Stable-sorted by (user, check-in_time)")

    all_user_ids = sorted(df["user"].unique())
    print(f"{len(all_user_ids):,} unique users total")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for n_users, label in TIERS:
        n_users = min(n_users, len(all_user_ids))
        user_ids = set(all_user_ids[:n_users])
        sliced = df[df["user"].isin(user_ids)]
        out_path = DATA_DIR / f"brightkite_users_{label}.csv"
        sliced.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(sliced):,} rows, {n_users:,} users)")

    print("\nDone.")


if __name__ == "__main__":
    main()
