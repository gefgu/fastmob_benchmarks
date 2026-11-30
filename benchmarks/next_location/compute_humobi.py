"""next_location benchmark: population-scale HuMobi `predictors.markov.MarkovChain`,
timed per-stage in-process, to directly compare against fastmob's
`NextLocationPredictor.fit()`/`.predict()` -- see `compute_fastmob.py` and
`fastmob.models.next_location`'s own module docstring, which
names `MarkovChain` (`.move`/`.move_from_build`) as its HuMobi analogue.

HuMobi has no population-level "fit every user at once" API of its own -- the
closest real HuMobi entry point is `predictors.wrapper.markov_wrapper`'s own
per-user training loop (`for uid, train_values in train_frame.groupby(level=0):
predictions_dic[uid] = MarkovChain(list(train_values.values), state_size)`),
reused here verbatim as the "fit" stage rather than calling `markov_wrapper()`
itself (which additionally does a train/test split and an online evaluation walk
-- a different, evaluation-shaped job from plain fit()+predict()).

Unlike fastmob (one parallel Rust call fits every user's model at once -- see
`markov_fit_indexed` in fastmob's Rust core),
each user's `MarkovChain` is built sequentially in pure Python here. That
asymmetry is the real, expected shape of this comparison, not a benchmark
artifact.

Prediction uses `MarkovChain.move_from_build(horizon=order + 1, update=False)`,
which internally calls `.move()` once per predicted step -- a **stochastic** draw
(`np.random.choice` weighted by observed transition frequency), unlike fastmob's
**deterministic** top-1-by-count argmax (fastmob's Rust `predict_one`). Do
not expect the two libraries' predicted locations to agree row-for-row even when
their underlying transition counts are identical -- see README.md. `update=False`
means `move_from_build` never mutates `self.sequence`/`self.model` (it slices a
*copy* of the tail before appending predictions to that copy), so the same fitted
model can be re-timed across iterations safely.

Order 0 is deliberately never exercised here: HuMobi's own `move_from_build` slices
`self.sequence[-self.state_size:]`, and Python's `x[-0:]` means the *whole* list,
not an empty one -- a real HuMobi-side quirk at `state_size=0`, not something to
route around in this benchmark's scripts.

Run through HuMobi's own environment (`scripts/setup_benchmark_env.sh`; `$HUMOBI_PYTHON` overrides
`.venvs/humobi`):
    $HUMOBI_PYTHON benchmarks/next_location/compute_humobi.py \
        --data "${FASTMOB_BENCH_DATA:-data}/brightkite_users_n500.csv" --label n500 --order 2
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd
from humobi.predictors.markov import MarkovChain

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import run_timed_stage, write_json  # noqa: E402


def load_sequences(data_path: Path, order: int) -> dict:
    """Load + filter to users with > order observations (matches compute_fastmob.py)."""
    df = pd.read_csv(data_path)
    sequences = {uid: list(values) for uid, values in df.groupby("user")["location_id"]}
    return {uid: seq for uid, seq in sequences.items() if len(seq) > order}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--label", required=True)
    parser.add_argument("--order", type=int, default=2)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent / "results" / "raw")
    args = parser.parse_args()

    sequences = load_sequences(args.data, args.order)
    n_rows = sum(len(seq) for seq in sequences.values())
    n_users = len(sequences)
    print(f"Loaded {n_rows:,} rows / {n_users:,} eligible users (order={args.order}) for tier '{args.label}'")

    stages: dict[str, dict] = {}

    def stage_fit():
        return {uid: MarkovChain(seq, args.order) for uid, seq in sequences.items()}

    print("Stage: fit")
    models, stages["fit"] = run_timed_stage(stage_fit, iterations=args.iterations)

    def stage_predict():
        return {uid: model.move_from_build(horizon=args.order + 1, update=False) for uid, model in models.items()}

    print("Stage: predict")
    predictions, stages["predict"] = run_timed_stage(stage_predict, iterations=args.iterations)
    print(f"  -> {len(predictions):,} predictions")

    payload = {
        "metadata": {
            "library": "humobi",
            "label": args.label,
            "order": args.order,
            "data_path": str(args.data),
            "n_rows": n_rows,
            "n_users": n_users,
            "iterations": args.iterations,
        },
        "stages": stages,
    }
    output_path = args.output_dir / f"humobi_order{args.order}_{args.label}.json"
    write_json(payload, output_path)
    print(f"\nWrote {output_path}")


if __name__ == "__main__":
    main()
