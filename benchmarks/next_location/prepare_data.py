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

Reads the checksum-verified SNAP download at `data/raw/
loc-brightkite_totalCheckins.txt.gz` (fetched by `scripts/fetch_data.sh`; see
`../jump_lengths/prepare_data.py` for the shared loader) -- this dataset's native
`location_id` column means, unlike `../social_recast`/`../mobility_laws`'s
YJMOB100K inputs, no H3 tessellation step is needed here.

1. Load the raw TSV, drop rows with null/unparseable fields (mirrors
   `../jump_lengths/prepare_data.py`).
2. Stable-sort by (user, check-in_time).
3. Slice by the first N users (sorted by ascending numeric user ID, matching
   `../jump_lengths/prepare_data.py`'s own sort order) at each tier, write each as
   a plain headered CSV.

Run once, untimed:
    python benchmarks/next_location/prepare_data.py [--source RAW.gz] [--data-dir DIR]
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
from benchmarks.jump_lengths.prepare_data import load_sorted_brightkite  # noqa: E402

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


def write_user_tiers(df: pd.DataFrame, data_dir: Path) -> list[Path]:
    all_user_ids = sorted(df["user"].unique())
    print(f"{len(all_user_ids):,} unique users total")
    written = []
    for n_users, label in TIERS:
        n_users = min(n_users, len(all_user_ids))
        sliced = df[df["user"].isin(set(all_user_ids[:n_users]))]
        out_path = Path(data_dir) / f"brightkite_users_{label}.csv"
        sliced.to_csv(out_path, index=False)
        print(f"Wrote {out_path} ({len(sliced):,} rows, {n_users:,} users)")
        written.append(out_path)
    return written


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=datasets.BRIGHTKITE_RAW, help="Brightkite .txt.gz (default: data/raw/)")
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR, help="Output directory")
    args = parser.parse_args(argv)
    args.data_dir.mkdir(parents=True, exist_ok=True)
    write_user_tiers(load_sorted_brightkite(args.source), args.data_dir)
    print("\nDone.")


if __name__ == "__main__":
    main()
