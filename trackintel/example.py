"""Minimal smoke test for trackintel: build a Positionfixes GeoDataFrame and
generate staypoints from it.
"""
import geopandas as gpd
import pandas as pd
from shapely.geometry import Point

import trackintel as ti

df = pd.DataFrame(
    {
        "user_id": [0, 0, 0, 0, 0, 0],
        "tracked_at": pd.date_range(
            "2020-01-01", periods=6, freq="10min", tz="UTC"
        ),
        "geometry": [
            Point(8.5, 47.4),
            Point(8.5, 47.4),
            Point(8.5, 47.4),
            Point(8.5, 47.4),
            Point(8.55, 47.45),
            Point(8.55, 47.45),
        ],
    }
)
pfs = ti.Positionfixes(gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326"))
print(pfs)

pfs, staypoints = pfs.generate_staypoints(
    method="sliding", dist_threshold=100, time_threshold=5.0
)
print("\nGenerated staypoints:")
print(staypoints)
