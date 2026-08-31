# Notes on `preprocessing_placeholder.tex`

Full methodology, fixes, and findings behind the preprocessing/post-processing/
trajectory-similarity benchmark table at 4M rows of GeoLife GPS traces. The
table itself (`preprocessing_placeholder.tex`) is paper-ready and does not
reference this file — everything here is the detail that doesn't belong in a
paper table note, kept alongside the table for continuity across sessions.

## Cell legend

- Each data cell is `time (s) / peak memory (MB)`.
- Memory is GNU `/usr/bin/time -v` maximum RSS minus an operation-specific
  load-only baseline in the same virtual environment.
- Timings are operation-only `perf_counter` measurements after input
  construction, averaged over 3 iterations (average, not minimum — a
  deliberate choice, see `CLAUDE.md`).
- `n/a`: the library has no equivalent operation at all (not attempted).
- `timeout`: the operation was attempted and did not complete within budget
  (900s by default; movingpandas was re-run overnight with an ~8.9 hour
  budget — see below).
- `X.XX`: applies in principle (real API confirmed to exist) but not yet
  benchmarked.

The last six rows (`interpolate_linear`, `smooth_kalman`,
`distance_dtw`/`distance_frechet`/`distance_hausdorff`/`distance_lcss`) are
new coverage from `fastmob.trajectory`, not exercised by the previous table.

## Dataset: Brightkite → GeoLife

This run switched from Brightkite (sparse social check-ins — median ~105min /
mean ~5.8h gap between a user's own consecutive points) to GeoLife (continuous
GPS traces, ~6s median gap). Brightkite is a poor semantic fit for the six new
continuous-trajectory operations (filling gaps and denoising jitter that
barely exist at check-in-level sparsity, comparing shapes that are near-
degenerate at that sparsity). Every operation was re-measured against GeoLife
for consistency rather than mixing the two datasets within one table.

## Two implementation bugs found and fixed in the benchmark harness itself

These are not library-comparison findings — they were bugs in this repo's own
benchmark code, fixed before any numbers were trusted.

1. The `distance_*` loader originally scanned GeoLife's full ~24.9M-row file
   just to pick 2 users out of it, which alone exceeded the timeout budget.
   Fixed by capping the scan to the first 1M rows (GeoLife is block-sorted by
   user, so this still spans several complete users).
2. `distance_dtw`/`frechet`/`hausdorff`/`lcss` are O(n×m) dynamic-programming
   comparisons, not per-row O(n) operations. A naive DTW table between two
   full GeoLife users (~100k–250k points each) needs on the order of n×m×8
   bytes — roughly 320GB at 200k points/side — which exhausted memory
   outright. Each trajectory in the `distance_*` rows is therefore capped at
   a fixed 3,000 points regardless of the table's nominal 4M-row scale
   (matching typical published DTW/Fréchet benchmark scales), not scaled with
   size the way every other row is.

## movingpandas: 13 of 14 operations completed for real

movingpandas is dramatically slower than fastmob at GeoLife's density across
every operation it supports — fastmob completes the identical operations in
1–4 seconds, while movingpandas ranges from tens of seconds to nearly an hour.
The original 900s per-case budget was far too short to tell "slow" from
"stuck": it produced `timeout` for most movingpandas operations, so the
budget was widened to ~32,000s (≈8.9 hours) per case for an overnight re-run.

Result — 13 of movingpandas's 14 applicable operations completed for real:

| Operation | Time (s) |
|---|---|
| compress | 390.2 |
| stay_locations | 1391.3 |
| simplify_min_time_delta | 143.2 |
| simplify_min_distance | 433.9 |
| simplify_max_distance | 1523.7 |
| simplify_top_down_time_ratio | 2928.5 |
| segment_temporal | 31.7 |
| segment_observation_gap | 248.5 |
| segment_speed | 830.6 |
| segment_stop | 2166.1 |
| segment_angle_change | 2794.8 |
| segment_value_change | 3405.3 |
| smooth_kalman | 3567.8 |

This confirms real, if extreme, algorithmic scaling behavior on dense
continuous trajectories, not a broken environment.

**`simplify_douglas_peucker` is the one exception**: it ran for the entire
~8.9-hour budget without finishing and was killed. Given every other
movingpandas operation in this table completed within an hour at most, this
one specific path (`DouglasPeuckerGeneralizer`) appears to hit something
qualitatively worse than "slow" on this data, not just an extreme point on
the same curve. Its `timeout` cell reflects a confirmed, final result, not an
interrupted measurement.

