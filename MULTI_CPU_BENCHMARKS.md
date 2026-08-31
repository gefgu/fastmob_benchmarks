# Multi-CPU benchmark guide

This repository contains two kinds of benchmark:

1. **Cross-library comparisons**: fastmob is measured against a library with
   a comparable operation, using that library's own environment.  The main
   comparison set is described in [`FASTMOB_API_COMPARISION.md`](FASTMOB_API_COMPARISION.md).
2. **fastmob-only benchmarks**: a fastmob operation, usually with pandas and
   polars backends, is measured at larger scales or for functionality that has
   no fair analogue in the comparison libraries.

The result directories are machine- and Python-version-specific.  Do not
combine JSON files from different machines into one table unless the table
explicitly labels the CPU, Python version, backend, dataset, and benchmark
configuration.

## Benchmark map

| Area | Entry point | Kind | Data and comparison scope |
|---|---|---|---|
| Trackintel/fastmob data-model preprocessing | [`benchmarks/trajectory_hierarchy/`](benchmarks/trajectory_hierarchy/) | Cross-library | GeoLife trajectory hierarchy: trackintel's `positionfixes → staypoints → triplegs → tours` pipeline versus fastmob's equivalent pipeline. `run_suite.sh` is the reference runner; `prepare_data.py` creates the GeoLife user-count tiers. |
| Preprocessing and post-processing | [`benchmarks/preprocessing/run_table_benchmarks.py`](benchmarks/preprocessing/run_table_benchmarks.py) | Cross-library plus fastmob-only rows | Brightkite and GeoLife tiers; filtering, compression, stay locations, clustering, outliers, simplification, and related operations. Each operation declares whether skmob, MovingPandas, or PTRAIL has a real analogue. JSON checkpoints and generated tables are under `benchmarks/preprocessing/results/`. |
| Individual and collective measures | [`benchmarks/measures/run_table_benchmarks.py`](benchmarks/measures/run_table_benchmarks.py) | Cross-library plus fastmob-only rows | Brightkite, normally `brightkite_sorted_4M.csv`. Individual measures include mobility, entropy, home/location, and jump-length measures; collective measures include visits, OD, and area/network summaries. Read `measures_notes.md` before interpreting skipped or non-comparable rows. |
| Motifs | [`benchmarks/motifs/run_table_benchmarks.py`](benchmarks/motifs/run_table_benchmarks.py) | fastmob-only | Daily motif creation, normally YJMob100K at `100k / 1M / 10M / 100M / full`, with pandas/polars and Memray or RSS measurements. There is no direct external-library analogue in this repo. The script currently needs fastmob's benchmark helper package to win import resolution; verify this before a long run. |
| Mobility laws | [`benchmarks/mobility_laws/run_table_benchmarks.py`](benchmarks/mobility_laws/run_table_benchmarks.py) | fastmob-only | YJMob100K; `daily_lognormal`, `truncated_powerlaw`, and `visitation_law`, with pandas/polars over the same size ladder as motifs. Preparation is excluded from timed fit calls. |
| Social analysis | [`benchmarks/social_recast/run_recast_benchmark.py`](benchmarks/social_recast/run_recast_benchmark.py) | fastmob-only | YJMob100K social recast/encounter analysis, pandas/polars, default `100k / 1M / 10M / 100M` rows. |
| Road benchmark | [`benchmarks/network/run_table_benchmarks.py`](benchmarks/network/run_table_benchmarks.py) | Cross-library | GeoLife Beijing points and cached road graphs: fastmob network build/snap/distance/route/OD-line operations versus TransBigData and stplanr/OSRM where the operation is genuinely comparable. `benchmarks/network/cache/` contains reusable graph inputs; this suite may use network or OSRM services during setup. |
| Model generation | [`benchmarks/generative_models/run_table_benchmarks.py`](benchmarks/generative_models/run_table_benchmarks.py) | Cross-library plus fastmob-only rows | Generative mobility models against scikit-mobility where an implementation exists, plus fastmob-only models. It also incorporates next-location results from [`benchmarks/next_location/`](benchmarks/next_location/), where fastmob is compared with HuMobi. Reference model inputs are in `generative_models/reference_data/`. |
| Privacy | [`benchmarks/privacy/run_table_benchmarks.py`](benchmarks/privacy/run_table_benchmarks.py) | Cross-library | Privacy attacks/metrics in fastmob versus scikit-mobility, on the privacy toy fixture repeated to a controlled dataset size. Both raw/indexed and sorted/presorted input orders are rendered. |

