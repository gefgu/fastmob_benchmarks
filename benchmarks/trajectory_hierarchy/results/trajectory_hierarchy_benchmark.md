# trajectory_hierarchy Benchmark: trackintel vs. fastmob (nightly)

Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours (+ Locations), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section for why this differs from `benchmarks/jump_lengths`). Dataset: real GeoLife GPS traces, tiered by complete user count (not row count -- see README.md's "Sizing" section), from 5 users (~1.46M rows) up to the full 182-user dataset (~24.9M rows).

**Read the README's "Findings" section before comparing triplegs/trips/tours numbers across libraries** -- fastmob nightly's `generate_triplegs` does not yet implement gap-based splitting (its own docstring marks `gap_threshold_min` "reserved for future" work), so its tripleg/trip counts are **not directly comparable** to trackintel's on a real dataset with tracking gaps like GeoLife. Staypoints/Locations counts, by contrast, matched closely in testing (see README).

## Tier: n5 (1,455,317 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.03082 | 0.02971 | 48976778.2 | ok |
| fastmob-pandas | create_activity_flag | 0.00089 | 0.00085 | 1701273646.1 | ok |
| fastmob-pandas | generate_locations | 0.00481 | 0.00459 | 317361778.2 | ok |
| fastmob-pandas | generate_triplegs | 0.28854 | 0.28518 | 5103150.6 | ok |
| fastmob-pandas | generate_trips | 0.00466 | 0.00461 | 315625441.0 | ok |
| fastmob-pandas | generate_tours | 0.00483 | 0.00477 | 304859069.7 | ok |
| fastmob-polars | generate_staypoints | 0.03756 | 0.03732 | 38999097.7 | ok |
| fastmob-polars | create_activity_flag | 0.00029 | 0.00027 | 5453403957.1 | ok |
| fastmob-polars | generate_locations | 0.00240 | 0.00230 | 633342701.3 | ok |
| fastmob-polars | generate_triplegs | 0.14780 | 0.14303 | 10175023.4 | ok |
| fastmob-polars | generate_trips | 0.00304 | 0.00272 | 534302459.1 | ok |
| fastmob-polars | generate_tours | 0.00217 | 0.00201 | 724630684.1 | ok |
| trackintel | generate_staypoints | 5.24264 | 5.17080 | 281448.9 | ok |
| trackintel | create_activity_flag | 0.00010 | 0.00008 | 18872058236.6 | ok |
| trackintel | generate_locations | 0.01462 | 0.01451 | 100281769.4 | ok |
| trackintel | generate_triplegs | 5.04486 | 5.03367 | 289116.4 | ok |
| trackintel | generate_trips | 0.26602 | 0.26402 | 5512122.1 | ok |
| trackintel | generate_tours | 0.11926 | 0.11898 | 12231646.3 | ok |

## Tier: n20 (4,997,092 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.13855 | 0.13498 | 37022464.7 | ok |
| fastmob-pandas | create_activity_flag | 0.00086 | 0.00084 | 5940920247.9 | ok |
| fastmob-pandas | generate_locations | 0.00488 | 0.00459 | 1088838641.4 | ok |
| fastmob-pandas | generate_triplegs | 1.70821 | 1.68603 | 2963820.9 | ok |
| fastmob-pandas | generate_trips | 0.00552 | 0.00524 | 953705746.6 | ok |
| fastmob-pandas | generate_tours | 0.00494 | 0.00491 | 1017992289.8 | ok |
| fastmob-polars | generate_staypoints | 0.11395 | 0.11249 | 44424521.5 | ok |
| fastmob-polars | create_activity_flag | 0.00051 | 0.00031 | 16140221618.1 | ok |
| fastmob-polars | generate_locations | 0.00248 | 0.00244 | 2047766195.8 | ok |
| fastmob-polars | generate_triplegs | 0.51965 | 0.50919 | 9813775.3 | ok |
| fastmob-polars | generate_trips | 0.00446 | 0.00418 | 1194988540.8 | ok |
| fastmob-polars | generate_tours | 0.00257 | 0.00252 | 1980575019.6 | ok |
| trackintel | generate_staypoints | 20.64149 | 20.62360 | 242299.7 | ok |
| trackintel | create_activity_flag | 0.00012 | 0.00008 | 64265449914.1 | ok |
| trackintel | generate_locations | 0.02855 | 0.02839 | 176043452.9 | ok |
| trackintel | generate_triplegs | 19.19429 | 19.02194 | 262701.5 | ok |
| trackintel | generate_trips | 0.54336 | 0.54282 | 9205799.0 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: n60 (11,601,490 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.28329 | 0.28053 | 41355265.8 | ok |
| fastmob-pandas | create_activity_flag | 0.00089 | 0.00086 | 13489224065.3 | ok |
| fastmob-pandas | generate_locations | 0.00516 | 0.00510 | 2273009876.8 | ok |
| fastmob-pandas | generate_triplegs | 4.21216 | 4.16255 | 2787112.1 | ok |
| fastmob-pandas | generate_trips | 0.00803 | 0.00783 | 1481951332.3 | ok |
| fastmob-pandas | generate_tours | 0.00562 | 0.00560 | 2073378897.4 | ok |
| fastmob-polars | generate_staypoints | 0.22341 | 0.21859 | 53073175.8 | ok |
| fastmob-polars | create_activity_flag | 0.00041 | 0.00032 | 36197439806.5 | ok |
| fastmob-polars | generate_locations | 0.00344 | 0.00318 | 3645954738.1 | ok |
| fastmob-polars | generate_triplegs | 1.23399 | 1.21232 | 9569695.8 | ok |
| fastmob-polars | generate_trips | 0.00913 | 0.00889 | 1305092762.7 | ok |
| fastmob-polars | generate_tours | 0.00446 | 0.00440 | 2639231767.9 | ok |
| trackintel | generate_staypoints | 44.01696 | 44.01696 | 263568.7 | ok |
| trackintel | create_activity_flag | 0.00015 | 0.00015 | 76955897460.4 | ok |
| trackintel | generate_locations | 0.06664 | 0.06664 | 174094423.9 | ok |
| trackintel | generate_triplegs | 42.13003 | 42.13003 | 275373.4 | ok |
| trackintel | generate_trips | 1.06745 | 1.06745 | 10868448.2 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: full (24,876,978 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.58460 | 0.58282 | 42683515.3 | ok |
| fastmob-pandas | create_activity_flag | 0.00088 | 0.00085 | 29079963903.3 | ok |
| fastmob-pandas | generate_locations | 0.00581 | 0.00551 | 4511597051.2 | ok |
| fastmob-pandas | generate_triplegs | 9.13248 | 9.07612 | 2740927.6 | ok |
| fastmob-pandas | generate_trips | 0.01054 | 0.01040 | 2392693279.7 | ok |
| fastmob-pandas | generate_tours | 0.00636 | 0.00627 | 3970102743.1 | ok |
| fastmob-polars | generate_staypoints | 0.44720 | 0.44493 | 55911834.6 | ok |
| fastmob-polars | create_activity_flag | 0.00049 | 0.00038 | 66264376357.5 | ok |
| fastmob-polars | generate_locations | 0.00383 | 0.00351 | 7089993157.5 | ok |
| fastmob-polars | generate_triplegs | 2.62896 | 2.61341 | 9518972.3 | ok |
| fastmob-polars | generate_trips | 0.01504 | 0.01432 | 1736559556.9 | ok |
| fastmob-polars | generate_tours | 0.00619 | 0.00573 | 4338758324.7 | ok |
| trackintel | generate_staypoints | 98.65492 | 98.65492 | 252161.5 | ok |
| trackintel | create_activity_flag | 0.00016 | 0.00016 | 153442219496.8 | ok |
| trackintel | generate_locations | 0.13979 | 0.13979 | 177955308.9 | ok |
| trackintel | generate_triplegs | 90.08843 | 90.08843 | 276139.5 | ok |
| trackintel | generate_trips | 2.32794 | 2.32794 | 10686249.6 | ok |
| trackintel | generate_tours | — | — | — | error |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `jump_lengths`.
- `rows_per_second` is `n_positionfixes / minimum_seconds` for every stage, even though later stages (triplegs/trips/tours) operate on much smaller per-stage tables than the raw positionfixes count -- this is deliberately the *pipeline's* throughput relative to its original input size, not each stage's own table size, so stages are comparable to each other on one consistent axis.
- A `—` rows/sec or blank row means that stage was skipped or errored for that library/tier -- see the `reason`/`status` column (or `results/trajectory_hierarchy_benchmark.csv`) for why.
