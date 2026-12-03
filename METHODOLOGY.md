# Benchmark methodology

The single protocol every fastmob benchmark in this repository follows. If a harness deviates, the deviation is
listed in [Implementation status](#implementation-status) rather than left implicit. Shared code lives in
`benchmarks/_common/` (stdlib-only, so it imports inside every library's own virtual environment). Pre-protocol
results are not part of the repository; they exist only at the git tag `pre-protocol-archive`.

## 1. Unit of measurement

One **fresh child process per case**, where a case is *(suite, operation, library, backend, input order, scale, host,
thread configuration)*. The child loads its input, runs the operation, prints one JSON result line, and exits.
Nothing is shared between cases, so allocator state, import cost and cached objects cannot leak across them.
The parent enforces a per-case timeout, writes one checkpoint JSON per case, and resumes from checkpoints.

Input loading and library imports are never inside a timer.

## 2. Data and input order

- `--data-path` names the **sorted** file of a `*_sorted_*` / `*_unsorted_*` pair (same rows, different order).
  `benchmarks/_common/datasets.py` is the only place that resolves these paths; override the data directory with
  `FASTMOB_BENCH_DATA`. `data/raw/` holds untouched downloads, `data/` the derived inputs.
- **Presorted** = the sorted file, plus the `presorted` / `is_sorted` kwarg for the fastmob operations whose
  signature accepts it. Comparison libraries read the same sorted file (they have no such kwarg).
- **Indexed** = a genuinely unsorted file, **no** presorted kwarg, **for every library**. When the requested size
  covers the whole file the on-disk unsorted file is read. For a smaller size the same first *N* rows of the sorted
  file are read and shuffled with a fixed seed (42), so both orders always process identical logical data (the head
  of a shuffled file would be a different sample of users). The checkpoint records which case applied
  (`data_order`: `sorted_file`, `unsorted_file` or `shuffled_head`).
- Each checkpoint stores the data file name and its sha256.

## 3. Timing

Inside the child, for the operation call only:

1. one **untimed warm-up** call; its duration is stored as `warmup_seconds` (cold-start cost is reported, never mixed
   into the mean);
2. **N timed iterations** (default **5**), each on its **own fresh copy of the input** built before the timer starts,
   so a library that mutates or caches state on its input cannot speed up later iterations;
3. `time.perf_counter_ns` (integer nanoseconds, converted to seconds only for storage) around the call, `gc.collect()` before each timed call.

Reported figure: the **mean** (`average_seconds`). Also stored: `stdev_seconds`, `minimum_seconds`,
`times_seconds` (every sample). Tables and plots use the mean and all samples; never the minimum.
The timed state is **warm, steady-state**: caches of the library itself are warm, the page cache holds the data
file (loading happens before the first timed call).

**Input reuse.** The comparison harnesses (`preprocessing`, `measures`) and the engine suites copy the input per call.
Harnesses whose input is captured in a closure or is a previous stage's output (`mobility_laws`, `motifs` above 10M rows,
`social_recast`, `stvd_emd`, `trajectory_hierarchy`, `next_location`, and `evaluation`'s fastmob CPC cases, whose table
wrappers do not survive `copy.deepcopy`) reuse it because the operations are pure functions
of it (and a copy would not fit in RAM at 100M rows); the result records `fresh_input_per_call: false`.
**Cold single-call cases** (`network`: Overture fetch, graph build, one-shot queries) have no warm-up: the first call is
both the first timed sample and the memory-measured call (`cold_single_call: true`).

## 4. Peak memory

Measured in a **separate child pass** (so sampling cannot perturb timing), single call:

1. load input, run one untracked warm-up on a fresh copy, make a second fresh copy, `gc.collect()`, then
   `malloc_trim(0)` so glibc returns the warm-up's freed heap and cannot pre-pay the measured call's allocations
   (allocators that retain memory themselves, such as jemalloc, can still understate it; see section 11);
2. read `VmRSS`, reset the kernel's peak-RSS counter (`echo 5 > /proc/self/clear_refs`), run the call once, read `VmHWM`.

Reported: `operation_memory_mb` = peak − pre-call RSS (the memory the operation itself added), plus
`gross_max_rss_mb` (peak, includes the loaded input) and `load_baseline_rss_mb` (pre-call RSS). There is **no
baseline subtraction across processes and no clamping**: a value of ~0 means the call allocated nothing resident.
If the kernel cannot reset the counter, every value is `null` and `memory_method` says `unavailable`; the harness
never silently falls back to another method.

Plots draw measured values below 0.1 MB at 0.1 MB (log axes cannot show 0); they never drop them.
`process_max_rss_mb` (`/usr/bin/time -v` on the timing pass) is kept as an informational whole-process figure.
Python-heap tools (tracemalloc and similar) are not used: they do not see native allocators uniformly (polars, C++,
Spark).

Non-Python subjects: Spark's memory lives in a JVM grandchild process, so `sparkmobility` uses
`common_measure.measure_tree_peak_rss` (summed RSS over the process tree, 20 ms psutil sampling, increase over the
pre-call sum; `memory_method: psutil_tree_peak_over_pre_call`). MoveTK C++ drivers reset and read the same kernel
counter inside the driver (section 9).

## 5. Parallelism

Every case runs in two configurations, written to separate result directories:

- **default** — each library's own parallelism (polars/rayon use all cores; skmob is single-threaded);
- **`--threads 1`** — `POLARS_MAX_THREADS`, `RAYON_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS` and
  `OPENBLAS_NUM_THREADS` set to 1 for the child (directory suffix `_threads1`), isolating algorithmic gains from
  parallelism.

The effective thread environment is recorded in every payload. Core counts are recorded as both logical and
physical (`host.logical_cores`, `host.physical_cores`); the `NNc` in a directory name is the logical count.

## 6. Scheduling

- fastmob work across **every** suite is one global sequential queue, because polars is multi-threaded and two
  concurrent fastmob processes contend for the same cores and skew both timings. Per-suite "sequential" background jobs
  launched together violate this rule. `scripts/run_campaign.sh` runs one runner at a time.
- **Final paper runs** execute **one case at a time for all libraries**, with the `performance` CPU governor
  (`host.cpu_governor` is recorded; `schedutil` is a red flag), nothing else running.
- Running single-threaded comparison-library cases concurrently (after the fastmob queue has drained) is allowed for
  exploratory sweeps only. Results from contended runs are not used in paper tables.

## 7. Correctness

Each timing child stores `output_digest` of the warm-up output: kind, row count, column count and a numeric checksum
rounded to 6 significant digits (`benchmarks/_common/measure.py::output_digest`). Table generators compare fastmob's
digest with each comparison library's and mark a cell with `*` when comparable tables disagree on row count.
A speedup against an output that disagrees is not a valid speedup; investigate before reporting it.

## 8. Provenance (every payload and checkpoint)

CPU model, logical/physical cores, governor, platform, harness git commit (`+dirty` if the tree is dirty), thread
environment; per result: the **interpreter actually used** (path and version — the `pyXYZ` in a directory name is
fastmob's interpreter, and comparison libraries' own Python is in each result's `provenance.python_version`),
versions of the library and its key dependencies, the git commit of any editable source install, data file and
sha256, order, threads, iterations, timing and memory method names. fastmob and the root environment are pinned by
`uv.lock`; comparison-library environments by `benchmarks/environments/<library>.txt` (exact `==` pins, first line
`# python X.Y`).

A checkpoint is **reused only if it was produced by this protocol** (`data_order`, `memory_method`, `threads`,
`fresh_input_per_call` match); anything older is re-measured and announced as `stale checkpoint`. Table regeneration (`--tables-from`) only reads
result JSON and never runs a case.

## 9. Non-Python and pipeline comparisons

- MoveTK drivers include `_common/cpp/bench_protocol.hpp`: `bench::begin()` after the input is loaded (returns freed
  heap, reads `VmRSS`, resets the kernel peak counter) and `bench::end()` right after the operation (reads `VmHWM`,
  prints `__FASTMOB_CPP_BENCH__=` on stderr). `_common/process_bench.py` runs one warm-up process plus N measured
  processes (default 5) under `time -v` and records **both** views: whole-process `average_seconds` /
  `average_max_rss_kb` (compare with end-to-end rows) and `operation_average_seconds` / `operation_memory_mb` (compare
  with the Python rows). No baseline subtraction. `measurement_scope` says which views a result has; the `*_baseline`
  drivers and the fastmob read baselines are end-to-end only.
- `jump_lengths`: whole-process timing with baseline subtraction is not used. Python libraries are measured by
  `benchmarks/measures/run_table_benchmarks.py --names jump_lengths`; MoveTK by
  `benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py`.
- stplanr/OSRM (`network`): the R client's whole-process RSS (`memory_method: gnu_time_max_rss_whole_process`) is not an
  operation delta and must not be tabulated against fastmob's.
- Staged pipelines (`trajectory_hierarchy`, `next_location`) are timed per stage with the protocol's warm-up and mean
  but record **no memory**: stages run in one process, where the allocator would carry earlier stages' memory into later
  ones. They are reported per stage with their own tier definitions and not mixed into operation-level tables.
- `stvd_emd` is a two-build regression tool (before/after median report): timing only, no memory.

## 10. Reporting

- **Published form.** `scripts/export_results.py` (`reproduce.sh export`) flattens the checkpoints into
  `published/<host>/<suite>.csv` (one row per case) and `<suite>_samples.csv` (one row per timed iteration), plus
  `published/RESULTS.md` and SVG bars. The page states the headline the way a reader needs it: the number of cases in
  which fastmob (its faster backend) is the fastest library, and the **geometric mean** speedup and memory ratio against
  each comparison library, with the host, library versions and harness commit. Comparisons whose outputs disagree on row
  count are excluded from the headline and listed. The export reads result JSON only; it never runs a case.

- Tables: mean seconds / MB, `n/a` (no analogue or environment), `>timeout` (exceeded the case limit; the limit is
  stated in the note), `*` (output disagrees). Table notes stay 1–3 lines (see CONTRIBUTING.md); methodology detail lives here.
- Speedup = comparison mean ÷ fastmob mean; the comparison is the **fastest completed** library, not the first listed.
- Plots show every iteration's spread as error bars, one host per series, one scale per comparison, no
  unknown-host rows (`--include-unknown-host` exists for exploration only).
- Cross-host claims are made only between hosts measured with the same fastmob interpreter minor version.

## 11. Known limitations

- Measures whose input kind is `visits`/`collective`/`od` are built by a harness step that sorts by (user, time);
  Indexed vs Presorted differ only in the raw frame feeding that step, so order effects are muted for them.
- Memory deltas are resident-set increments: allocator reuse can hide allocations, and shared libraries count once.
- The timed state is warm; cold single-shot cost is `warmup_seconds` only.
- Sub-full sizes use a seeded shuffle of the sorted head for Indexed (identical data, synthetic disorder) rather than
  an on-disk file.

## 12. Data

Every dataset is downloaded or derived locally; nothing derived is committed. `scripts/data_manifest.json` is the single
source of truth: per source the URL, file name, sha256 (verified by `scripts/fetch_data.sh`), tier (`quick` or `full`),
licence note and retrieval date, and per derived file its tier and builder script. Manual sources (YJMob100K, OSM
extracts, Overture Maps) are listed with instructions and carry no checksum. Derived inputs are built by
`scripts/build_derived_data.py` and the per-suite `prepare_data.py` scripts. Synthetic inputs (`generative_models`,
`evaluation`, the `privacy` toy data, and the test fixtures in `tests/synthetic.py`) are generated deterministically.

## 13. Reproducibility checklist

A result file is reproducible when its checkpoint records:

- host: CPU model, logical and physical cores, CPU governor, platform;
- harness git commit (`+dirty` if modified) and the fastmob version;
- per library: interpreter path and Python version, library and key dependency versions;
- data file name and sha256, `data_order`, size, backend, thread configuration;
- iterations, timing method, memory method, `fresh_input_per_call`, `warmup_seconds`, every timing sample;
- `output_digest` of the operation's result.

To reproduce a figure on another host, install the pinned environments, rebuild the data and compare only against
results measured on that same host with the same fastmob interpreter minor version (section 10).

## Implementation status

All runners use `benchmarks/_common` (timing, memory, provenance, interpreter resolution, `--threads`, stale-checkpoint
detection). How each one drives the measurement:

| Harness | Mechanism |
|---|---|
| `preprocessing`, `measures` | Own child per case: `common_measure.time_calls` (timing pass, fresh input copy per call) then `measure_peak_rss` (memory pass); both orders for every library; tables per order |
| `mobility_laws`, `motifs`, `social_recast`, `evaluation` | `common_runner.two_pass`; input reused where noted in section 3 (`motifs` copies up to 10M rows; `evaluation` copies per call except fastmob's three CPC cases) |
| `sparkmobility` | Own child modes (`run`, `memory`, `stage`); fastmob side `measure_peak_rss`, Spark side `measure_tree_peak_rss`; state reset between iterations |
| `network` | Cold single call per case, time and peak RSS from the same call (`measure_peak_rss`); stplanr/OSRM rows whole-process |
| `generative_models`, `privacy` | Engines call `common_measure.timed_rounds` / `memory_rounds` (copy per call, one warm-up, one measured memory call); `generative_models` also uses `measure_peak_rss` for next-location |
| `outliers`, `simplify`, `preprocessing`, `jump_lengths` `movetk_cpp/` | In-driver probes (`bench_protocol.hpp`) driven by `_common/process_bench.py` (section 9) |
| `trajectory_hierarchy`, `next_location` | Per-stage `time_calls` timing only (warm-up, mean); no memory |
| `stvd_emd` | `time_calls` timing only |
| `plot_benchmarks.py` | Section 10 and `docs/plots.md` |

**Not validated:** these runners were smoke-tested on small cases and by the unit tests. No full-scale campaign has been
run with the current code on any host, and the Spark, MoveTK, network (Docker/R) and YJMob-based paths are optional
extras that CI does not exercise. The suite-by-suite view is in [docs/coverage_matrix.md](docs/coverage_matrix.md).

## Adding a benchmark

1. Put it under `benchmarks/<suite>/` with a `run_table_benchmarks.py` that imports `benchmarks._common`.
2. Child process per case; time with `common_measure.time_calls`; memory with `common_measure.measure_peak_rss`;
   digest with `common_measure.output_digest`; provenance with `common_metadata.child_provenance`.
3. Resolve interpreters with `common_env.resolve_python`, datasets with `common_datasets`.
4. Write results to `benchmarks/<suite>/results/<pyXYZ>_<cpu>_<N>c[_<variant>]/checkpoints/` (git-ignored) and short
   paper-ready tables next to them (note convention in CONTRIBUTING.md).
5. Add the suite to `docs/coverage_matrix.md`, its data to `scripts/data_manifest.json`, and a smoke test on synthetic
   data under `benchmarks/tests/`.
