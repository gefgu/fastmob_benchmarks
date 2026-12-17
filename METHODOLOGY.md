# Benchmark methodology

The protocol for the definitive Wave 1 campaign is specified in the [final run plan](docs/run_plan.md). Shared
Python code lives in `benchmarks/_common/` and uses the standard library at import time. The
[coverage matrix](docs/coverage_matrix.md) lists the suites and the scope of their standalone runners.

## 1. Unit of measurement

A case identifies the suite, operation, subject library and backend, subject environment, input rung and order,
host, thread configuration, and measurement-code hash. The speed pass and each memory mode use a fresh child
process. Each child loads and prepares its input before measurement. The parent enforces the per-child timeout
and saves atomic JSON checkpoints after each pass. A host-wide file lock coordinates the campaign, standalone
runner entry points, and their descendants.

## 2. Data and input order

Wave 1 uses materialized user ladders for GeoLife and Brightkite. The frozen plan supplies the seed and user
counts. Each measured rung takes a prefix of one seeded user permutation and includes all observations for
those users. The manifest records user counts, row counts, user-set and permutation hashes, and each input
file's SHA-256.

- **Presorted** reads the rung's sorted file. For fastmob 0.3.4 the relevant preprocessing functions accept
  `is_sorted` on `filter`, `segment`, and `simplify`, and `presorted` on `trajectory_to_od` and
  `trajectory_to_trips`. The runner inspects the callable signature and records the flag it uses. The
  measures callables have neither flag.
- **Indexed** reads the rung's materialized unsorted file with the same logical rows. It supplies no sorted
  flag. The full GeoLife rung uses the existing pair. The full Brightkite Indexed file is generated in the
  campaign ladder from `brightkite_users_full.csv`.
- The four preprocessing distance operations run once per backend on a fixed pair. The runner chooses the
  two most active users in the first million rows of the sorted GeoLife file and uses at most 3,000 points per
  user. These cases record `order = none` and `size = fixed_pair`.
- Standalone row-count options keep their legacy seeded-head fallback. Such runs record the file actually
  read and use `data_order = shuffled_head` when applicable.

The campaign locks the exact set of files listed in the ladder manifest, including the smoke, probe and
correctness rungs. It checks file hashes when establishing the lock and at wave entry. It checks file size,
inode and nanosecond modification time at unit entry.

## 3. Timing

The campaign uses one untimed warm-up and five timed calls. The runner prepares a fresh input before the warm-up
and each timed call, and calls `gc.collect()` before each timed sample. It uses `time.perf_counter_ns` around the
operation call and stores each sample in seconds, the mean, standard deviation, minimum, maximum and the warm-up
duration. Reports use the mean. A fixed-seed bootstrap with 10,000 resamples gives a 95% interval for the mean
within that process. The interval is descriptive.

Indexed and Presorted run adjacently for the same operation, library, backend, rung, threads and phase. The
frozen seed and case identity determine the first member. The checkpoint records both pair positions,
including the order used for each memory mode.

A child has 1,800 seconds for load, warm-up and calls. Timing heartbeats record completed load, warm-up and
iteration durations. If a child times out, completed heartbeats remain available for diagnosis. A timeout
censors larger measured rungs with the same case identity and phase or memory mode. Other failures, including
OOM, leave larger rungs eligible to run.

Legacy engine or staged suites may reuse prepared values where copies are unsupported or too expensive.
They record `fresh_input_per_call: false`. The network cold single-call path measures its first operation
call and records `cold_single_call: true`.

## 4. Peak memory

The campaign uses two separate memory children.

- **Cold** loads the input, collects garbage, trims the freed glibc heap, resets the peak resident-set
  counter and calls the operation once.
- **Steady** adds an untimed warm-up on a fresh copy, creates a second copy, then follows the cold sequence.
  It sets `_RJEM_MALLOC_CONF=dirty_decay_ms:0,muzzy_decay_ms:0` for the child. The setting affects the
  Polars runtime in the pinned fastmob environment. Speed and cold memory children use the shipped allocator settings.

The Linux counter reads pre-call `VmRSS`, writes `5` to `/proc/self/clear_refs`, and reads `VmHWM` after the
operation. A checkpoint records the signed RSS increase, the total peak, and the pre-call baseline. If the
counter is unavailable the memory result records that status and null values. Each unavailable or errored
memory mode gets one retry. SparkMobility uses summed process-tree RSS because the JVM is a descendant.
The successful kernel and process-tree methods are both accepted for checkpoint reuse.

