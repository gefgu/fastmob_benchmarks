# trajectory_hierarchy: trackintel vs. fastmob (nightly) hierarchy benchmark

Speed comparison of the trackintel-style trajectory hierarchy —
`Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours` (+ `Locations`) — between
trackintel (the library this data model is named after and modeled on) and fastmob's own
reimplementation of it, which currently only exists on the `nightly` branch (see
[`../../FASTMOB_API_COMPARISION.md`](../../FASTMOB_API_COMPARISION.md) for how this feature
moved trackintel from 6th to 2nd place in API match-count). fastmob's own `CLAUDE.md`
explicitly flagged this comparison as **deliberately deferred** — this benchmark fills that
gap.

## Why GeoLife, not Brightkite

Every other benchmark in this repo (`../jump_lengths/`) uses the Brightkite check-in dataset.
This one uses **GeoLife** instead: 182 real users, real dense GPS traces (points every 1-5
seconds), confirmed **24,876,978 rows** across the full dataset (`prepare_data.py`'s own
output). Staypoint-detection distance/time thresholds (both libraries' `dist_threshold`/
`spatial_radius_km`, `time_threshold`/`minutes_for_a_stop`) were designed for continuous GPS
tracking, not sparse check-ins — GeoLife is the domain-correct real dataset for this specific
comparison, and it clears "millions of data points" on its own with zero synthetic
replication.

## Sizing: by user count, not row count

`prepare_data.py` tiers by **cumulative complete users** (`n5`, `n20`, `n60`, `full` = all 182
users), not `.head(n)` row slicing like `jump_lengths` — cutting a user's trajectory
mid-stream would create spurious "trip never returns"/"never reaches a staypoint" artifacts,
since every stage here is a per-user grouped operation over a *continuous* timeline. Actual
row counts per tier (from a real `prepare_data.py` run):

| Tier | Users | Rows |
|---|---:|---:|
| `n5` | 5 | 1,455,317 |
| `n20` | 20 | 4,997,092 |
| `n60` | 60 | 11,601,490 |
| `full` | 182 | 24,876,978 |

## Pipeline stages and parameter equivalence

Both libraries follow the same real call order (verified directly against installed
trackintel==1.4.2 and fastmob's nightly-branch source):

```
positionfixes -> generate_staypoints -> create_activity_flag -> generate_locations
              -> generate_triplegs -> generate_trips -> generate_tours
```

Units differ (meters+minutes vs. km+minutes) and default values are **not** equivalent
between the two libraries out of the box, so every parameter below is set explicitly rather
than relying on each library's own default:

| Concept | trackintel | fastmob | Value used |
|---|---|---|---|
| Stop spatial radius | `dist_threshold` (m) | `spatial_radius_km` | 100 m / 0.1 km |
| Stop minimum duration | `time_threshold` (min) | `minutes_for_a_stop` (min) | 20.0 |
| Activity dwell threshold | `create_activity_flag(time_threshold=...)` | `create_activity_flag(time_threshold_min=...)` | 20.0 |
| Tracking-gap cutoff | `gap_threshold` (min) | `no_data_for_minutes` (min) | 15.0 |
| Location cluster radius | `epsilon` (m) | `epsilon_km` | 100 m / 0.1 km |
| Location min samples | `num_samples` | `min_samples` | 1 |

**The gap-threshold mapping matters a lot in practice.** fastmob's `stay_locations` defaults
`no_data_for_minutes` to `1e12` (effectively disabled) while trackintel defaults
`gap_threshold=15`; leaving fastmob's default in place inflated its staypoint count ~10x
relative to trackintel's in early testing of this benchmark (3,928 vs. 408 staypoints at the
`n5` tier) purely from that parameter mismatch, not a real algorithmic difference — passing
`no_data_for_minutes=15.0` explicitly closed that gap almost exactly (407 vs. 408).

## Findings from initial testing (n5 tier, 1 iteration)

| Stage output | trackintel | fastmob (pandas/polars, identical) |
|---|---:|---:|
| Staypoints | 408 | 407 |
| Locations | 162 | 168 |
| Triplegs | 4,146 | 388 |
| Trips | 4,145 | 388 |
| Tours | 61 | 72 |

