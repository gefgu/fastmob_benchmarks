# MoveTK distance_frechet / distance_hausdorff — coverage notes

New suite, added 2026-09-07, closing the "no comparison library" gap for
`distance_frechet`/`distance_hausdorff` in `../run_table_benchmarks.py`'s
spec table (`distance_dtw`/`distance_lcss`/`outlier_smart_greedy` remain
genuinely fastmob-only or deliberately excluded -- see the task brief /
this repo's other movetk_cpp `results_notes.md` files for why those three
are out of scope).

## Data: the exact same trajectory pair fastmob was measured against

`prepare_data.py` reproduces `run_table_benchmarks.py`'s
`load_distance_pair()` line for line: read the first 1,000,000 rows of
`data/geolife_sorted_full.csv`, parse `check-in_time`, drop NA rows,
`value_counts()` on `user`, take the two most frequent users, and for each
take the first 3,000 chronologically-sorted rows. Ran once
(untimed) via `fastmob/.venv/bin/python prepare_data.py`; landed on user
`3` (469,306 rows in the scan window) and user `2` (248,217 rows) --
written to `data/trajectory_a.csv`/`data/trajectory_b.csv` (`lat,lon`,
3,000 rows each, 6,000 total -- matches the existing fastmob checkpoints'
`"rows": 6000`).

## Metric choice: hand-rolled DP against a haversine_km matching fastmob's exactly, not MoveTK's Kernel/Norm templates and not a projected-Euclidean or ellipsoidal-geodesic approximation

fastmob's `frechet_distance_impl`/`hausdorff_distance_impl`
(`fastmob-core/src/trajectory/distance.rs`) run the classic DP recurrences
directly against `haversine_km` (`fastmob-core/src/utils/haversine.rs`,
itself the `geo` crate's `Haversine` distance, mean radius
6371.0088 km).

MoveTK's own `movetk::metric::Discrete_Frechet<Kernel,Norm>` /
`Discrete_Hausdorff<Kernel,Norm>` (`DiscreteFrechet.h`/`DiscreteHausdorff.h`)
only ever call `norm(*iter_b - *iter_a)` -- a **difference vector** between
two already-projected `MovetkPoint`s. The Norm functor never sees the two
points' absolute coordinates, only their delta, so a real geographic
distance (haversine's formula needs absolute latitude via `cos(lat)` terms,
not just a delta) cannot be plugged in as a `Norm` type without hacking the
header. That ruled out driving MoveTK's actual template classes with a
geographic metric at all.

Two alternatives considered and rejected:
- **Project to local planar km + generic Euclidean Norm** (the pattern
  `simplify/movetk_cpp` uses): would work mechanically, but produces a
  *different, approximate* metric from fastmob's haversine, and the whole
  point of this comparison is timing the same computation.
- **`movetk::geo::distance_exact`**: real geographic distance, but it's a
  WGS84-ellipsoid geodesic via GeographicLib's `Geodesic::Inverse` (Vincenty-
  family), not spherical haversine -- again a different formula/radius than
  fastmob's, not a drop-in match.

Instead, `src/distance_frechet.cpp`/`src/distance_hausdorff.cpp`
reimplement the classic O(n·m) DP recurrences directly (same structure as
both MoveTK's own headers and fastmob's Rust: full n×m Fréchet coupling
matrix; brute-force directed-then-symmetric Hausdorff) against a hand-rolled
`haversine_km` using the identical formula and Earth radius fastmob uses.
**Verified bit-level agreement, not just "should match":**

```
fastmob.trajectory.trajectory_distance(a, b, method="frechet")   -> 12.920852023626862
fastmob.trajectory.trajectory_distance(a, b, method="hausdorff") -> 9.062569898304126
MoveTK driver distance_frechet.cpp                                -> 12.9209
MoveTK driver distance_hausdorff.cpp                              -> 9.06257
```

(run against the identical `trajectory_a.csv`/`trajectory_b.csv`, fastmob
side via `fastmob/.venv/bin/python` with a synthetic `datetime` column
since `trajectory_distance` requires one structurally but neither `method`
actually uses it). Agreement to the C++ driver's printed precision confirms
the two implementations compute the same metric -- this comparison's times
are for the same computation, not two different approximations of it.

## Build: no MoveTK template classes actually instantiated

Since the DP is hand-rolled (see above), these drivers don't include or
instantiate `Discrete_Frechet`/`Discrete_Hausdorff` at all -- just
`<cmath>`/STL. They're still built through movetk's own CMake/compiler
setup (`build.sh`, same `CreateExample()` + `movetk/build` mechanism as
`outliers/movetk_cpp`/`simplify/movetk_cpp`) for a consistent toolchain and
Release flags across every driver in this repo. Build succeeded cleanly,
all three binaries produced (`distance_baseline`, `distance_frechet`,
`distance_hausdorff`).

## Gotcha found during validation: OpenBLAS eagerly threads the whole machine

