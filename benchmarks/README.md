# benchmarks/

One directory per suite; each has a `run_table_benchmarks.py` (or a documented equivalent), a `results/` tree
labelled `<pyXYZ>_<cpu>_<N>c[_variant]/`, and short paper-ready tables with a companion `*_notes.md`.

- **Protocol:** [`../METHODOLOGY.md`](../METHODOLOGY.md). Shared code: [`_common/`](_common/)
  (`measure`, `metadata`, `env`, `datasets`).
- **What exists and who owns it:** [`../docs/coverage_matrix.md`](../docs/coverage_matrix.md).
- **Protocol:** every harness runs on `_common` (see the implementation table in the methodology); results older than the protocol are re-measured automatically.
- **Figures:** `plot_benchmarks.py` (paper figures; legend rules in `../CLAUDE.md`); `../scripts/make_benchmark_figures.py`
  builds fastmob's docs figures from the same raw results.
- **Legacy engines** (`individual/`, `collective/`, `evaluation/`, `models/`, `privacy/speed_suite.py`, the
  `*_yjmob_large_scale.py` scripts, `utils.py`, `benchmark_env.py`) are kept only because live suites import them;
  they do not follow the protocol and must not feed paper tables.
- **Environments:** `environments/locks/<library>.txt` freezes each library's package set.

Quick start: `bash ../scripts/reproduce.sh help`.
