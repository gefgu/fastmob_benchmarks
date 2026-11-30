"""next_location benchmark: fastmob's `NextLocationPredictor.fit()`/`.predict()`,
timed per-stage in-process.

Directly ported from -- and benchmarked here against -- HuMobi's
`predictors.markov.MarkovChain` (see `fastmob.models.next_location`'s own module
docstring and `compute_humobi.py`). fastmob fits
one order-k (+backoff) Markov model per user in a **single parallel (rayon) Rust
call** across the whole population (`markov_fit_indexed` in fastmob's Rust core); HuMobi builds one Python `MarkovChain` object per user in a
**sequential Python loop** -- see `compute_humobi.py`'s module docstring for why
that asymmetry is the real, expected shape of this comparison, not a benchmark
artifact.

Reads the Brightkite user-tier CSVs written by `prepare_data.py`
(`<data>/brightkite_users_*.csv`; `scripts/fetch_data.sh` fetches the raw download). They carry a
native `location_id` column, so no H3 tessellation is needed (unlike the YJMob100K inputs of
`../social_recast`/`../mobility_laws`; see `prepare_yjmob_data.py`).

Both scripts filter to users with more than `order` observations (the minimum for
a Markov chain of that order to have any transitions at all) so the two libraries
compare the identical population -- see `compute_humobi.py`'s `load_sequences`.

Run through the fastmob interpreter (`scripts/setup_env.sh`; `$FASTMOB_PYTHON` overrides):
    $FASTMOB_PYTHON benchmarks/next_location/compute_fastmob.py \
        --data "${FASTMOB_BENCH_DATA:-data}/brightkite_users_n500.csv" --label n500 --order 2 --backend pandas
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import run_timed_stage, write_json  # noqa: E402


def load_frame(data_path: Path, backend: str, order: int):
    """Load + filter to users with > order observations (see module docstring)."""
    if backend == "polars":
        import polars as pl

        df = pl.read_csv(data_path, try_parse_dates=True)
        counts = df.group_by("user").len()
        eligible = counts.filter(pl.col("len") > order).select("user")
        df = df.join(eligible, on="user", how="inner")
    else:
        import pandas as pd

        df = pd.read_csv(data_path)
        df["check-in_time"] = pd.to_datetime(df["check-in_time"])
        counts = df.groupby("user")["user"].transform("size")
        df = df[counts > order].reset_index(drop=True)
    return df


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--label", required=True)
    parser.add_argument("--order", type=int, default=2)
    parser.add_argument("--backend", choices=["pandas", "polars"], default="pandas")
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent / "results" / "raw")
    args = parser.parse_args()

    from fastmob.models import NextLocationPredictor

    df = load_frame(args.data, args.backend, args.order)
    n_rows = len(df)
    n_users = df["user"].n_unique() if args.backend == "polars" else df["user"].nunique()
    print(
        f"Loaded {n_rows:,} rows / {n_users:,} eligible users (order={args.order}) "
        f"for tier '{args.label}' (backend={args.backend})"
    )

    stages: dict[str, dict] = {}

    # Data is already stable-sorted by (user, check-in_time) -- see
    # prepare_data.py -- so started_at_col=None takes the fast
    # presorted path instead of re-sorting inside fit().
    def stage_fit():
        return NextLocationPredictor(order=args.order, backoff=True).fit(
            df,
            location_col="location_id",
            uid_col="user",
            started_at_col=None,
        )

    print("Stage: fit")
    model, stages["fit"] = run_timed_stage(stage_fit, iterations=args.iterations)

    def stage_predict():
        return model.predict(top_k=1)

    print("Stage: predict")
    predictions, stages["predict"] = run_timed_stage(stage_predict, iterations=args.iterations)
    print(f"  -> {len(predictions):,} predictions")

    payload = {
        "metadata": {
            "library": "fastmob",
            "backend": args.backend,
            "label": args.label,
            "order": args.order,
            "data_path": str(args.data),
            "n_rows": n_rows,
            "n_users": int(n_users),
            "iterations": args.iterations,
        },
        "stages": stages,
    }
    output_path = args.output_dir / f"fastmob_{args.backend}_order{args.order}_{args.label}.json"
    write_json(payload, output_path)
    print(f"\nWrote {output_path}")


if __name__ == "__main__":
    main()
