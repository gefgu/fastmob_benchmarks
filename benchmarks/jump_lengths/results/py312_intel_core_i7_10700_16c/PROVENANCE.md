# jump_lengths: i7-10700 provenance

`REMAINING_BENCHMARKS_PLAN.md` flagged this suite the same way as
`trajectory_hierarchy`: `results/raw/` is a flat, unlabeled, gitignored
directory that any host's `run_hyperfine.sh` writes to, with no `cpu_model`
recorded anywhere in the JSON, so a second host's run silently overwrites
the first's data with no way to tell it happened.

This directory is a labeled snapshot of a genuine i7-10700 run
(2026-09-02): all 20 `results/raw/*.json` hyperfine exports plus the
derived `jump_lengths_benchmark.csv`/`.md` from `analyze_results.py`,
copied here immediately after the run so a future Xeon/Ryzen run of this
same suite can't erase it.

## Run summary

All 7 Python libraries (scikitmobility, ptrail, transbigdata, trackintel,
humobi, tracktable, movingpandas) plus MoveTK's compiled `jump_lengths_baseline`/
`jump_lengths_bench` binaries ran cleanly via `run_hyperfine.sh` — 40/40
(library, size) cells report `status: ok` in the final table, no timeouts,
no errors. fastmob's own two rows are cited from
`fastmob/benchmarks/results/fastmob_spatial_speed_sorted_{pandas,polars}.json`
per this suite's existing design (fastmob itself is not re-run here).

Two venvs (`humobi`, `tracktable`) didn't exist on this host before this
session and were built fresh (`uv venv` + each library's README instructions);
`tracktable`'s `requirements.txt` doesn't include `pandas`, which
`compute_tracktable.py` needs for CSV loading — added separately. `hyperfine`
itself wasn't installed; added via a small dedicated conda env
(`.hyperfine-env/`, repo root) rather than the user's `anaconda3` base env,
after an earlier attempt to install it into `base` with `--override-channels`
turned out to force a full, extremely slow re-solve of that whole large
pre-existing environment — killed before it made any changes, confirmed
`base` was untouched, and used an isolated env instead. All 7 Python
libraries and both MoveTK binaries were smoke-tested individually before
committing to the full hyperfine sweep.

`jump_lengths/movetk_cpp` (a separate line item in `REMAINING_BENCHMARKS_PLAN.md`,
initially thought to need a new `run_benchmarks.py` written from scratch)
turned out to already be covered by this same `run_hyperfine.sh` — it has
its own MoveTK section (`movetk_all_baseline`/`movetk_all_full`), which just
needed the binaries built (`jump_lengths/movetk_cpp/build.sh`, which already
existed but had never been run on any host). No new harness code was needed.
