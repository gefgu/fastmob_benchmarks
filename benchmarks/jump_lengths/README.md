# jump_lengths cross-library benchmark

Speed comparison of `jump_lengths` (per-user distance between consecutive
GPS check-ins) — the single most widely-matched fastmob function in
[`../../FASTMOB_API_COMPARISION.csv`](../../FASTMOB_API_COMPARISION.csv)
(8/10 libraries) — across all 8 matched libraries, using the real-world
[Brightkite check-in dataset](https://snap.stanford.edu/data/loc-brightkite_totalCheckins.txt.gz)
at the same 5 sizes fastmob's own benchmark suite uses. fastmob itself is
**cited, not re-run** — see the caveat in `results/jump_lengths_benchmark.md`.

## Why a baseline-subtraction design

`hyperfine` times a whole process: interpreter startup, imports, data
loading, *and* compute. A fair per-library "compute-only" number requires
subtracting a baseline (same interpreter, same data load, no compute) from
the full run. All 7 Python libraries share one baseline definition — "read
the CSV into a plain pandas DataFrame, nothing else" — run through **each
library's own venv interpreter** (not one shared venv), since the whole
point is cancelling that specific Python's process-startup + import
overhead (e.g. HuMobi's TensorFlow-laden venv has very different baseline
overhead than TransBigData's leaner one). Library-specific preprocessing
(geometry construction for MovingPandas/trackintel, manual point-object
construction for Tracktable, datetime dtype coercion for PTRAIL) stays
counted as part of that library's *compute* time — it's real, distinctive
work, not generic I/O. MoveTK gets its own minimal C++ baseline binary
since there's no Python process to reuse.

## Data

[`prepare_data.py`](prepare_data.py) (run once, untimed):
1. Reads the checksum-verified Brightkite download
   (`<data>/raw/loc-brightkite_totalCheckins.txt.gz`, fetched by `scripts/fetch_data.sh`).
2. Stable-sorts by `(user, check-in_time)`, mirroring fastmob's own
   `benchmarks/sorted_input_cache.py` — this is fastmob's "sorted"/
   "presorted" input-order concept. (fastmob's codebase has no "indexed"
   concept at all — only "raw" and "sorted"/"presorted" exist; this
   benchmark treats "indexed/presorted" as referring to the sorted/
   presorted variant, the only such concept that exists.)
3. Drops the handful of rows with null/unparseable fields (6 out of
   4,747,287, mirroring fastmob's own `clean_sorted_trajectory_input`).
4. Slices via `.head(size)` at fastmob's own `DEFAULT_SIZES =
   [1_000, 10_000, 100_000, 1_000_000, 4_000_000]`, writing each as a
   plain headered CSV (`data/brightkite_sorted_{1k,10k,100k,1M,4M}.csv`).

## Per-library call pattern (verified against each library's installed API)

| Library | Function used | Note |
|---|---|---|
| HuMobi | `humobi.measures.collective.jump_lengths` | Byte-identical to `.individual` copy (verified via `inspect.getsource`) |
| MovingPandas | `TrajectoryCollection.add_distance` | Geometry (shapely `Point`s + `GeoDataFrame`) built in the compute script |
| PTRAIL | `KinematicFeatures.create_distance_column` | Needs tz-naive datetime (dtype-cast quirk, handled in compute script) |
| scikit-mobility | `skmob.measures.individual.jump_lengths` | fastmob's own reference implementation |
| trackintel | `trackintel.geogr.point_haversine_dist` | **Not** `Positionfixes.jump_length()` — no such method exists in the installed package; this is the real vectorized primitive, applied with a manual shift + per-user NaN mask |
| Tracktable | `geomath.distance`, pairwise | No vectorized path exists — manual per-user `TrajectoryPoint` construction + loop; the slowest/most manual of the 7 |
| TransBigData | `tbd.getdistance` | No user-awareness built in — manual shift + groupby mask |
| MoveTK | `movetk::geo::distance_exact` | **Not** `movetk::geom::ComputeLength` (flat Euclidean, wrong for lat/lon) — geodesic distance via GeographicLib, matching what MoveTK's own `compute_statistics.cpp`/`geolife_distance_heading.cpp` use |

## MoveTK build

Tracked source lives in `movetk_cpp/src/`. `movetk_cpp/build.sh` copies it
into `movetk/src-repo/examples/` and registers it via the same
`CreateExample()` macro every other MoveTK example uses, then rebuilds
through movetk's own build. This reuses the **proven working in-tree
build path** — an earlier attempt to consume MoveTK as an installed CMake
package (`find_package(movetk CONFIG REQUIRED)` against a local
`cmake --install`) hit an upstream packaging bug: MoveTK's install rules
reference a `helpers/CreateImportTarget.cmake` file that's never actually
installed, so external consumption of the package config is broken as
shipped. Building in-tree sidesteps it entirely, since the `c2d::movetk`
target already exists in-memory when built as part of the main project.

## Running it

```bash
# One-time setup
scripts/fetch_data.sh   # raw Brightkite download
$FASTMOB_PYTHON benchmarks/jump_lengths/prepare_data.py
benchmarks/jump_lengths/movetk_cpp/build.sh

# Sanity check before spending hyperfine budget
cd benchmarks/jump_lengths && ./smoke_test.sh

# The real sweep (~30-45 min; backgrounded is recommended)
./run_hyperfine.sh > run_hyperfine.log 2>&1 &

# Collect + report (any modern Python works, no special deps beyond stdlib)
python3 benchmarks/jump_lengths/analyze_results.py
```

## hyperfine tuning

- Default tier (scikit-mobility, PTRAIL, TransBigData, trackintel,
  MovingPandas, MoveTK — all 5 sizes): `--warmup 1 --min-runs 10`.
- HuMobi (all 5 sizes): `--warmup 1 --min-runs 5` — TensorFlow's transitive
  import dominates every run and is low-variance, so fewer samples are
  needed.
- Tracktable at 1M/4M only (1k/10k/100k stay in the default tier):
  `--warmup 0 --min-runs 3`, decided from a pre-sweep timed trial
  (~20s at 1M, ~79s at 4M) rather than guessing blind — its jump-lengths
  path is an unvectorized per-row Python loop with no other library's
  vectorization available to it.
- Every command is wrapped in `timeout 300` as a safety net against a
  runaway case hanging the whole sweep.

## Results

[`results/jump_lengths_benchmark.csv`](results/jump_lengths_benchmark.csv) /
[`results/jump_lengths_benchmark.md`](results/jump_lengths_benchmark.md) —
generated by `analyze_results.py` from `results/raw/*.json` (hyperfine
exports, gitignored) plus fastmob's cited numbers (hardcoded in
`analyze_results.py`, transcribed from
an earlier fastmob in-process run (`fastmob_spatial_speed_sorted_{pandas,polars}.json`)).
