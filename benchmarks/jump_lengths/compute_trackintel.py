"""jump_lengths benchmark: read + compute, for trackintel.

trackintel's Positionfixes has no jump_length()/all-in-one method (verified
directly against the installed package) -- the real vectorized primitive is
trackintel.geogr.point_haversine_dist, applied here with a manual shift +
per-user-boundary NaN mask (same pattern as TransBigData's getdistance).
"""
import argparse

import geopandas as gpd
import numpy as np
import pandas as pd
import trackintel as ti
from trackintel.geogr import point_haversine_dist


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df["tracked_at"] = pd.to_datetime(df["check-in_time"], utc=True)
    gdf = gpd.GeoDataFrame(
        df, geometry=gpd.points_from_xy(df["longitude"], df["latitude"]), crs="EPSG:4326"
    )
    gdf = gdf.rename(columns={"user": "user_id"}).sort_values(
        ["user_id", "tracked_at"], kind="mergesort"
    ).reset_index(drop=True)
    pfs = ti.Positionfixes(gdf)

    lon = pfs.geometry.x.to_numpy()
    lat = pfs.geometry.y.to_numpy()
    user = pfs["user_id"].to_numpy()

    dist = np.full(len(pfs), np.nan)
    dist[1:] = point_haversine_dist(lon[:-1], lat[:-1], lon[1:], lat[1:])
    dist[1:][user[1:] != user[:-1]] = np.nan

    print(int(np.sum(~np.isnan(dist))))


if __name__ == "__main__":
    main()