movingpandas's 12 API mappings in the table (compress, stay_locations, all
`simplify_*`, all `segment_*`) are all confirmed real and now genuinely
exercised to completion. `smooth_kalman`'s comparison is
`movingpandas.KalmanSmootherCV.smooth` — confirmed by name via
`fastmob.trajectory.smooth`'s own `kalman_cv` docstring, which cites
movingpandas's `KalmanSmootherCV` as its reference implementation. The class
only loads if the optional `stonesoup` dependency is installed (a plain
import of `movingpandas` otherwise warns `"Missing optional dependencies...
please install Stone Soup"` and silently omits the smoother classes from the
module namespace); it was installed in this venv specifically to run this
comparison.

## fastmob's own `outlier_smart_greedy`: found a real bug, fixed it, verified it

`outlier_smart_greedy` keeps the single longest run of *mutually* consistent
points, unlike `outlier_greedy`/`outlier_zheng`'s adjacent-pair or
contiguous-run checks. It was found timing out at 4M rows on both backends
despite every other fastmob operation in this table finishing in under 4
seconds, and was traced to a real bug (not just an inherent limit) in
`fastmob-core/src/preprocessing/outliers/greedy.rs`: the original
implementation tracked every candidate "consistent chain" as its own
heap-allocated `Vec<usize>` history, and because one point can extend more
than one existing chain at once without the resulting duplicates ever being
merged, the total stored indices across all chains could approach O(n²) on
dense, noisy input — observed directly as 70+GB resident memory before the
process was killed.

Two fix attempts were made, and the first is worth recording as a lesson, not
erasing.

**Attempt 1** reformulated the whole thing as a textbook longest-path-in-a-DAG
dynamic program (two flat O(n) arrays, `best_len`/`pred`, scanning every prior
point per candidate). This fixed the memory bound, verified against all 149
Rust tests, but a follow-up scaling check caught a real regression before it
shipped to the table: at 100k rows it took 193s, about 200x slower than the
original buggy version's 0.93s at the same size, because a full scan of every
prior point abandons the original's implicit pruning (only comparing against
current chain-tails, typically far fewer than n unless the data is heavily
fragmented). Re-running at 4M confirmed it: still timed out at 900s on both
backends, just with bounded (~2GB) memory instead of unbounded — a real
improvement, but not the fix.

**Attempt 2 (shipped)** keeps the original's tails-only scan exactly, and
fixes only the actual root cause: rather than letting a point that extends k
existing chains create k new duplicate chains all sharing the same tail, it
collapses them into the single longest one (any future point's consistency
with a tail depends only on that tail's own coordinates, so a shorter chain
sharing a tail can never do anything the longer one can't — discarding it
loses nothing). Memory is now O(active tails) ≤ n using two flat arrays
instead of nested `Vec`s of full histories, and per-point cost dropped from
"O(n) always" back to "O(active tails), typically far below n."

Verified again against all 149 Rust tests (both `smart_greedy` tests
unchanged) and fastmob's full Python suite (1066 passed, 22 pre-existing
failures already in the repo's other in-progress work, unrelated to this
change, 0 regressions), rebuilt via `maturin develop --release`. A standalone
scaling check confirmed the fix:

| Rows | Time (s) |
|---|---|
| 10k | 0.019 |
| 100k | 0.031 |
| 500k | 0.123 |
| 1M | 0.749 |
| 2M | 2.538 |
| 4M | 24.891 |

