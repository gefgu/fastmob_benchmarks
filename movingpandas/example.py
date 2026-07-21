"""Minimal smoke test for MovingPandas: build a Trajectory from a GeoDataFrame
and compute basic derived measures (speed, distance, duration).
"""
import geopandas as gpd
import movingpandas as mpd
import pandas as pd
from shapely.geometry import Point

df = pd.DataFrame(
    {
        "geometry": [
            Point(0, 0),
            Point(0, 0.001),
            Point(0.001, 0.001),
            Point(0.001, 0.002),
        ],
        "t": pd.date_range("2020-01-01", periods=4, freq="min"),
    }
)
gdf = gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326")
gdf = gdf.set_index("t")

traj = mpd.Trajectory(gdf, traj_id=1)
print(traj)
print("\nLength (m):", traj.get_length())
print("Duration:", traj.get_duration())

traj.add_speed(overwrite=True)
print("\nWith speed column:")
print(traj.df)
