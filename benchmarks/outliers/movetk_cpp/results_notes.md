# MoveTK outliers — coverage notes

## Xeon-only, as of 2026-08-30

Everything in `results/raw/` came from the Xeon Silver 4316 host. There is
no per-CPU directory split here (unlike the Python table runners' `py3xx_*`
convention), and the hyperfine JSONs don't record which host ran them.
Ryzen and Core i7 have never run this suite. See `MULTI_CPU_BENCHMARKS.md`
and `CLAUDE.md` for the wider pattern (MoveTK is easy to miss in a
multi-CPU audit since it's outside `run_table_benchmarks.py`).

## `smart_greedy` is intentionally excluded

Documented inline in `run_hyperfine.sh`: a standalone timed run at just
100k rows didn't finish in 5+ minutes (same tail-duplication inefficiency
fastmob's own SmartGreedy had before it was fixed — see
`fastmob-core/src/preprocessing/outliers/greedy.rs`). `greedy` and `zheng`
are both fast (~6-7s at 4M rows) and are the only two swept.

When this suite is eventually run on Ryzen/Core i7, reuse this same
`greedy`+`zheng`-only scope unless smart_greedy's underlying performance
has since changed enough to be worth re-testing.
