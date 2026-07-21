"""Minimal smoke test for TransBigData: derive a grid over a bounding box and
snap sample GPS points onto it.
"""
import pandas as pd

import transbigdata as tbd

df = pd.DataFrame(
    {
        "id": ["a", "a", "a", "b", "b"],
        "lon": [114.05, 114.06, 114.07, 114.10, 114.11],
        "lat": [22.55, 22.56, 22.57, 22.60, 22.61],
    }
)

bounds = [df["lon"].min(), df["lat"].min(), df["lon"].max(), df["lat"].max()]
params = tbd.area_to_params(bounds, accuracy=500)
print("Grid params:", params)

df["LONCOL"], df["LATCOL"] = tbd.GPS_to_grid(df["lon"], df["lat"], params)
print("\nGPS points snapped to grid cells:")
print(df)
