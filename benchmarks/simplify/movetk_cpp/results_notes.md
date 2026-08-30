# MoveTK simplify — coverage notes

## Xeon-only, as of 2026-08-30

Everything in `results/raw/` came from the Xeon Silver 4316 host. There is
no per-CPU directory split here (unlike the Python table runners' `py3xx_*`
convention), and the hyperfine JSON doesn't record which host ran it.
Ryzen and Core i7 have never run this suite. See `MULTI_CPU_BENCHMARKS.md`
and `CLAUDE.md` for the wider pattern (MoveTK is easy to miss in a
multi-CPU audit since it's outside `run_table_benchmarks.py`).

## Only `douglas_peucker` has ever been measured

`build.sh` compiles all four binaries (`simplify_chan_chin`,
`simplify_imai_iri`, `simplify_douglas_peucker`, `simplify_baseline`), but
unlike `benchmarks/outliers/movetk_cpp/`, there is no `run_hyperfine.sh`
here — only `douglas_peucker` has ever actually been run and measured.
`chan_chin` and `imai_iri` are a real, unexplained gap, not an intentional
exclusion (no documented reason exists anywhere, unlike outliers'
`smart_greedy`). Closing it means writing a `run_hyperfine.sh` for this
suite first, modeled on outliers' own script.
