"""Raw-Brightkite loaders and the visit-like input builder (pandas/polars imported lazily, stdlib-only at import).

Used by suites whose operations take a visit table (``user_id``, ``start_timestamp``, ``end_timestamp``,
``location_id``, ``purpose``). ``measures`` vendors its own copy for the sorted/unsorted CSV pair; this module is for the
raw ``loc-brightkite_totalCheckins.txt.gz`` download.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location id"]


def load_brightkite_pandas(data_path: Path) -> Any:
    import pandas as pd

    df = pd.read_csv(data_path, sep="\t", header=None, names=BRIGHTKITE_COLUMNS)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"], errors="coerce")
    return df


def load_brightkite_polars(data_path: Path) -> Any:
    import polars as pl

    # rechunk: polars leaves one chunk per parser split; the Rust kernels take one contiguous slice.
    return pl.read_csv(
        data_path, separator="\t", has_header=False, new_columns=BRIGHTKITE_COLUMNS, try_parse_dates=True, rechunk=True
    )


def make_visit_input(df: Any) -> Any:
    """Visit-like frame (same backend as ``df``) from a raw Brightkite frame, sorted by (user, start)."""
    import pandas as pd

    is_polars = df.__class__.__module__.startswith("polars")
    pdf = df.to_pandas() if is_polars else df.copy()
    visits = pdf.rename(columns={"user": "user_id", "check-in_time": "start_timestamp", "location id": "location_id"})
    visits["start_timestamp"] = pd.to_datetime(visits["start_timestamp"], errors="coerce")
    visits["datetime"] = visits["start_timestamp"]
    visits["end_timestamp"] = visits["start_timestamp"] + pd.Timedelta(minutes=30)
    visits["area"] = visits["location_id"].astype(str)
    purpose_codes = pd.factorize(visits["location_id"], sort=False)[0] % 8
    visits["purpose"] = [f"ACTIVITY_{code}" for code in purpose_codes]
    visits = visits.sort_values(["user_id", "start_timestamp"], kind="mergesort").reset_index(drop=True)
    if is_polars:
        import polars as pl

        return pl.from_pandas(visits)
    return visits
