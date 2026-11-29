"""One-off, untimed data prep for the sparkmobility vs fastmob GeoLife comparison.

Writes, under data/:
  geolife_unsorted_full.csv          rows shuffled (random_state=42), fastmob "Indexed" input
  geolife_sparkmobility_sorted.parquet    caid,utc_timestamp,latitude,longitude sorted by (caid,time)
  geolife_sparkmobility_unsorted.parquet  same schema, shuffled rows
and prints the bbox needed by sparkmobility.MobilityDataset.
"""
import json
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
SRC = DATA / "geolife_sorted_full.csv"


def to_sm(df: pd.DataFrame) -> pd.DataFrame:
    ts = pd.to_datetime(df["check-in_time"], utc=True)
    return pd.DataFrame(
        {
            "caid": df["user"].astype(str),
            "utc_timestamp": (ts.astype("int64") // 10**9).astype("int64"),
            "latitude": df["latitude"].astype("float64"),
            "longitude": df["longitude"].astype("float64"),
        }
    )


def main() -> None:
    df = pd.read_csv(SRC, dtype={"user": str})
    print("rows", len(df), "users", df["user"].nunique(), file=sys.stderr)
    shuffled = df.sample(frac=1.0, random_state=42).reset_index(drop=True)
    shuffled.to_csv(DATA / "geolife_unsorted_full.csv", index=False)
    to_sm(df).to_parquet(DATA / "geolife_sparkmobility_sorted.parquet", index=False)
    to_sm(shuffled).to_parquet(DATA / "geolife_sparkmobility_unsorted.parquet", index=False)
    sm = to_sm(df)
    meta = {
        "rows": len(df),
        "longitude": [float(sm.longitude.min()), float(sm.longitude.max())],
        "latitude": [float(sm.latitude.min()), float(sm.latitude.max())],
        "t_min": int(sm.utc_timestamp.min()),
        "t_max": int(sm.utc_timestamp.max()),
        "time_zone": "Asia/Shanghai",
    }
    (DATA / "geolife_sparkmobility_meta.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
