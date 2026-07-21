"""Minimal smoke test for HuMobi: build a TrajectoriesFrame from an in-memory
DataFrame and run a basic measure on it.
"""
import pandas as pd

from humobi.structures import trajectory as tr
from humobi.measures.individual import jump_lengths

df = pd.DataFrame(
    {
        "id": ["a", "a", "a", "b", "b"],
        "datetime": pd.date_range("2020-01-01", periods=5, freq="h"),
        "lat": [41.9, 42.0, 42.1, 40.7, 40.8],
        "lon": [12.5, 12.5, 12.6, -74.0, -74.0],
    }
)

tframe = tr.TrajectoriesFrame(
    df, {"names": ["id", "datetime", "lat", "lon"], "crs": 4326}
)
print(tframe)

print("\nJump lengths between consecutive records:")
print(jump_lengths(tframe))
