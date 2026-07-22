"""jump_lengths benchmark: read + compute, for PTRAIL."""
import argparse

import pandas as pd
from ptrail.core.TrajectoryDF import PTRAILDataFrame
from ptrail.features.kinematic_features import KinematicFeatures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"], utc=True).dt.tz_localize(None)
    traj = PTRAILDataFrame(
        data_set=df, latitude="latitude", longitude="longitude", datetime="check-in_time", traj_id="user"
    )
    result = KinematicFeatures.create_distance_column(traj)
    print(len(result))


if __name__ == "__main__":
    main()
