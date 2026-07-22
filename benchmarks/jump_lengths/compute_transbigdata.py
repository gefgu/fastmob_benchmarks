"""jump_lengths benchmark: read + compute, for TransBigData.

tbd.getdistance is a pure vectorized haversine on two coordinate pairs with
no user/trajectory awareness -- per-user jump lengths assembled manually via
groupby + shift, masking the first row of each user group to NaN.
"""
import argparse

import pandas as pd
import transbigdata as tbd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df = df.sort_values(["user", "check-in_time"], kind="mergesort").reset_index(drop=True)

    prev_lon = df.groupby("user")["longitude"].shift()
    prev_lat = df.groupby("user")["latitude"].shift()
    df["dist"] = tbd.getdistance(prev_lon, prev_lat, df["longitude"], df["latitude"])

    print(df["dist"].notna().sum())


if __name__ == "__main__":
    main()