No blowup, and dramatically faster than either prior version even at small
sizes. The harness confirms the same result end-to-end: **25.54s pandas /
24.24s polars at 4M rows (average of 3 iterations), 0.0MB measured delta**
(both replacing the table's earlier `timeout` entries).

**Independent cross-check** (not part of the fix, found afterward): MoveTK's
own `SmartGreedyOutlierDetector` — the reference implementation
`outlier_smart_greedy` was ported from — was run standalone against the same
GeoLife data and did not finish in 47 minutes at just 100k rows (killed).
This is strong outside evidence that the difficulty here is real and belongs
to the algorithm family (multi-hypothesis chain-tracking without same-tail
deduplication), not a fastmob-specific weakness — and that fastmob's fixed
version, after deduplication, is now doing something MoveTK's own C++
reference implementation does not.

## Comparison-library API grounding

Every non-`n/a` cell was checked against the comparison library's actually-
installed source (direct `import`/`hasattr` probing in each library's own
local venv for skmob/movingpandas/ptrail, and precise class/header-name
grepping of MoveTK's `API_COVERAGE.md`), not carried forward from the
original script's hardcoded comparison-library allowlist, which turned out to
be itself incomplete.

**skmob** implements `skmob.preprocessing.{filtering,compression,clustering,
detection}`, so `filter`, `compress`, `cluster`, and `stay_locations` (via
`detection.stay_locations`) are all real comparisons — the original table's
`n/a` on `compress` and `stay_locations` was wrong. `skmob.preprocessing` has
no segmentation module at all and `compression` has no `simplify` function,
so every `simplify_*`/`segment_*` row correctly stays `n/a`. skmob's own
`filter()` is itself a speed-threshold outlier-style filter, but it is not
additionally listed as a comparison for `outlier_greedy`/`outlier_zheng`: it
is already the comparison for fastmob's own `filter` row, and double-counting
the same function against a second, geometrically distinct fastmob operation
would overstate skmob's coverage.

**ptrail**'s `Filters` class has `hampel_outlier_detection` (comparison for
`outlier_hampel`) and several speed/distance-threshold methods
(`filter_by_max_speed`, `filter_outliers_by_consecutive_speed`, etc.); the
latter are not mapped to `outlier_greedy`/`outlier_smart_greedy`/
`outlier_zheng` because those fastmob operations implement specific published
geometric-outlier algorithms (greedy/smart-greedy heuristics, Zheng et al.)
that a speed/distance threshold filter does not replicate — only Hampel is a
genuinely comparable statistical-outlier method. ptrail's
`preprocessing.interpolation.Interpolation.interpolate_position` is a real
analogue for `interpolate_linear`. ptrail's full module tree
(`core`/`features`/`preprocessing.{filters,helpers,interpolation,
statistics}`/`utilities`/`visualization`) has no compress/cluster/segment/
simplify equivalent, so those stay `n/a`.

Getting `outlier_hampel` to actually run required one more fix: ptrail's own
`hampel_outlier_detection` was written against a pre-1.0 `hampel` PyPI
release that returned the outlier-index array directly; the only release
compatible with the currently-installed pandas is 1.0.2, which instead
returns a `Result` namedtuple, so ptrail's own code raised `IndexError` on
every input until a small compatibility shim (rebinding
`ptrail.preprocessing.helpers.hampel` to unwrap `Result.outlier_indices`) was
added in the benchmark harness itself, mirroring the existing `numpy.NaN`
shim already needed for skmob.

## MoveTK: real measurements, not documentation estimates

**`outlier_greedy` and `outlier_zheng`** are real measurements:
`outlierdetection/{GreedyOutlierDetector,SmartGreedyOutlierDetector,
ZhengOutlierDetector}.h` are near-exact matches for `outlier_greedy`/
`outlier_smart_greedy`/`outlier_zheng` respectively, and this repo already
had (from earlier work, not this pass) custom driver source at
`benchmarks/outliers/movetk_cpp/src/` wiring MoveTK's real `OutlierDetection`
API to a CSV reader, explicitly referencing this project's own tie-break
conventions in its comments. That existing driver was built (`cmake` via
MoveTK's own in-tree example mechanism — consuming MoveTK as an installed
CMake package hits an upstream bug where its install rules reference a helper
file that's never actually installed, so in-tree building is the only working
path). A matching `outliers_baseline` (read-only I/O, no detection call) was
added to isolate compute time the same way the rest of this table does, and
GeoLife's raw `user,check-in_time,latitude,longitude` was converted to the
driver's expected `uid,row_index,lat,lon,timestamp_s` schema at the full
4M-row scale.

Timed with `hyperfine` (5 runs each, 1 warmup):

| | Full (s) | Compute-only (s) |
|---|---|---|
| baseline | 2.72 | — |
| outliers_greedy | 7.86 | ≈5.14 |
| outliers_zheng | 5.98 | ≈3.26 |

Peak RSS via a separate `/usr/bin/time -v` run, baseline-subtracted, gives the
307.3MB/311.6MB in the table.

`outlier_smart_greedy` is the one exception left `timeout`: run standalone
against the same data, it did not finish in 47 minutes at just 100k rows
(killed) — see the fastmob `outlier_smart_greedy` section above for why this
cross-validates fastmob's own fix rather than indicating a MoveTK-specific
problem. There is no Hampel-based detector among MoveTK's outlier classes
(only Greedy/SmartGreedy/OutputSensitive/Zheng), so `outlier_hampel` is
correctly `n/a` for MoveTK.

**`simplify_douglas_peucker`** is likewise a real measurement: this repo had
driver source for Imai-Iri/Chan-Chin simplification (different algorithms
fastmob doesn't implement) but not Douglas-Peucker specifically, so a new
driver (`benchmarks/simplify/movetk_cpp/src/simplify_douglas_peucker.cpp`)
was written this pass, instantiating
`movetk::simplification::DouglasPeucker<MovetkGeometryKernel, FindFarthest>`
— the same template MoveTK's own stock
`examples/douglas_peucker_simplification.cpp` demonstrates — against the
existing suite's established `x_km,y_km` planar-projected CSV convention
(GeoLife's lat/lng projected per-user via the identical equirectangular
formula, same mean latitude and Earth radius constant, as fastmob's own
`project_local_planar_km`, so both sides simplify identical coordinates at an
identical `epsilon_km=0.05` threshold). A matching `simplify_baseline` was
added the same way as the outliers one. Result: baseline 2.68s, full 3.96s
(compute ≈1.28s), peak RSS baseline-subtracted to 268.8MB.

**Remaining MoveTK cells** (`cluster`, 4 other `simplify_*`, all 6
`segment_*`, `interpolate_linear`, `distance_*`) stay `X.XX`: real classes/
headers for all of them are confirmed present in `API_COVERAGE.md`, but
wiring each up is genuinely more work than outliers/Douglas-Peucker turned
out to be, not a documentation gap.

- **Interpolation** was scoped out after inspection, not left unexamined:
  MoveTK's real `Interpolator<linear_interpolator_tag, ...>`
  (`interpolation/LinearInterpolator.h`) takes a 5-parameter trait (lat/lon/
  timestamp/speed/heading column indices) and interpolates between exactly
  two probes at a time on a fixed sampling rate — GeoLife has no speed/
  heading columns, so a driver would first need to derive them, meaningfully
  more scaffolding than the direct point-in/point-out APIs outliers and
  Douglas-Peucker exposed.
- **Segmentation** was investigated, not just skipped for lack of time:
  MoveTK's stock `segment_by_speed.cpp` (the `TrajectorySegmentationSpeed`
  binary already compiled in `movetk/build/examples/`) turns out to be
  entangled with MoveTK's own `ProbeReader`/`TrajectoryReader` I/O framework
  and HERE's `TabularTrajectoryTraits` probe schema, which expects a
  precomputed `SPEED` column GeoLife doesn't have — a meaningfully bigger and
  riskier lift than outliers/Douglas-Peucker's direct, hand-rolled-CSV-in
  algorithm calls.
- **Clustering** has no stock example at all to adapt (`Clustering.h` exists
  but zero example code references it), so it would need ground-up API
  discovery with no working reference, unlike every operation actually
  measured this pass.

Both segmentation and clustering remain real candidates for a future pass,
deliberately not attempted this pass given that risk profile. MoveTK has no
filter/compress/stay_locations/smoothing equivalent, so those stay `n/a`.

## 2026-08-30/31: MoveTK's 3 measured cells re-run with GNU time, not hyperfine

The three real MoveTK cells above (`outlier_greedy`, `outlier_zheng`,
`simplify_douglas_peucker`) were originally measured with `hyperfine` (5
runs, 1 warmup) via `benchmarks/{outliers,simplify}/movetk_cpp/
run_hyperfine.sh`. Both scripts were replaced with `run_benchmarks.py`
(GNU `/usr/bin/time -v`, averaged over 3 runs), matching every other
GNU-time-based measurement in this repo instead of hyperfine's own timing
model. The three cells were re-measured and the table/JSON updated to the
new numbers; methodology (compute-only = full run average minus a
load-only baseline average, for both time and memory) is unchanged from
the original hyperfine-based pass:

| operation | old (hyperfine, compute-only) | new (GNU time avg-of-3, compute-only) |
|---|---|---|
| outlier_greedy | 5.14s / 307.3MB | 4.88s / 307.1MB |
| outlier_zheng | 3.26s / 311.6MB | 3.82s / 311.3MB |
| simplify_douglas_peucker | 1.28s / 268.8MB | 1.97s / 268.7MB |

Memory is essentially unchanged (peak RSS is deterministic, not
sensitive to which timing tool drives the process or to system load) —
this is a useful cross-check that the new harness's baseline-subtraction
is computing the same thing the old one did. Time moved by 5-54% in
either direction, most plausibly system-load noise: this machine had
substantially more persistent background CPU load (VLLM, Ray, ClickHouse,
etc.) by the time of the 2026-08-30/31 re-run than whenever the original
hyperfine pass ran, and MoveTK's C++ binaries are single/lightly-threaded
so they are not immune to that the way fastmob's own numbers (measured on
the same days, same load) still are relatively immune -- see this
session's fastmob perf-regression check, which found ±20-30% run-to-run
noise on this box even for tightly-scoped Rust code. `simplify_
douglas_peucker`'s 54% swing is the largest and the most likely to be
mostly noise (individual raw runs in the new measurement ranged
4.3-9.1s before baseline subtraction); it would be worth a repeat
measurement at a quieter moment if this specific number matters for a
paper claim, rather than trusting either single pass in isolation.

New raw (pre-baseline-subtraction) numbers, and the full outliers/simplify
MoveTK sweep including chan_chin/imai_iri (no fastmob analogue, not in
this table) and the new fastmob-pandas/fastmob-polars baseline comparison,
are in `../../../../outliers/movetk_cpp/results_notes.md` and
`../../../../simplify/movetk_cpp/results_notes.md`.
