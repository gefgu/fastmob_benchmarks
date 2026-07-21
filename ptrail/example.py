"""Minimal smoke test for PTRAIL: build a PTRAILDataFrame from an in-memory
DataFrame and compute a basic spatial feature (distance between consecutive
points).
"""
import pandas as pd

from ptrail.core.TrajectoryDF import PTRAILDataFrame
from ptrail.features.kinematic_features import KinematicFeatures

df = pd.DataFrame(
    {
        "id": ["a", "a", "a", "b", "b"],
        "datetime": pd.date_range("2020-01-01", periods=5, freq="h"),
        "lat": [41.9, 42.0, 42.1, 40.7, 40.8],
        "lon": [12.5, 12.5, 12.6, -74.0, -74.0],
    }
)

traj = PTRAILDataFrame(
    data_set=df,
    latitude="lat",
    longitude="lon",
    datetime="datetime",
    traj_id="id",
)
print(traj)

result = KinematicFeatures.create_distance_column(traj)
print("\nWith Distance column:")
print(result[["lat", "lon", "Distance"]])
