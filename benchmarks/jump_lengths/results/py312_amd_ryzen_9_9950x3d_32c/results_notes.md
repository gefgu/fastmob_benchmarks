# Ryzen 9 9950X3D jump_lengths notes

## 2026-09-01: first labeled run on this host, one contention incident fixed

Per `REMAINING_BENCHMARKS_PLAN.md`'s "Known traps" note, the existing
committed `results/jump_lengths_benchmark.csv`/`.md` at the top level predate
any host labeling ("host unknown") and were left untouched. This run writes
to its own labeled directory via a new `RESULTS_ROOT` env var added to
`run_hyperfine.sh`/`analyze_results.py` (default `results`, backward
compatible):

```
RESULTS_ROOT=results/py312_amd_ryzen_9_9950x3d_32c ./run_hyperfine.sh
RESULTS_ROOT=results/py312_amd_ryzen_9_9950x3d_32c python3 analyze_results.py
```

Setup done fresh on this host: built `hyperfine` from source via `cargo
install hyperfine` (no system package, no sudo on this host; apt has it but
requires a password prompt), created a `tracktable/.venv` (`uv venv
--python 3.11` + `uv pip install tracktable pandas`, not previously set up
here), and ran `prepare_data.py` to produce all 5 `brightkite_sorted_*.csv`
tiers (only the 4M one existed already).

## MoveTK-compile contention on `ptrail_all_full`, fixed with a clean rerun

The MoveTK C++ toolchain bootstrap (`scripts/setup_movetk_ryzen.sh`, see
`../../../../../movetk/README.md` and that script's own comments) was
running concurrently in the background to save wall-clock time, on the
assumption that its `conda create`/git-clone phases are I/O-bound and safe
to overlap with hyperfine timing. That held right up until movetk's
`cmake --build -- -j $(nproc)` step launched (compiling the full library +
test suite across all 32 cores) at ~10:57, which overlapped with
`ptrail_all_full`'s hyperfine run (started ~10:56:25). The first attempt's
`ptrail_all_full.json` showed real damage: 100k-row mean 1.966s ± 0.933s
(vs. a clean 1.53s ± 0.05s on rerun) and a 1M-row run with hyperfine's own
"first run significantly slower" warning. Confirmed via file-mtime
cross-referencing against the build log's timestamps, not just the
in-line "statistical outliers detected" hyperfine warnings (those alone
aren't proof of contention -- the mtime overlap is).

Fixed by waiting for the movetk build to finish (confirmed via `ps -ef`
showing no `cmake`/`cc1plus`/`make` processes) and rerunning just that one
case standalone once the host was quiet:
```
hyperfine --warmup 1 --min-runs 10 \
  --parameter-list data_file <5 sizes> \
  --export-json results/py312_amd_ryzen_9_9950x3d_32c/raw/ptrail_all_full.json \
  --command-name "{data_file}" \
  "timeout 300 ../../ptrail/.venv/bin/python compute_ptrail.py --data {data_file}"
```
Clean result: 1k 1.233s, 10k 1.303s, 100k 1.534s, 1M 3.695s, 4M 47.08s (all
low stddev, no outlier warnings). Table/CSV regenerated from this clean
file. Lesson for future sessions: **don't background a fresh C++ toolchain
build (or any full-core compile) concurrently with a hyperfine sweep on the
same host** -- the conda/git-clone phases are fine to overlap, but the
`cmake --build` step is not; serialize that specific step against any
in-progress timing run.

## `movetk` row: filled in after building the binaries (no new script needed)

MoveTK's `jump_lengths_baseline`/`jump_lengths_bench` binaries didn't exist
at the time of the first sweep (`movetk_cpp`'s toolchain hadn't been built
on this host yet). `run_hyperfine.sh`'s MoveTK section was patched to skip
gracefully (existence-check guard) rather than fail the whole script when
the binaries are missing -- see the script's own comment.

The `REMAINING_BENCHMARKS_PLAN.md` entry for "jump_lengths/movetk_cpp"
suggested writing a new GNU-time-based `run_benchmarks.py` mirroring
`outliers/movetk_cpp`'s pattern. That turned out to be the wrong model for
*this* suite specifically: `jump_lengths` already has its MoveTK comparison
fully integrated into `run_hyperfine.sh`/`analyze_results.py` (hyperfine
timing + baseline subtraction, same as the other 7 libraries, with its own
`jump_lengths_baseline.cpp` C++ baseline binary already reusing this
suite's existing convention) -- `analyze_results.py`'s `LIBRARIES` list
already includes `"movetk"` and expects hyperfine-format
`movetk_all_{baseline,full}.json`. Writing a separate GNU-time script would
have produced an incompatible, disconnected result the table couldn't use.
Once `movetk/movetk_cpp` (i.e. `../../../movetk`) was built via
`benchmarks/{outliers,simplify,jump_lengths}/movetk_cpp/build.sh`, the
right move was just running the already-guarded MoveTK section standalone
(no need to re-pay the whole 7-library sweep):
```
hyperfine --warmup 1 --min-runs 10 --parameter-list data_file <5 sizes> \
  --export-json results/py312_amd_ryzen_9_9950x3d_32c/raw/movetk_all_baseline.json \
  --command-name "{data_file}" "timeout 300 <jump_lengths_baseline> {data_file}"
# same for jump_lengths_bench -> movetk_all_full.json
```
`outliers/movetk_cpp` and `simplify/movetk_cpp` are the suites that
genuinely lacked any MoveTK integration and did need (and got) their own
GNU-time `run_benchmarks.py` runs -- see their own `results/
amd_ryzen_9_9950x3d_32c/` directories and results_notes.md.

The 100k-row `movetk_all_full` case showed a real, reproducible bimodal
split across two separate hyperfine invocations (roughly half the runs at
~101ms, half at ~200ms -- not random noise, the same ~50/50 split
recurred on rerun with different `--warmup`/`--min-runs`), while 1M and 4M
were stable and nearly identical across both attempts (602ms/1.91s both
times). Most likely explanation: Ryzen 9950X3D's asymmetric CCD layout (one
CCD has the 3D V-Cache, one doesn't) occasionally schedules this
short-lived process onto the non-cache CCD. Not something a longer warmup
fixed, and not evidence of contention with other work on this host (no
compile or other benchmark was running during either attempt) -- recorded
as a genuine host characteristic, not smoothed over.
