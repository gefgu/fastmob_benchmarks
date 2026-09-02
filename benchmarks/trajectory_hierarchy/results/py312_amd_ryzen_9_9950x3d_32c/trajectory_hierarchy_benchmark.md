# trajectory_hierarchy Benchmark: trackintel vs. fastmob (nightly)

Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours (+ Locations), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section for why this differs from `benchmarks/jump_lengths`). Dataset: real GeoLife GPS traces, tiered by complete user count (not row count -- see README.md's "Sizing" section), from 5 users (~1.46M rows) up to the full 182-user dataset (~24.9M rows).

**Read the README's "Findings" section before comparing triplegs/trips/tours numbers across libraries** -- fastmob nightly's `generate_triplegs` does not yet implement gap-based splitting (its own docstring marks `gap_threshold_min` "reserved for future" work), so its tripleg/trip counts are **not directly comparable** to trackintel's on a real dataset with tracking gaps like GeoLife. Staypoints/Locations counts, by contrast, matched closely in testing (see README).

## Tier: n5 (1,455,317 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.03395 | 0.02910 | 50005111.4 | ok |
| fastmob-pandas | create_activity_flag | 0.00122 | 0.00089 | 1630079259.4 | ok |
| fastmob-pandas | generate_locations | 0.00515 | 0.00466 | 312654415.2 | ok |
| fastmob-pandas | generate_triplegs | 0.28680 | 0.28404 | 5123643.6 | ok |
| fastmob-pandas | generate_trips | 0.00469 | 0.00466 | 312442586.5 | ok |
| fastmob-pandas | generate_tours | 0.00479 | 0.00475 | 306607279.3 | ok |
| fastmob-polars | generate_staypoints | 0.03467 | 0.03102 | 46923201.8 | ok |
| fastmob-polars | create_activity_flag | 0.00032 | 0.00030 | 4819532862.0 | ok |
| fastmob-polars | generate_locations | 0.00225 | 0.00194 | 749184827.8 | ok |
| fastmob-polars | generate_triplegs | 0.14845 | 0.14664 | 9924719.6 | ok |
| fastmob-polars | generate_trips | 0.00319 | 0.00278 | 523018784.9 | ok |
| fastmob-polars | generate_tours | 0.00230 | 0.00204 | 711685520.0 | ok |
| trackintel | generate_staypoints | 5.17851 | 5.11276 | 284644.1 | ok |
| trackintel | create_activity_flag | 0.00011 | 0.00007 | 19770926655.6 | ok |
| trackintel | generate_locations | 0.01501 | 0.01458 | 99798174.7 | ok |
| trackintel | generate_triplegs | 5.15082 | 5.12894 | 283746.3 | ok |
| trackintel | generate_trips | 0.26919 | 0.26806 | 5428990.3 | ok |
| trackintel | generate_tours | 0.11935 | 0.11906 | 12223771.6 | ok |

## Tier: n20 (4,997,092 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.13570 | 0.13324 | 37505316.0 | ok |
| fastmob-pandas | create_activity_flag | 0.00086 | 0.00085 | 5906377561.5 | ok |
| fastmob-pandas | generate_locations | 0.00473 | 0.00453 | 1102228853.1 | ok |
| fastmob-pandas | generate_triplegs | 1.71633 | 1.69364 | 2950503.5 | ok |
| fastmob-pandas | generate_trips | 0.00546 | 0.00542 | 922734893.3 | ok |
| fastmob-pandas | generate_tours | 0.00501 | 0.00497 | 1005359898.9 | ok |
| fastmob-polars | generate_staypoints | 0.11169 | 0.11155 | 44796180.0 | ok |
| fastmob-polars | create_activity_flag | 0.00051 | 0.00045 | 11028751120.3 | ok |
| fastmob-polars | generate_locations | 0.00280 | 0.00262 | 1909642221.9 | ok |
| fastmob-polars | generate_triplegs | 0.52051 | 0.51196 | 9760695.3 | ok |
| fastmob-polars | generate_trips | 0.00434 | 0.00421 | 1185808251.3 | ok |
| fastmob-polars | generate_tours | 0.00285 | 0.00257 | 1947650299.3 | ok |
| trackintel | generate_staypoints | 20.80349 | 20.52378 | 243478.2 | ok |
| trackintel | create_activity_flag | 0.00011 | 0.00008 | 63911411421.5 | ok |
| trackintel | generate_locations | 0.02886 | 0.02862 | 174624619.0 | ok |
| trackintel | generate_triplegs | 18.78915 | 18.61594 | 268430.8 | ok |
| trackintel | generate_trips | 0.53262 | 0.53178 | 9396917.2 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: n60 (11,601,490 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.28407 | 0.27903 | 41577679.1 | ok |
| fastmob-pandas | create_activity_flag | 0.00090 | 0.00087 | 13293470049.7 | ok |
| fastmob-pandas | generate_locations | 0.00615 | 0.00573 | 2023656979.8 | ok |
| fastmob-pandas | generate_triplegs | 4.27640 | 4.25719 | 2725150.6 | ok |
| fastmob-pandas | generate_trips | 0.00783 | 0.00768 | 1511179262.7 | ok |
| fastmob-pandas | generate_tours | 0.00558 | 0.00553 | 2095959476.3 | ok |
| fastmob-polars | generate_staypoints | 0.23078 | 0.22952 | 50547395.5 | ok |
| fastmob-polars | create_activity_flag | 0.00058 | 0.00051 | 22630440234.7 | ok |
| fastmob-polars | generate_locations | 0.00324 | 0.00303 | 3831432135.6 | ok |
| fastmob-polars | generate_triplegs | 1.27413 | 1.26800 | 9149429.5 | ok |
| fastmob-polars | generate_trips | 0.00963 | 0.00925 | 1254728146.9 | ok |
| fastmob-polars | generate_tours | 0.00420 | 0.00402 | 2885660087.5 | ok |
| trackintel | generate_staypoints | 44.69399 | 44.69399 | 259576.1 | ok |
| trackintel | create_activity_flag | 0.00016 | 0.00016 | 74147074079.9 | ok |
| trackintel | generate_locations | 0.06591 | 0.06591 | 176021654.3 | ok |
| trackintel | generate_triplegs | 42.40632 | 42.40632 | 273579.3 | ok |
| trackintel | generate_trips | 1.06753 | 1.06753 | 10867559.6 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: full (24,876,978 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.58745 | 0.58611 | 42444158.3 | ok |
| fastmob-pandas | create_activity_flag | 0.00089 | 0.00086 | 28818377739.0 | ok |
| fastmob-pandas | generate_locations | 0.00550 | 0.00529 | 4705855403.2 | ok |
| fastmob-pandas | generate_triplegs | 9.25795 | 9.23650 | 2693335.0 | ok |
| fastmob-pandas | generate_trips | 0.01060 | 0.01048 | 2372516413.7 | ok |
| fastmob-pandas | generate_tours | 0.00641 | 0.00634 | 3921464245.0 | ok |
| fastmob-polars | generate_staypoints | 0.47081 | 0.46587 | 53398631.4 | ok |
| fastmob-polars | create_activity_flag | 0.00052 | 0.00047 | 53134912242.3 | ok |
| fastmob-polars | generate_locations | 0.00376 | 0.00341 | 7302490594.4 | ok |
| fastmob-polars | generate_triplegs | 2.80212 | 2.77957 | 8949952.0 | ok |
| fastmob-polars | generate_trips | 0.01518 | 0.01474 | 1687914213.7 | ok |
| fastmob-polars | generate_tours | 0.00624 | 0.00574 | 4332776407.4 | ok |
| trackintel | generate_staypoints | 99.84325 | 99.84325 | 249160.3 | ok |
| trackintel | create_activity_flag | 0.00016 | 0.00016 | 152442611605.4 | ok |
| trackintel | generate_locations | 0.14179 | 0.14179 | 175449124.1 | ok |
| trackintel | generate_triplegs | 91.65872 | 91.65872 | 271408.8 | ok |
| trackintel | generate_trips | 2.33638 | 2.33638 | 10647672.7 | ok |
| trackintel | generate_tours | — | — | — | error |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `jump_lengths`.
- `rows_per_second` is `n_positionfixes / minimum_seconds` for every stage, even though later stages (triplegs/trips/tours) operate on much smaller per-stage tables than the raw positionfixes count -- this is deliberately the *pipeline's* throughput relative to its original input size, not each stage's own table size, so stages are comparable to each other on one consistent axis.
- A `—` rows/sec or blank row means that stage was skipped or errored for that library/tier -- see the `reason`/`status` column (or `results/trajectory_hierarchy_benchmark.csv`) for why.
