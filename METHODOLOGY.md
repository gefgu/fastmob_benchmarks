# Benchmark methodology

The single protocol every Fastmob benchmark in this repository follows. If a harness deviates, the deviation is
listed in [Implementation status](#implementation-status) rather than left implicit. Shared code lives in
`benchmarks/_common/` (stdlib-only, so it imports inside every library's own virtual environment).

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
3. `time.perf_counter` around the call, `gc.collect()` before each timed call.

Reported figure: the **mean** (`average_seconds`). Also stored: `stdev_seconds`, `minimum_seconds`,
`times_seconds` (every sample). Tables and plots use the mean and all samples; never the minimum.
The timed state is **warm, steady-state**: caches of the library itself are warm, the page cache holds the data
file (loading happens before the first timed call).

## 4. Peak memory

Measured in a **separate child pass** (so sampling cannot perturb timing), single call:

1. load input, run one untracked warm-up on a fresh copy, make a second fresh copy, `gc.collect()`;
2. read `VmRSS`, reset the kernel's peak-RSS counter (`echo 5 > /proc/self/clear_refs`), run the call once, read `VmHWM`.

Reported: `operation_memory_mb` = peak − pre-call RSS (the memory the operation itself added), plus
`gross_max_rss_mb` (peak, includes the loaded input) and `load_baseline_rss_mb` (pre-call RSS). There is **no
baseline subtraction across processes and no clamping**: a value of ~0 means the call allocated nothing resident.
If the kernel cannot reset the counter, every value is `null` and `memory_method` says `unavailable`; the harness
never silently falls back to another method.

Plots draw measured values below 0.1 MB at 0.1 MB (log axes cannot show 0); they never drop them.
`process_max_rss_mb` (`/usr/bin/time -v` on the timing pass) is kept as an informational whole-process figure.
Python-heap tools (memray, tracemalloc) are diagnostics only and are not used in cross-library tables: they do not
see native allocators uniformly (polars, C++, Spark).

Non-Python subjects: Spark uses `psutil` process-tree polling (`benchmarks/sparkmobility/`); MoveTK C++ drivers use
GNU `time -v` and are compared **end to end against end to end** (see section 9).

## 5. Parallelism

Every case runs in two configurations, written to separate result directories:

- **default** — each library's own parallelism (polars/rayon use all cores; skmob is single-threaded);
- **`--threads 1`** — `POLARS_MAX_THREADS`, `RAYON_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS` and
  `OPENBLAS_NUM_THREADS` set to 1 for the child (directory suffix `_threads1`), isolating algorithmic gains from
  parallelism.

The effective thread environment is recorded in every payload. Core counts are recorded as both logical and
physical (`host.logical_cores`, `host.physical_cores`); the `NNc` in a directory name is the logical count.

## 6. Scheduling

- fastmob work across **every** suite is one global sequential queue (CLAUDE.md), because polars is multi-threaded.
- **Final paper runs** execute **one case at a time for all libraries**, with the `performance` CPU governor
  (`host.cpu_governor` is recorded; `schedutil` is a red flag), nothing else running.
- Running skmob cases concurrently (CLAUDE.md's skmob phase) is allowed for exploratory sweeps only. Results from
  contended runs are not used in paper tables.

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
sha256, order, threads, iterations, timing and memory method names. Library environments are frozen in
`benchmarks/environments/locks/<library>.txt`.

A checkpoint is **reused only if it was produced by this protocol** (`data_order`, `memory_method`, `threads`,
`fresh_input_per_call` match); anything older is re-measured and announced as `stale checkpoint`.
`measures/fill_tables.py` refuses stale checkpoints unless `--allow-legacy`.

## 9. Non-Python and pipeline comparisons

- MoveTK drivers time the whole process (including C++ CSV parsing) with GNU `time -v`, average of 3. Compare them only
  against Python rows measured end to end (read + operation), not against operation-only rows. Adding
  `std::chrono` timers around the algorithm inside the drivers is required before any operation-only claim.
- Staged pipelines (`trajectory_hierarchy`, `next_location`) are end-to-end workflows and are reported per stage with
  their own tier definitions; they are not mixed into operation-level tables.
- Criterion benches in `rust/` are fastmob-internal micro-benchmarks and never appear in cross-library tables.

## 10. Reporting

- Tables: mean seconds / MB, `n/a` (no analogue or environment), `>timeout` (exceeded the case limit; the limit is
  stated in the note), `*` (output disagrees). Table notes stay 1–3 lines (CLAUDE.md); methodology detail lives here
  and in each suite's `*_notes.md`.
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

## Implementation status

| Harness | Protocol status |
|---|---|
| `benchmarks/preprocessing/run_table_benchmarks.py` | **Implemented**: sections 1–8, 10 (both orders for all libraries, tables per order) |
| `benchmarks/measures/run_table_benchmarks.py` | **Implemented**: sections 1–8 |
| `benchmarks/plot_benchmarks.py` | Section 10 implemented (all samples, per-CPU series, no unknown host, memory floor) |
| `mobility_laws`, `generative_models`, `network`, `motifs`, `privacy`, `social_recast`, `sparkmobility` | **Pending port**: still use their own timing/memory (memray or two-process RSS), 3 iterations, no digests. Env resolution already unified through `_common.env` |
| `outliers`, `simplify`, `jump_lengths`, `preprocessing` `movetk_cpp/` | GNU `time -v` end to end (section 9); in-driver timers pending |
| `trajectory_hierarchy`, `next_location`, `jump_lengths` (Python parts) | Stage-timed / hyperfine pipelines; hyperfine → GNU time pending |

Results produced before this protocol (no `data_order` field) were measured on the sorted file for every library and
with the two-process RSS subtraction; they are retained as history and must be re-run before use in a paper.

## Adding a benchmark

1. Put it under `benchmarks/<suite>/` with a `run_table_benchmarks.py` that imports `benchmarks._common`.
2. Child process per case; time with `common_measure.time_calls`; memory with `common_measure.measure_peak_rss`;
   digest with `common_measure.output_digest`; provenance with `common_metadata.child_provenance`.
3. Resolve interpreters with `common_env.resolve_python`, datasets with `common_datasets`.
4. Write results to `benchmarks/<suite>/results/<pyXYZ>_<cpu>_<N>c[_<variant>]/checkpoints/` and short paper-ready
   tables plus a `*_notes.md` next to them (CLAUDE.md).
5. Add the suite to `docs/coverage_matrix.md`.
