"""Untimed prep of the sparkmobility parquet inputs for the sparkmobility vs fastmob GeoLife comparison.

Reads the two GeoLife CSVs that ``scripts/fetch_data.sh --full`` (+ ``scripts/build_derived_data.py``)
already produce and never rewrites them:
  data/geolife_sorted_full.csv     sorted by (user, time)   -> "Presorted" input
  data/geolife_unsorted_full.csv   rows shuffled            -> "Indexed" input
and writes, next to them (under ``datasets.DATA_DIR``):
  geolife_sparkmobility_sorted.parquet    caid,utc_timestamp,latitude,longitude, same row order as the sorted CSV
  geolife_sparkmobility_unsorted.parquet  same schema, same row order as the unsorted CSV
  geolife_sparkmobility_meta.json         bbox / time range needed by sparkmobility.MobilityDataset
and prints the metadata. Needs pandas + pyarrow only (no Spark, no Java).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

SORTED_PARQUET = "geolife_sparkmobility_sorted.parquet"
UNSORTED_PARQUET = "geolife_sparkmobility_unsorted.parquet"
META_JSON = "geolife_sparkmobility_meta.json"


def missing_inputs_message(missing: list[Path]) -> str:
    listing = "\n".join(f"  - {path}" for path in missing)
    return (
        "prepare_geolife.py needs the full GeoLife CSVs, which it does not generate:\n"
        f"{listing}\n"
        "Create them with:\n"
        "  scripts/fetch_data.sh --full\n"
        "(it downloads GeoLife and runs scripts/build_derived_data.py --tier full)."
    )


def to_sm(df):
    import pandas as pd

    ts = pd.to_datetime(df["check-in_time"], utc=True)
    return pd.DataFrame(
        {
            "caid": df["user"].astype(str),
            "utc_timestamp": (ts.astype("int64") // 10**9).astype("int64"),
            "latitude": df["latitude"].astype("float64"),
            "longitude": df["longitude"].astype("float64"),
        }
    )


def main(data_dir: Path | None = None) -> int:
    import pandas as pd

    sorted_csv = datasets.GEOLIFE_SORTED_FULL
    unsorted_csv = datasets.GEOLIFE_UNSORTED_FULL
    out_dir = Path(data_dir) if data_dir else datasets.DATA_DIR
    if data_dir:
        sorted_csv = out_dir / sorted_csv.name
        unsorted_csv = out_dir / unsorted_csv.name
    missing = [path for path in (sorted_csv, unsorted_csv) if not path.exists()]
    if missing:
        print(missing_inputs_message(missing), file=sys.stderr)
        return 1

    sorted_df = pd.read_csv(sorted_csv, dtype={"user": str})
    unsorted_df = pd.read_csv(unsorted_csv, dtype={"user": str})
    print("rows", len(sorted_df), "users", sorted_df["user"].nunique(), file=sys.stderr)
    sm_sorted = to_sm(sorted_df)
    sm_sorted.to_parquet(out_dir / SORTED_PARQUET, index=False)
    to_sm(unsorted_df).to_parquet(out_dir / UNSORTED_PARQUET, index=False)
    meta = {
        "rows": len(sorted_df),
        "longitude": [float(sm_sorted.longitude.min()), float(sm_sorted.longitude.max())],
        "latitude": [float(sm_sorted.latitude.min()), float(sm_sorted.latitude.max())],
        "t_min": int(sm_sorted.utc_timestamp.min()),
        "t_max": int(sm_sorted.utc_timestamp.max()),
        "time_zone": "Asia/Shanghai",
    }
    (out_dir / META_JSON).write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