Related focused comparisons are [`benchmarks/jump_lengths/`](benchmarks/jump_lengths/)
(eight-library `jump_lengths` comparison, including trackintel) and the
existing aggregate/table work in [`benchmarks/skmob_comparison/`](benchmarks/skmob_comparison/).
The C++ MoveTK experiments in `benchmarks/outliers/`, `benchmarks/simplify/`,
and `benchmarks/jump_lengths/movetk_cpp/` are auxiliary or partial suites,
not a complete replacement for the Python table runners.

**These MoveTK suites are easy to leave out of a multi-CPU audit** because
they are not `run_table_benchmarks.py` invocations and have no
`--case-libraries movetk` option to grep for — they are built and run by
hand via each directory's own `build.sh`/`run_benchmarks.py`. As of
2026-08-30, `outliers/movetk_cpp` and `simplify/movetk_cpp` are complete
and properly per-CPU-labeled (`results/intel_xeon_silver_4316_40c/`) on
Xeon only; Ryzen and Core i7 have never run either one. `jump_lengths/
movetk_cpp` was not part of that pass and should be checked independently.
When auditing or extending CPU coverage, check all three `movetk_cpp/`
directories explicitly, every time — do not infer their status from the
Python suites' coverage. See `CLAUDE.md` and each directory's own
`results_notes.md` for per-suite specifics (excluded `smart_greedy`, the
now-closed `chan_chin`/`imai_iri` gap, and the GNU-time-vs-hyperfine
methodology change).

## Three-day campaign on each CPU

The intended meaning of a “3-day benchmark” is a reproducible campaign that
is allowed to run for three days on **one CPU host**. Repeat the same campaign
on every target CPU; do not use one host's results to fill another host's
column. Use a separate output directory or a fresh machine-specific result
slug for every campaign.

### Before day 1: setup and validation

- Install the environments described in each library's README and ensure the
  sibling `../fastmob/.venv` points at the fastmob revision being tested.
- Make sure the required local data exists: Brightkite for preprocessing and
  measures, GeoLife for hierarchy and road work, and YJMob100K for motifs,
  mobility laws, social analysis, and some models. Large data is normally
  gitignored; use the repository's preparation scripts or the documented
  `FASTMOB_YJMOB_DATA_PATH` override.
- Run each suite's smoke test where one exists, and invoke `--help` for the
  table runner before starting it.
- Record `git rev-parse HEAD`, fastmob's working-tree state, Python versions,
  CPU model and core count, OS, backend, dataset checksums, and environment
  lock/requirements files in the run log.

### Day 1: data models, preprocessing, measures

Start with the trackintel hierarchy comparison, then preprocessing and
measures. These are the broadest and most likely to expose data-shape or
dependency problems:

```bash
cd benchmarks/trajectory_hierarchy
./smoke_test.sh
./run_suite.sh > run_suite.log 2>&1
python3 analyze_results.py

cd ../..
python3 benchmarks/preprocessing/run_table_benchmarks.py --order both --rerun
python3 benchmarks/measures/run_table_benchmarks.py --rerun
```

Adjust `--data-path`, `--sizes`, `--operations`, `--names`, `--output-dir`,
and `--case-timeout-seconds` for the machine and the planned coverage. Use
`--tables-from` after a run to regenerate tables without re-running cases.

### Day 2: motifs, laws, social analysis, models

Run fastmob-only suites and the model-generation comparison after day 1's
fastmob work is complete:

```bash
export FASTMOB_YJMOB_DATA_PATH=/path/to/yjmob_wgs84_simple.parquet
python3 benchmarks/motifs/run_table_benchmarks.py --rerun
python3 benchmarks/mobility_laws/run_table_benchmarks.py --rerun
python3 benchmarks/social_recast/run_recast_benchmark.py
python3 benchmarks/generative_models/run_table_benchmarks.py --rerun
```