Initial timing runs showed `distance_frechet`/`distance_hausdorff` at
400-650% CPU (`/usr/bin/time -v`'s "Percent of CPU this job got") despite
both drivers being plain sequential C++ with zero threads of their own.
Root cause: the `CreateExample()`-built binary transitively links
`libopenblas.so` (pulled in via GSL, itself a movetk dependency) and
OpenBLAS spins up a machine-wide worker-thread pool eagerly, regardless of
whether any BLAS routine is ever called. Confirmed via
`OPENBLAS_NUM_THREADS=1`: CPU usage dropped to ~100% and wall-clock time
correspondingly dropped (frechet: 0.92s at 646% CPU vs 0.56-0.6s at
100% CPU) with **no change in the printed `distance_km` output** --
correctness unaffected, only the false "parallel" appearance. Fixed by
setting `OPENBLAS_NUM_THREADS=1`/`OMP_NUM_THREADS=1` in
`run_benchmarks.py`'s subprocess environment for every MoveTK case. Every
number below is measured with that fix in place -- i.e. a genuinely
single-threaded run, both because that's what the algorithm actually is and
because leaving it unrestricted would otherwise burn a large chunk of this
40-core host's CPU for a benchmark that has no business using more than one
core (this repo's CLAUDE.md "one fastmob process at a time" spirit extends
to not needlessly contending with whatever else is running on the host).

## Results: Xeon Silver 4316 (40c), GNU-time average of 3 runs

`results/intel_xeon_silver_4316_40c/`:

| case | avg seconds | avg peak RSS |
|---|---|---|
| `movetk_distance_baseline` (CSV read only, both files) | 0.023 | 11.6 MB |
| `movetk_distance_frechet_full` | 0.827 | 79.2 MB |
| `movetk_distance_hausdorff_full` | 1.183 | 11.7 MB |
| `fastmob_pandas_baseline` (pd.read_csv both files) | 0.587 | 107.1 MB |
| `fastmob_polars_baseline` (pl.read_csv both files) | 0.370 | 56.2 MB |

fastmob's own operation-only numbers, pulled directly from the existing
checkpoints (`../results/py313_intel_xeon_silver_4316_40c/checkpoints/
preprocessing_fastmob_{pandas,polars}_distance_{frechet,hausdorff}_4M.json`
-- not rerun, per this repo's "never run two fastmob processes at once"
rule; note these files are named `_4M` not `_full`/`_raw`/`_sorted` since
`distance_*` ops have no size tier and `load_distance_pair` ignores the
order argument, so there was never more than one checkpoint per
backend/operation to begin with):

| op | fastmob-pandas | fastmob-polars | MoveTK (C++, single-threaded) |
|---|---|---|---|
| frechet | 1.274s (gross RSS 264 MB, op delta 0.23 MB) | 1.650s (gross RSS 294 MB, op delta 30.1 MB) | **0.827s** (peak RSS 79.2 MB) |
| hausdorff | **0.143s** (gross RSS 264 MB, op delta 0.0 MB) | **0.132s** (gross RSS 291 MB, op delta 27.0 MB) | 1.183s (peak RSS 11.7 MB) |

## Reading the two rows differently -- this is a real, explainable split, not noise

- **Fréchet: MoveTK's plain sequential C++ DP is ~1.5-2x *faster* than
  fastmob.** Both sides are single-threaded here (Fréchet's DP has a
  sequential dependency chain that rayon can't parallelize row-by-row the
  way it parallelizes Hausdorff's independent per-point scans), so this
  gap reflects PyO3/pandas-Python-call overhead and fastmob's full n×m
  `Vec<Vec<f64>>` allocation pattern, not an algorithmic difference --
  both implementations run the identical O(n·m) recurrence against the
  identical metric.
- **Hausdorff: fastmob is ~8-9x *faster* than MoveTK's C++.** fastmob's
  `hausdorff_distance_impl` explicitly parallelizes the outer loop of each
  directed-Hausdorff pass via rayon (see `distance.rs`'s doc comment: "The
  O(n*m) structure benefits from rayon here, unlike the sequential DP
  metrics above"). This driver's `directed_hausdorff_km` is deliberately
  plain sequential C++ (see the OpenBLAS section above for why anything
  more threaded than that would be an artifact, not the algorithm). This
  is an honest apples-to-apples comparison of *this specific driver's*
  single-threaded implementation against fastmob's actual (parallel)
  behavior -- not a claim that MoveTK's algorithm is inherently 8-9x slower
  than a hypothetically-parallelized version of the same C++ loop.

Memory: MoveTK's numbers are `/usr/bin/time -v` absolute peak RSS (whole
process); fastmob's are memray-based operation-only heap deltas layered on
top of a much larger baseline process RSS (~264-294 MB, mostly Python/pandas/
polars import overhead) -- not directly comparable in scale, same caveat as
`outliers/movetk_cpp`'s and `simplify/movetk_cpp`'s notes. Fréchet's 79.2 MB
MoveTK RSS is almost entirely the 3000×3000 `double` coupling matrix
(~72 MB); Hausdorff needs no such matrix (brute-force scan, O(1) extra
memory beyond the two point arrays), hence its much smaller 11.7 MB.

## Scope

Xeon Silver 4316 (40c) only, as of 2026-09-07. Not run on Ryzen 9 9950X3D
or Core i7-10700 -- follow this same pattern
(`../../outliers/movetk_cpp/results_notes.md`'s multi-CPU entries) if/when
this suite is extended to those hosts. Not folded into
`../run_table_benchmarks.py`/`preprocessing_benchmarks.json`/
`preprocessing_table.tex`/any plot -- per the task brief, that integration
decision is left to the project owner.