Memory ratios use positive deltas. Plots that use a logarithmic scale place values below 0.1 MB at the
visible floor. The GNU `time -v` whole-process RSS from the timing pass is informational.

## 5. Parallelism

`--threads 1` sets `POLARS_MAX_THREADS`, `RAYON_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS`,
`OPENBLAS_NUM_THREADS`, `NUMEXPR_NUM_THREADS`, and `NUMBA_NUM_THREADS` to 1. It also sets Spark's local
core count to 1. The default pass uses the subject's normal parallelism.

GNU `time -v` provides CPU utilization as (user seconds + system seconds) divided by elapsed seconds. The
threads=1 pass includes both fastmob backends and comparison libraries that reach 1.5 on any completed
default rung. Other comparison rows are reused with `threads1_reused`. A threads=1 result whose own ratio
exceeds 1.2 carries `not_single_threaded`. Libraries that launch their own worker processes, such as PTRAIL
at large inputs, may exceed the thread-environment limits.

## 6. Scheduling

`scripts/campaign.py` enforces the definitive run. Preflight records the CPU governor of every CPU without
requiring a particular one (it warns when any is not `performance`, or when they change between units), and
records the shipped turbo and SMT settings. It verifies environment pins and the memory counter. It requires
available RAM of 20 times the largest campaign input and free disk of 10 times the inputs' total size, and records
both the required and the available bytes. The RAM factor is twice the largest peak RSS to input size ratio in the
published Wave 1 export; the disk factor is a margin. It also refuses foreign processes averaging over 5% CPU during a 60-second sample. It rechecks host, environment IDs,
and locked input metadata before each unit.

G0 uses a separate `results_smoke/` root and includes the roughly 50k and 1M row rungs, both thread settings and
memory modes, and a kill-and-resume check. The owner accepts the estimate before V0. The definitive unit
order is default speed, default memory, threads=1 speed, then threads=1 memory. Each phase visits A1, A2,
B1, and B2 in that order. G1 reviews the first A1 speed export. G2 probes stability after A2 default speed.
Both repeat before final publication. The ledger records gate decisions and derives completion from checkpoints.

`scripts/run_campaign.sh` remains a sequential standalone wrapper for exploratory suites. It and the definitive
driver use the same lock path. The default is `${XDG_RUNTIME_DIR:-/tmp}/fastmob_bench.lock` and the override is
`FASTMOB_BENCH_LOCK`.

## 7. Correctness

