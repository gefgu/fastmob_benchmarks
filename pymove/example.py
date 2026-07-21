"""Minimal smoke test for PyMove: build a MoveDataFrame and compute basic
distance/time/speed features between consecutive points.
"""
import pandas as pd

from pymove import MoveDataFrame

data = {
    "lat": [41.9, 42.0, 42.1, 40.7, 40.8],
    "lon": [12.5, 12.5, 12.6, -74.0, -74.0],
    "datetime": pd.date_range("2020-01-01", periods=5, freq="h").astype(str),
    "id": ["a", "a", "a", "b", "b"],
}

move_df = MoveDataFrame(
    data=data, latitude="lat", longitude="lon", datetime="datetime", traj_id="id"
)
print(move_df)

move_df.generate_dist_time_speed_features()
print("\nWith distance/time/speed features:")
print(move_df)
