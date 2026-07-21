"""Minimal smoke test for scikit-mobility: build a TrajDataFrame and compute
a basic individual mobility measure (jump lengths).
"""
import pandas as pd

import skmob
from skmob.measures.individual import jump_lengths

data = {
    "lat": [41.9, 42.0, 42.1, 40.7, 40.8],
    "lng": [12.5, 12.5, 12.6, -74.0, -74.0],
    "datetime": pd.date_range("2020-01-01", periods=5, freq="h"),
    "uid": [1, 1, 1, 2, 2],
}

tdf = skmob.TrajDataFrame(data, latitude="lat", longitude="lng", datetime="datetime", user_id="uid")
print(tdf)

print("\nJump lengths per user:")
print(jump_lengths(tdf))