V0 runs each tier-1 pairing outside the measurement timer in the subject's own environment on the
correctness rung. It compares both fastmob backends, both input orders, and comparison-library values. The
[parameter and tolerance table](docs/run_plan.md#8-correctness-v0-w9) specifies exact IDs and counts,
distance and entropy tolerances, and the time and spatial bounds for matching events. Unit conversions and
output normalization happen outside the timer. A comparison that returns a genuinely different computation
retains its wiring and is labelled `not equivalent`. Failed comparisons and non-equivalent pairs remain
visible in details. Only passing equivalence verdicts are eligible for exact ratios.

The speed child also records an output digest. Reviews inspect row-count disagreements on comparable tables
and check that any material disagreement is explained before publication.

## 8. Provenance

Each Wave 1 checkpoint records subject `env_id`, measurement-code hash, input file and SHA-256, rung, order,
thread configuration, requested iterations, timeout and the fresh-input policy. `env_id` combines the subject
distribution name and version with a hash of the interpreter version and its installed package inventory.
The comparison library's environment stays independent of fastmob's environment. The ledger records the
frozen plan SHA, the data lock SHA, the measured host, interpreter inventories and gate decisions.

Versioned checkpoints live at
`<root>/runs/<host>/<default|threads1>/<suite>/checkpoints/<library>[-<backend>]/<env_id>/<case>.json`.
A checkpoint is current when its measured code, file hash, iteration count, threads, order, fresh-input policy,
timeout and applicable memory method match. The runner moves stale checkpoints into `superseded/`. A speed error
gets one retry. Memory uses an existing successful speed checkpoint and updates only memory fields.

## 9. Non-Python and pipeline comparisons

MoveTK drivers use the in-process probes in `_common/cpp/bench_protocol.hpp`. The parent also stores
whole-process GNU `time -v` results for end-to-end comparisons. A baseline that only reads input and a
stplanr or OSRM result with whole-process RSS are end-to-end measurements.

The existing `trajectory_hierarchy` and `next_location` runners report per-stage times with measurements in
one process. They omit memory. The separate-child staged protocol is deferred to Wave 2. `stvd_emd` remains
a timing-only two-build regression tool. Spark's staged files live under its selected run root and are
keyed by the source input's checksum.

## 10. Reporting

`scripts/reproduce.sh export` reads checkpoint and verdict JSONs and writes host-keyed CSVs, iteration samples,
comparison details, SVG charts and `published/RESULTS.md`. It excludes G0 and superseded artifacts.

The report separates fastmob backends, environments, comparison modes, input orders, thread configurations
and hosts. Each exact summary uses the largest rung per operation where both subjects completed and V0 passed.
It reports wins, the geometric mean and range of the comparison mean divided by the fastmob mean. Cold and
steady memory ratios have separate summaries. Observed timeouts and monotone skips appear with a rung and
status. They carry no numerical speedup bound and do not enter geometric means.

Tables use `n/a` for an unavailable result, `>timeout` for an exceeded limit, and `*` for a digest
disagreement in standalone tables. Plots use the recorded timing spread. Absolute timings are host-specific.

## 11. Known limitations

- Preparation for measures using `visits`, `collective` or `od` sorts by user and time, which can mute
  the order effect of the input file.
- User histories vary in length. Equal user fractions do not guarantee equal row fractions across datasets.
- Monotone skips are an execution rule for nested rungs. They provide no timing observation at the skipped rung.
- Resident-set deltas can understate allocation when an allocator reuses mapped pages. Process-tree sampling
  can miss a peak between samples.
- The within-process confidence interval describes repeat calls in one process. The independent G2 probes
  assess fresh-process variation for the pinned cases.

## 12. Data

`scripts/data_manifest.json` records downloadable sources, their SHA-256 values, derived file descriptions and
licence notes. `scripts/fetch_data.sh` and the derived-data scripts prepare the source inputs. The campaign
validates the full manifest and writes its own ladder under the campaign root. Manual and live datasets are
used by optional suites. Tests use synthetic fixtures and stubs for timers, memory probes and measured children.

## 13. Reproducibility checklist

- Record the frozen plan SHA, data-lock SHA, code hash, host, governor, turbo and SMT settings.
- Record each subject's environment ID, executable, Python and package versions.
- Record the file hash, rung, order, backend, threads, timeout, flags and iteration count.
- Preserve every timed sample, the warm-up duration, the within-process interval, the memory readings, digest and correctness verdict.
- Preserve the ledger, G0 estimate, G1 reviews, G2 probes and superseded checkpoints separately from the export.

## Implementation status

| Harness | Mechanism |
|---|---|
| `preprocessing`, `measures` | Wave 1 ladder and paired orders, 1,800 s children, speed and two memory modes, versioned checkpoints |
| `sparkmobility` | Standalone paired orders, 1,800 s case and staging children, versioned checkpoints, input-keyed staging, separate memory modes |
| `mobility_laws`, `motifs`, `social_recast`, `evaluation` | Standalone two-pass helpers, 1,800 s children |
| `network` | Standalone cold single-call measurements and end-to-end R/OSRM results, 1,800 s cases |
| `generative_models`, `privacy` | Standalone engine speed and memory profiles |
| `*/movetk_cpp` | Standalone 1,800 s driver children, whole-process and in-driver probes where available |
| `trajectory_hierarchy`, `next_location` | Standalone 1,800 s pipeline jobs and per-stage timing |
| `stvd_emd`, `radius_of_gyration_30gb` | Manual extras outside the campaign |

The Wave 1 implementation has fixture coverage. No definitive campaign results have been recorded.

## Adding a benchmark

1. Add a suite runner using the shared measurement, environment and checkpoint helpers.
2. Define the input and comparison contract, including order, output equivalence and supported thread settings.
3. Register the input in the data manifest and the runner in the coverage matrix.
4. Test the runner with synthetic data and stubbed measurement children. See [CONTRIBUTING.md](CONTRIBUTING.md).
