"""jump_lengths benchmark: read + compute, for scikit-mobility.

fastmob's own reference implementation -- same kwargs fastmob's
benchmark BenchmarkSpec uses (merge=False).
"""
import argparse

import pandas as pd
import skmob
from skmob.measures.individual import jump_lengths


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    tdf = skmob.TrajDataFrame(
        df, latitude="latitude", longitude="longitude", datetime="check-in_time", user_id="user"
    )
    result = jump_lengths(tdf, show_progress=False, merge=False)
    print(len(result))


if __name__ == "__main__":
    main()
