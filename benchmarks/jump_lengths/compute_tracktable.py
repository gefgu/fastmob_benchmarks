"""jump_lengths benchmark: read + compute, for Tracktable.

No vectorized DataFrame path exists in this library -- must manually build
one Trajectory per user from a list of TrajectoryPoint objects, then call
geomath.distance() pairwise in a loop. This is the most manual/expensive
of the 7 Python libraries (flagged as the performance-risk outlier).
"""
import argparse
import datetime

import pandas as pd
from tracktable.core import geomath
from tracktable.domain.terrestrial import Trajectory, TrajectoryPoint


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df["ts"] = pd.to_datetime(df["check-in_time"], utc=True)
    df = df.sort_values(["user", "ts"], kind="mergesort")

    n_distances = 0
    for uid, group in df.groupby("user", sort=False):
        points = []
        for row in group.itertuples(index=False):
            p = TrajectoryPoint()
            p[0], p[1] = row.longitude, row.latitude
            p.timestamp = row.ts.to_pydatetime()
            p.object_id = str(uid)
            points.append(p)
        if len(points) < 2:
            continue
        traj = Trajectory.from_position_list(points)
        for i in range(len(traj) - 1):
            geomath.distance(traj[i], traj[i + 1])
            n_distances += 1

    print(n_distances)


if __name__ == "__main__":
    main()
