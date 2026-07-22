"""jump_lengths benchmark: read + compute, for MovingPandas.

Geometry construction (shapely Points + GeoDataFrame + DatetimeIndex) is
movingpandas-specific preprocessing, not generic CSV loading, so it counts
as part of this compute script rather than the shared baseline.

The Brightkite dataset has a handful of corrupted rows with lat/lon out of
valid range (e.g. latitude=-94.57 -- clearly a data-entry error). Most
libraries silently compute a nonsensical-but-non-crashing distance for
these; movingpandas' geopy-based geodesic distance strictly validates and
raises ValueError. Filtering them here is the same real-world GPS-noise
preprocessing any movingpandas user would need to do -- it counts as
compute work, same as geometry construction above.
"""
import argparse

import geopandas as gpd
import movingpandas as mpd
import pandas as pd
from shapely.geometry import Point


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df = df[df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)]
    df["t"] = pd.to_datetime(df["check-in_time"], utc=True)
    df["geometry"] = [Point(xy) for xy in zip(df["longitude"], df["latitude"])]
    gdf = gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326").set_index("t")

    tc = mpd.TrajectoryCollection(gdf, traj_id_col="user")
    tc.add_distance(overwrite=True, name="distance", units="km")
    print(sum(len(traj.df) for traj in tc.trajectories))


if __name__ == "__main__":
    main()