Staypoints/Locations match closely once parameters are aligned (see above) — a strong
cross-validation signal that the two libraries' stop-detection/clustering algorithms agree at
the semantic level. **Triplegs/Trips do not, and this is a real, documented feature gap, not
a benchmark bug**: fastmob's `Triplegs` module docstring states `gap_threshold_min` is
"reserved for future gap-based tripleg splitting; unused by the current
`between_staypoints` method," whereas trackintel's `generate_triplegs` *does* split a tripleg
wherever a tracking gap exceeds `gap_threshold` — and GeoLife has many such gaps (182 users
recorded across 18,670 separate session files with large real-world gaps between them).
trackintel therefore reports one tripleg per session-boundary-or-staypoint, while fastmob
nightly reports only one tripleg per staypoint-to-staypoint span, undercounting by ~10x on
this dataset. **Do not read the triplegs/trips/tours rows in `results/` as directly
comparable performance-for-equivalent-work numbers until this fastmob feature gap closes** —
report it as a functional-completeness finding alongside the timing numbers, not just a speed
result.

**trackintel's `generate_tours` can also raise an internal `AssertionError` on real data at
some tiers.** Reproduced directly (not a fluke, not a bug in this benchmark's scripts): at the
`n20` tier, `trips.generate_tours(staypoints=sp)` raises
`AssertionError: dtype of started_at is object but has to be datetime64 and timezone aware`
from trackintel's own `model/tours.py:58` `Tours.validate()`, called from
`preprocessing/trips.py:188`'s `Tours(tours)` construction — i.e. trackintel's own
`generate_tours` internally builds a `tours` DataFrame whose `started_at` column ends up
`object`-dtyped (not the input `trips`, which was directly verified to already be a fully
populated, non-null, correctly `datetime64[us, UTC]`-typed frame going in). This is a
trackintel-side robustness issue on this real dataset/tier, not something to route around in
the benchmark scripts — `compute_trackintel.py`'s `generate_tours` stage is wrapped in its own
try/except specifically so this failure is recorded as `status="error"` for that stage/tier in
`results/` and does not abort the rest of the sweep.

## Timing method

In-process timed loop (`utils.py:run_timed_stage` — 1 warmup call + N iterations,
`time.perf_counter()`), mirroring the pattern `../../../fastmob/benchmarks/utils.py`
(`run_timed_call`/`summarize_times`) and `fastmob/benchmarks/trajectory/speed_suite.py`/
`*_large_scale.py` already use — **not** `jump_lengths`'s hyperfine-subprocess design. This
pipeline is 6 chained stages per tier (unlike `jump_lengths`'s single fast primitive);
re-paying interpreter/import/data-load cost via a fresh subprocess per stage would be wasteful
and awkward to chain (each stage consumes the *previous stage's output object*, not the raw
CSV). Each stage's own object is reused across iterations rather than rebuilt from scratch,
since every stage returns a new object rather than mutating its input.

## fastmob build

Run against `/mnt/raid5/gustavo/fastmob` on the `nightly` branch (the only branch with this
trajectory hierarchy) using its own existing `.venv` (rebuilt via
`env -u CONDA_PREFIX uv run --no-sync maturin develop --release` when the compiled extension
is stale relative to the currently checked-out source — confirmed necessary at the start of
this benchmark's development, since the pre-existing `.venv` had a `_core.so` missing a
function (`diversity_batch`) that current source imports). Both `pandas` and `polars`
backends are swept (`--backend` on `compute_fastmob.py`), matching fastmob's own convention.

## Running it

```bash
# One-time setup (untimed)
movingpandas/.venv/bin/python benchmarks/trajectory_hierarchy/prepare_data.py

# Sanity check before spending the full sweep's time budget
cd benchmarks/trajectory_hierarchy && ./smoke_test.sh

# The real sweep (backgrounded recommended -- expect a long run, especially trackintel
# at the n60/full tiers; see run_suite.sh for any tier skipped/capped per library)
./run_suite.sh > run_suite.log 2>&1 &

# Collect + report
python3 benchmarks/trajectory_hierarchy/analyze_results.py
```

## Results

[`results/trajectory_hierarchy_benchmark.csv`](results/trajectory_hierarchy_benchmark.csv) /
[`results/trajectory_hierarchy_benchmark.md`](results/trajectory_hierarchy_benchmark.md) —
generated by `analyze_results.py` from `results/raw/*.json` (gitignored).
