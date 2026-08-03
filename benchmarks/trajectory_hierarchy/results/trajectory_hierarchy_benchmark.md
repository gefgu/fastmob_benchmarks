# trajectory_hierarchy Benchmark: trackintel vs. fastmob (nightly)

Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours (+ Locations), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section for why this differs from `benchmarks/jump_lengths`). Dataset: real GeoLife GPS traces, tiered by complete user count (not row count -- see README.md's "Sizing" section), from 5 users (~1.46M rows) up to the full 182-user dataset (~24.9M rows).

**Read the README's "Findings" section before comparing triplegs/trips/tours numbers across libraries** -- fastmob nightly's `generate_triplegs` does not yet implement gap-based splitting (its own docstring marks `gap_threshold_min` "reserved for future" work), so its tripleg/trip counts are **not directly comparable** to trackintel's on a real dataset with tracking gaps like GeoLife. Staypoints/Locations counts, by contrast, matched closely in testing (see README).

## Tier: n5 (1,455,317 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.15147 | 0.13538 | 10749888.9 | ok |
| fastmob-pandas | create_activity_flag | 0.00435 | 0.00432 | 336941799.3 | ok |
| fastmob-pandas | generate_locations | 0.02147 | 0.02115 | 68810690.3 | ok |
| fastmob-pandas | generate_triplegs | 0.59081 | 0.57945 | 2511563.9 | ok |
| fastmob-pandas | generate_trips | 0.01353 | 0.01311 | 110999679.6 | ok |
| fastmob-pandas | generate_tours | 0.01590 | 0.01581 | 92030735.9 | ok |
| fastmob-polars | generate_staypoints | 0.14741 | 0.12098 | 12028979.5 | ok |
| fastmob-polars | create_activity_flag | 0.00305 | 0.00299 | 487368681.7 | ok |
| fastmob-polars | generate_locations | 0.02122 | 0.01603 | 90778970.8 | ok |
| fastmob-polars | generate_triplegs | 0.47812 | 0.46843 | 3106780.2 | ok |
| fastmob-polars | generate_trips | 0.01389 | 0.01348 | 107937156.0 | ok |
| fastmob-polars | generate_tours | 0.01180 | 0.01112 | 130852204.0 | ok |
| trackintel | generate_staypoints | 17.68442 | 17.53261 | 83006.3 | ok |
| trackintel | create_activity_flag | 0.00028 | 0.00023 | 6302395026.6 | ok |
| trackintel | generate_locations | 0.03850 | 0.03757 | 38733319.9 | ok |
| trackintel | generate_triplegs | 13.27425 | 13.16521 | 110542.7 | ok |
| trackintel | generate_trips | 0.87178 | 0.86710 | 1678375.5 | ok |
| trackintel | generate_tours | 0.37137 | 0.36514 | 3985687.1 | ok |

## Tier: n20 (4,997,092 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.41239 | 0.36677 | 13624737.2 | ok |
| fastmob-pandas | create_activity_flag | 0.00317 | 0.00312 | 1600641940.5 | ok |
| fastmob-pandas | generate_locations | 0.04490 | 0.03389 | 147446236.4 | ok |
| fastmob-pandas | generate_triplegs | 2.73587 | 2.42869 | 2057528.6 | ok |
| fastmob-pandas | generate_trips | 0.01399 | 0.01334 | 374448696.6 | ok |
| fastmob-pandas | generate_tours | 0.01611 | 0.01572 | 317790582.3 | ok |
| fastmob-polars | generate_staypoints | 0.28620 | 0.27121 | 18425467.2 | ok |
| fastmob-polars | create_activity_flag | 0.00080 | 0.00076 | 6601753461.3 | ok |
| fastmob-polars | generate_locations | 0.03111 | 0.02800 | 178473799.0 | ok |
| fastmob-polars | generate_triplegs | 1.37350 | 1.28777 | 3880427.5 | ok |
| fastmob-polars | generate_trips | 0.01499 | 0.01469 | 340180522.8 | ok |
| fastmob-polars | generate_tours | 0.01148 | 0.01026 | 486892482.1 | ok |
| trackintel | generate_staypoints | 67.47613 | 67.35855 | 74186.5 | ok |
| trackintel | create_activity_flag | 0.00026 | 0.00021 | 23829709172.9 | ok |
| trackintel | generate_locations | 0.07879 | 0.07691 | 64974096.4 | ok |
| trackintel | generate_triplegs | 48.75018 | 48.45245 | 103133.9 | ok |
| trackintel | generate_trips | 1.71057 | 1.68044 | 2973687.5 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: n60 (11,601,490 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 0.67640 | 0.63073 | 18393743.1 | ok |
| fastmob-pandas | create_activity_flag | 0.00311 | 0.00309 | 3760232391.7 | ok |
| fastmob-pandas | generate_locations | 0.08194 | 0.07010 | 165502539.3 | ok |
| fastmob-pandas | generate_triplegs | 5.73829 | 5.67582 | 2044018.9 | ok |
| fastmob-pandas | generate_trips | 0.01732 | 0.01685 | 688320948.4 | ok |
| fastmob-pandas | generate_tours | 0.01722 | 0.01690 | 686551380.9 | ok |
| fastmob-polars | generate_staypoints | 0.52074 | 0.50766 | 22852721.1 | ok |
| fastmob-polars | create_activity_flag | 0.00129 | 0.00089 | 13053730202.5 | ok |
| fastmob-polars | generate_locations | 0.09508 | 0.09250 | 125421785.0 | ok |
| fastmob-polars | generate_triplegs | 2.67022 | 2.59606 | 4468886.0 | ok |
| fastmob-polars | generate_trips | 0.02752 | 0.02696 | 430333966.6 | ok |
| fastmob-polars | generate_tours | 0.01678 | 0.01647 | 704548617.3 | ok |
| trackintel | generate_staypoints | 142.72337 | 142.72337 | 81286.6 | ok |
| trackintel | create_activity_flag | 0.00035 | 0.00035 | 33410008069.5 | ok |
| trackintel | generate_locations | 0.18439 | 0.18439 | 62919042.6 | ok |
| trackintel | generate_triplegs | 109.47105 | 109.47105 | 105977.7 | ok |
| trackintel | generate_trips | 3.54452 | 3.54452 | 3273082.4 | ok |
| trackintel | generate_tours | — | — | — | error |

## Tier: full (24,876,978 positionfixes)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | generate_staypoints | 1.30545 | 1.22527 | 20303314.0 | ok |
| fastmob-pandas | create_activity_flag | 0.00331 | 0.00328 | 7583827432.4 | ok |
| fastmob-pandas | generate_locations | 0.14780 | 0.14710 | 169114733.1 | ok |
| fastmob-pandas | generate_triplegs | 12.35507 | 11.88505 | 2093132.1 | ok |
| fastmob-pandas | generate_trips | 0.02087 | 0.02047 | 1215483998.3 | ok |
| fastmob-pandas | generate_tours | 0.01794 | 0.01775 | 1401774267.6 | ok |
| fastmob-polars | generate_staypoints | 1.07716 | 1.00993 | 24632376.3 | ok |
| fastmob-polars | create_activity_flag | 0.00216 | 0.00178 | 14018666870.6 | ok |
| fastmob-polars | generate_locations | 0.20526 | 0.20280 | 122669308.7 | ok |
| fastmob-polars | generate_triplegs | 5.35920 | 5.26250 | 4727220.4 | ok |
| fastmob-polars | generate_trips | 0.04213 | 0.04163 | 597589227.3 | ok |
| fastmob-polars | generate_tours | 0.02202 | 0.02195 | 1133446767.3 | ok |
| trackintel | generate_staypoints | 329.64043 | 329.64043 | 75467.0 | ok |
| trackintel | create_activity_flag | 0.00037 | 0.00037 | 67247258667.2 | ok |
| trackintel | generate_locations | 0.40962 | 0.40962 | 60732215.4 | ok |
| trackintel | generate_triplegs | 233.81690 | 233.81690 | 106395.1 | ok |
| trackintel | generate_trips | 7.65768 | 7.65768 | 3248632.1 | ok |
| trackintel | generate_tours | — | — | — | error |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `jump_lengths`.
- `rows_per_second` is `n_positionfixes / minimum_seconds` for every stage, even though later stages (triplegs/trips/tours) operate on much smaller per-stage tables than the raw positionfixes count -- this is deliberately the *pipeline's* throughput relative to its original input size, not each stage's own table size, so stages are comparable to each other on one consistent axis.
- A `—` rows/sec or blank row means that stage was skipped or errored for that library/tier -- see the `reason`/`status` column (or `results/trajectory_hierarchy_benchmark.csv`) for why.
