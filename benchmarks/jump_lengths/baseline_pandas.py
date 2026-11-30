"""Shared baseline for the jump_lengths benchmark's 7 Python libraries.

Reads the given CSV into a plain pandas DataFrame and does nothing else --
no dtype coercion, no datetime parsing, no geometry construction. Those are
library-specific compute work, counted in each library's own compute_*.py
script, not here.

Must be run through EACH library's own interpreter (``.venvs/<lib>``; not one shared
environment), since the whole point is to cancel out that specific Python's
process-startup + import overhead, which differs meaningfully across environments.
"""
import argparse

import pandas as pd


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    print(len(df))


if __name__ == "__main__":
    main()
