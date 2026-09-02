# Ryzen 9 9950X3D trajectory_hierarchy notes

## 2026-09-01: first labeled run on this host

Per `REMAINING_BENCHMARKS_PLAN.md`'s "Known traps" note, the existing
committed `results/raw/` predates any host labeling and its provenance is
unknown -- left untouched. This run writes to its own labeled directory
(`results/py312_amd_ryzen_9_9950x3d_32c/raw/`) via two small additions:

- `run_suite.sh` and `analyze_results.py` gained a `RESULTS_ROOT` env var
  (default `results`, backward compatible) so a per-host run doesn't clobber
  the unlabeled one. Invoked as:
  ```
  FASTMOB_PYTHON=/home/gustavo/fastmob/.venv/bin/python \
  RESULTS_ROOT=results/py312_amd_ryzen_9_9950x3d_32c \
  ./run_suite.sh
  RESULTS_ROOT=results/py312_amd_ryzen_9_9950x3d_32c python3 analyze_results.py
  ```
- fastmob's nightly-branch `.venv` had a stale compiled extension (missing
  symbols current source imports) -- rebuilt via `env -u CONDA_PREFIX uv run
  --no-sync maturin develop --release` from `/home/gustavo/fastmob`, per the
  README's own documented fix for this exact situation.

All 4 tiers (n5/n20/n60/full) x 2 fastmob backends + trackintel all
completed. trackintel's `generate_tours` raised the same
`AssertionError: dtype of started_at is object but has to be datetime64
and timezone aware` at n20/n60/full that the README already documents as a
real trackintel-side robustness issue (not new, not a bug in this
benchmark) -- recorded as `status="error"` for that stage, sweep continued
normally. No other errors. Full per-stage numbers in
`trajectory_hierarchy_benchmark.md`/`.csv` in this directory.
