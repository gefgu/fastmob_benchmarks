# fastmob_benchmarks: agent and session conventions

Current work and handoff: `docs/journal_plan.md`. Read first: `METHODOLOGY.md` (the measurement protocol; it wins on any conflict), `CONTRIBUTING.md` (dev setup, how
to add libraries/suites), `docs/coverage_matrix.md` (what exists). Shared code is `benchmarks/_common/`.

Raw results, data, environments and logs are git-ignored and created locally; never commit them or any dataset.
The exception is the exported summaries in `published/` (CSVs, `RESULTS.md`, charts). Pre-protocol results live only at the git tag
`pre-protocol-archive`.

## Rules

- **Average, not minimum.** Tables and plots report `average_seconds` (the mean). Memory is one peak-RSS reading
  per case and is unaffected.
- **One fastmob benchmark process at a time, system-wide.** fastmob's polars backend is multi-threaded, so two
  concurrent fastmob processes skew each other. This holds across suites, not just within one: do not launch several
  per-suite background jobs together. Use one sequential driver (`scripts/run_campaign.sh`) for all fastmob work.
  Only after that queue is drained may single-threaded comparison-library cases run concurrently (exploratory only).
- **Indexed vs Presorted must change the real data order.** Indexed = a genuinely unsorted file (or the seeded
  shuffle of the sorted head for sub-full sizes), no presorted kwarg, for every library. Presorted = the sorted file,
  plus `presorted=True`/`is_sorted=True` for fastmob operations that accept it. Never toggle a flag against a single
  already-sorted file. Details: METHODOLOGY.md section 2.
- **Do not add a case-library or backend filter when backfilling** unless you mean to drop comparison-library cases:
  those cases carry `backend=None`, so `--case-backends pandas polars` silently excludes them.
- **Check coverage outside the Python runners.** The MoveTK C++ suites (`benchmarks/{outliers,simplify,preprocessing,
  jump_lengths}/movetk_cpp/`) are run by their own `run_benchmarks.py`, not by a table runner.

## Table notes

A table note is 1-3 lines: cell format, symbol legend (`n/a`, `>timeout`, `*`), at most one caveat. It must read as
paper text and must **not** point at any notes file. Longer material (bugs found, dataset choices, per-library
verification) goes in a companion `<table-name>_notes.md` in the same directory as the table, un-referenced from the
table. Since raw results are git-ignored, such notes exist only in a local results tree.

## Plots

Legend and layout rules for the runtime/memory figures (library colour, CPU + input-order markers, 3 x 2 layout, row
bands, error bars) are in `docs/plots.md`. Code: `benchmarks/plot_benchmarks.py`, `benchmarks/plotting_common.py`.

## Working in this repo

- Tests: `.venv/bin/python -m pytest -q -m "not slow" benchmarks tests`. Never run benchmarks to "check" a change.
- Do not edit `uv.lock` or `benchmarks/environments/*.txt` by hand; regenerate them and say why.
- Keep documentation factual: no claims that are not backed by the tree or by a recorded checkpoint.
