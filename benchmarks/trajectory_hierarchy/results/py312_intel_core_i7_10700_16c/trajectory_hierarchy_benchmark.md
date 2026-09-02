# trajectory_hierarchy Benchmark: trackintel vs. fastmob (nightly)

Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours (+ Locations), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section for why this differs from `benchmarks/jump_lengths`). Dataset: real GeoLife GPS traces, tiered by complete user count (not row count -- see README.md's "Sizing" section), from 5 users (~1.46M rows) up to the full 182-user dataset (~24.9M rows).

**Read the README's "Findings" section before comparing triplegs/trips/tours numbers across libraries** -- fastmob nightly's `generate_triplegs` does not yet implement gap-based splitting (its own docstring marks `gap_threshold_min` "reserved for future" work), so its tripleg/trip counts are **not directly comparable** to trackintel's on a real dataset with tracking gaps like GeoLife. Staypoints/Locations counts, by contrast, matched closely in testing (see README).

## Tier: n5 (1,455,317 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.08511 | 0.06169 | 23589494.1 | ok |
| fastmob-pandas | create_activity_flag | 0.00199 | 0.00198 | 734643619.3 | ok |
| fastmob-pandas | generate_locations | 0.00901 | 0.00892 | 163071683.2 | ok |
| fastmob-pandas | generate_triplegs | 0.56526 | 0.51383 | 2832279.1 | ok |
| fastmob-pandas | generate_trips | 0.00977 | 0.00974 | 149372672.6 | ok |
| fastmob-pandas | generate_tours | 0.01022 | 0.01016 | 143256223.4 | ok |
| fastmob-polars | generate_staypoints | 0.08805 | 0.07382 | 19713720.0 | ok |
| fastmob-polars | create_activity_flag | 0.00379 | 0.00160 | 910496304.5 | ok |
| fastmob-polars | generate_locations | 0.01106 | 0.00477 | 305143748.9 | ok |
| fastmob-polars | generate_triplegs | 0.27903 | 0.22859 | 6366484.7 | ok |
| fastmob-polars | generate_trips | 0.00502 | 0.00487 | 298925706.8 | ok |
| fastmob-polars | generate_tours | 0.00314 | 0.00298 | 488160582.1 | ok |
| trackintel | generate_staypoints | 17.54355 | 17.28782 | 84181.6 | ok |
| trackintel | create_activity_flag | 0.00024 | 0.00021 | 6787542101.2 | ok |
| trackintel | generate_locations | 0.03885 | 0.03869 | 37617766.7 | ok |
| trackintel | generate_triplegs | 11.91164 | 11.89265 | 122371.1 | ok |
| trackintel | generate_trips | 0.87682 | 0.86311 | 1686141.7 | ok |
| trackintel | generate_tours | 0.37000 | 0.36775 | 3957361.8 | ok |

## Tier: n20 (4,997,092 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.23846 | 0.22076 | 22635445.1 | ok |
| fastmob-pandas | create_activity_flag | 0.00201 | 0.00200 | 2498664270.6 | ok |
| fastmob-pandas | generate_locations | 0.01074 | 0.00916 | 545487590.6 | ok |
| fastmob-pandas | generate_triplegs | 2.47567 | 2.34668 | 2129432.2 | ok |
| fastmob-pandas | generate_trips | 0.01245 | 0.01219 | 409766722.7 | ok |
| fastmob-pandas | generate_tours | 0.01196 | 0.01148 | 435393541.7 | ok |
| fastmob-polars | generate_staypoints | 0.19967 | 0.19431 | 25717284.5 | ok |
| fastmob-polars | create_activity_flag | 0.00073 | 0.00056 | 8920922019.5 | ok |
| fastmob-polars | generate_locations | 0.00313 | 0.00307 | 1629271908.6 | ok |
| fastmob-polars | generate_triplegs | 0.77694 | 0.68472 | 7298043.3 | ok |
| fastmob-polars | generate_trips | 0.00832 | 0.00822 | 607744236.5 | ok |
| fastmob-polars | generate_tours | 0.00484 | 0.00446 | 1119646017.4 | ok |
| trackintel | generate_staypoints | 71.57039 | 71.08313 | 70299.3 | ok |
| trackintel | create_activity_flag | 0.00025 | 0.00022 | 22340135311.8 | ok |
| trackintel | generate_locations | 0.07906 | 0.07900 | 63253536.5 | ok |
| trackintel | generate_triplegs | 44.55328 | 43.94501 | 113712.4 | ok |
| trackintel | generate_trips | 1.74027 | 1.73169 | 2885677.0 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: n60 (11,601,490 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.48213 | 0.44211 | 26241203.0 | ok |
| fastmob-pandas | create_activity_flag | 0.00204 | 0.00204 | 5698225638.9 | ok |
| fastmob-pandas | generate_locations | 0.01010 | 0.01007 | 1152522728.8 | ok |
| fastmob-pandas | generate_triplegs | 5.89020 | 5.38800 | 2153209.0 | ok |
| fastmob-pandas | generate_trips | 0.01685 | 0.01660 | 698786900.0 | ok |
| fastmob-pandas | generate_tours | 0.01257 | 0.01244 | 932772494.5 | ok |
| fastmob-polars | generate_staypoints | 0.36030 | 0.35476 | 32702272.9 | ok |
| fastmob-polars | create_activity_flag | 0.00068 | 0.00066 | 17682703738.8 | ok |
| fastmob-polars | generate_locations | 0.00365 | 0.00348 | 3337111042.3 | ok |
| fastmob-polars | generate_triplegs | 1.69774 | 1.69188 | 6857156.5 | ok |
| fastmob-polars | generate_trips | 0.02090 | 0.01726 | 672107099.1 | ok |
| fastmob-polars | generate_tours | 0.00749 | 0.00638 | 1818232710.3 | ok |
| trackintel | generate_staypoints | 149.76376 | 149.76376 | 77465.3 | ok |
| trackintel | create_activity_flag | 0.00030 | 0.00030 | 38360288583.4 | ok |
| trackintel | generate_locations | 0.19813 | 0.19813 | 58555445.6 | ok |
| trackintel | generate_triplegs | 101.25002 | 101.25002 | 114582.6 | ok |
| trackintel | generate_trips | 3.43461 | 3.43461 | 3377819.2 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: full (24,876,978 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 1.13110 | 1.11982 | 22215207.6 | ok |
| fastmob-pandas | create_activity_flag | 0.00287 | 0.00260 | 9578302123.4 | ok |
| fastmob-pandas | generate_locations | 0.01096 | 0.01066 | 2332696358.2 | ok |
| fastmob-pandas | generate_triplegs | 14.03007 | 12.14466 | 2048388.7 | ok |
| fastmob-pandas | generate_trips | 0.02193 | 0.02186 | 1137955807.1 | ok |
| fastmob-pandas | generate_tours | 0.01390 | 0.01383 | 1798599803.4 | ok |
| fastmob-polars | generate_staypoints | 0.86019 | 0.72415 | 34353472.9 | ok |
| fastmob-polars | create_activity_flag | 0.00063 | 0.00054 | 45706229352.6 | ok |
| fastmob-polars | generate_locations | 0.00353 | 0.00340 | 7321098289.6 | ok |
| fastmob-polars | generate_triplegs | 4.14316 | 4.08689 | 6087020.6 | ok |
| fastmob-polars | generate_trips | 0.02687 | 0.02638 | 942964106.2 | ok |
| fastmob-polars | generate_tours | 0.00920 | 0.00890 | 2794414042.2 | ok |
| trackintel | generate_staypoints | 316.46855 | 316.46855 | 78608.1 | ok |
| trackintel | create_activity_flag | 0.00028 | 0.00028 | 87686629199.7 | ok |
| trackintel | generate_locations | 0.38432 | 0.38432 | 64729298.4 | ok |
| trackintel | generate_triplegs | 205.37955 | 205.37955 | 121126.8 | ok |
| trackintel | generate_trips | 7.66050 | 7.66050 | 3247435.9 | ok |
| trackintel | generate_tours | — | — | — | error |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `jump_lengths`.
- `rows_per_second` is `n_positionfixes / minimum_seconds` for every stage, even though later stages (triplegs/trips/tours) operate on much smaller per-stage tables than the raw positionfixes count -- this is deliberately the *pipeline's* throughput relative to its original input size, not each stage's own table size, so stages are comparable to each other on one consistent axis.
- A `—` rows/sec or blank row means that stage was skipped or errored for that library/tier -- see the `reason`/`status` column (or `results/trajectory_hierarchy_benchmark.csv`) for why.
