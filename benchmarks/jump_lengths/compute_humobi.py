"""jump_lengths benchmark: read + compute, for HuMobi.

humobi.measures.collective.jump_lengths is byte-identical to the
.individual copy (verified via inspect.getsource) -- kept as .collective
here to match FASTMOB_API_COMPARISION.csv's matched name.
"""
import argparse

import pandas as pd
from humobi.structures import trajectory as tr
from humobi.measures.collective import jump_lengths


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    df = df.rename(columns={"user": "id", "check-in_time": "datetime", "latitude": "lat", "longitude": "lon"})
    tframe = tr.TrajectoriesFrame(df, {"names": ["id", "datetime", "lat", "lon"], "crs": 4326})
    result = jump_lengths(tframe)
    print(len(result))


if __name__ == "__main__":
    main()
