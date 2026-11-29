# Legacy (historical, not part of the paper pipeline)

Scripts that drove fastmob's original benchmark pipeline (`run_full_benchmark_suite.sh`,
`populate_*_cache.sh`, `plot_all_comparisons.sh`, memray/samply/scalene wrappers, ...).
They write to the flat `benchmarks/results/` tree, expect `.venv-*` environments and
`tests/populate_*_cache.py` files that stayed in the fastmob repository, and predate the
protocol in `METHODOLOGY.md`. Kept only so past results in `benchmarks/results/` stay
interpretable; they are not expected to run as-is. Use `scripts/reproduce.sh` instead.