For a partial or exploratory run, pass explicit sizes/backends rather than
silently changing the default ladder. Next-location has its own preparation
and suite runner; run `benchmarks/next_location/smoke_test.sh` first and then
`run_suite.sh` if its HuMobi comparison is in scope.

### Day 3: roads, privacy, aggregation, audit

```bash
python3 benchmarks/network/run_table_benchmarks.py --rerun
python3 benchmarks/privacy/run_table_benchmarks.py
```

Then inspect all partial/final JSON files, rerun only `timeout`, `error`, or
`skipped` checkpoints, regenerate tables, and compare the final CSV/Markdown/
TeX output with the previous CPU campaign. Preserve logs and raw checkpoints;
they are the evidence for explaining an unavailable library, timeout, memory
limit, or non-comparable operation.

## Rules for fair multi-CPU results

- **Serialize all fastmob processes globally.** A “sequential” suite is not
  safe if several suite runners are backgrounded together: polars can use many
  cores inside one process. Complete the fastmob pass for one suite before
  starting fastmob in the next suite. After all fastmob work is finished,
  independent scikit-mobility cases may run concurrently if the host has
  capacity.
- **Keep input order real.** `raw`/Indexed means a genuinely shuffled file and
  no presorted hint. `sorted`/Presorted means a genuinely `(user, time)`-
  sorted file and the fastmob presorted hint where supported. Never toggle a
  flag while benchmarking the same sorted file; see `CLAUDE.md`.
- **Do not mix measurement semantics.** Tables report average operation time,
  not minimum time. Loading, H3 conversion, geometry construction, and other
  preparation are included or excluded according to each suite's documented
  method; preserve that convention when adding a new CPU result.
- **Treat errors as results.** A timeout, missing analogue, dependency issue,
  or intentionally reused legacy number must remain labeled in the raw result
  and notes. Do not replace it with a guessed value or silently copy a number
  from another machine.
- **Check resource isolation.** Avoid CPU frequency changes, unrelated heavy
  jobs, thermal throttling, and memory pressure. Capture peak RSS and monitor
  disk space because full GeoLife/YJMob runs and Memray traces are large.
- **Don't forget the non-Python suites.** MoveTK (`*/movetk_cpp/`) and any
  suite still writing to an unlabeled flat `results/raw/` (see the note
  above and `CLAUDE.md`) need the same per-host campaign pass and directory
  labeling as the Python table runners — they just won't show up if you
  only check `run_table_benchmarks.py` result directories.

For detailed per-suite methodology, use the suite README or module docstring
as the authoritative source; this file is the navigation and campaign plan.

## CPU/library plots

After benchmark results have been collected, generate the cross-CPU plots with
the shared plotting entry point:

```bash
python3 benchmarks/plot_benchmarks.py --suite all --metric both
```

Each suite discovers its machine-specific result directories and writes
`<suite>_runtime_comparison.pdf` and, where measured memory data exists,
`<suite>_memory_comparison.pdf` under that suite's `results/` directory. Bars
are grouped by the CPU model/architecture recorded in the result metadata and
by library/backend (for example, fastmob-pandas and fastmob-polars). Runtime
uses the recorded average seconds; memory uses the suite's existing peak or
operation-memory metric. Both y-axes are logarithmic.

Plots can be regenerated for selected CPUs without rerunning benchmarks:

```bash
python3 benchmarks/plot_benchmarks.py --suite privacy \
  --results-root benchmarks/privacy/results/py313_intel_xeon_silver_4316_40c_repeat30 \
  --results-root benchmarks/privacy/results/py312_amd_ryzen_9_9950x3d_32c \
  --metric both
```

For a compact preprocessing figure containing every metric at the largest
available case, use the special flag below. It writes new files and leaves the
standard multi-scale figure unchanged:

```bash
python3 benchmarks/plot_benchmarks.py --suite preprocessing \
  --preprocessing-largest-case --metric both
```

Unavailable, failed, timed-out, and non-positive measurements are left out of
log-scale bars. Suites whose legacy result files contain no memory measurement
receive a runtime plot but no fabricated memory values.
