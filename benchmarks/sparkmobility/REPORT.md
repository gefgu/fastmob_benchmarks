# sparkmobility vs fastmob on full GeoLife

## Summary
- Dataset: full GeoLife, 24,876,978 GPS points, 182 users. Host: Intel Xeon Silver 4316, 40 cores, 251 GB RAM, Python 3.12.
- Every benchmarkable sparkmobility function was run against its fastmob counterpart. 11 comparisons ran in both input orders (22 sparkmobility cases). `TimeGeo` was skipped.
- **fastmob is faster in all 22 cases, with the same ranking in raw and sorted order.**
  - Stay detection: 12–29x faster.
  - Aggregations (OD, stay count, summaries, user selection): 16–620x faster.
  - Gravity and EPR models: 510–2,150x faster.
- **fastmob also uses less memory in most cases.** The exception is polars stay detection (2.4–3.2 GB vs 0.3–1 GB for pandas), which is still about 10x below sparkmobility's 29–43 GB.
- sparkmobility does not win any case on time. Gravity and EPR are the only cases where its memory is close to fastmob's.
- The comparison is not like-for-like in several places. See "Caveats" before quoting the speedups.

## Setup
| Item | Value |
|---|---|
| sparkmobility | GitHub main, commit 7931197, Scala JAR v1.0.0, Spark 3.5.5 local[40], 128 GB driver memory, Java 11 |
| fastmob | pandas and polars backends, polars using all cores |
| Timing | 1 untimed warm-up and 3 timed iterations. **Average** seconds is reported. |
| Memory | Peak RSS of the process tree (psutil, 50 ms sampling) minus a load-only baseline. Plain `/usr/bin/time` misses Spark's JVM child process. |
| Orders | **raw**: rows shuffled (`random_state=42`). **sorted**: sorted by (user, time), and fastmob is given `presorted=True` where supported. Both libraries read the same on-disk file for each order. |
| Timeout | 10,800 s per case. None were hit. |
| Run | `run_all.sh --size -1 --iterations 3 --orders raw sorted`, one case at a time, no other benchmark running. |

### Aligned parameters
- Stay: 5 min, 0.3 km, H3 resolution 8.
- Cluster stay: 20 m radius.
- Home/work OD: H3 resolution 7.
- Time zone: Asia/Shanghai. Date window: 1990–2030.
- Models: top 2,000 H3 cells, 1,000 agents, 30 simulated days.

## Function coverage
| sparkmobility function | fastmob counterpart | Result |
|---|---|---|
| `GridStayDetection` (no home/work) | `stay_locations` | compared |
| `GridStayDetection` + home/work | `stay_locations` + `home_location`/`work_location` | compared |
| `ClusterStayDetection` | `stay_locations` + `cluster` + home/work | compared |
| `UserSelection.filter_users` | `number_of_visits` + per-user span filter (composition) | compared |
| `get_home_work_od_matrix` | home/work + `latlng_to_h3` + `od_matrix` (composition) | compared |
| `get_od_matrix` | `trajectory_to_od` + `od_matrix` | compared |
| `load_od_flow` | `trajectory_to_od` + `od_matrix` | compared |
| `load_stay_count` | `latlng_to_h3` + `visits_per_location` | compared |
| `summarize` | `waiting_times` + `number_of_locations` (composition) | compared |
| `Gravity` fit and generate | `models.Gravity` | compared |
| `EPR` fit and generate | `models.EPR.generate` (fastmob has no `fit`) | compared |
| `TimeGeo` | none | **skipped**: the native `module_2_3_1` binary would not build (Arrow/Parquet/H3 C++ libraries missing), and fastmob has no analogue |
| plotting, `tesselate_county`, `obtain_population_data` | none | feature-only, not benchmarked |

Not every comparison matches closely. The compositions above are my own mapping, and the full definitions are in `run_table_benchmarks.py`.

## Results (average seconds / peak memory MB)

### Raw (shuffled) order
| Case | sparkmobility | fastmob pandas | fastmob polars | Speedup pandas / polars |
|---|---|---|---|---|
| `stay_grid` | 36.17 / 34,254 | 3.12 / 942 | 1.72 / 3,242 | 11.6x / 21.0x |
| `stay_grid_home_work` | 40.56 / 35,740 | 3.12 / 1,001 | 1.78 / 3,174 | 13.0x / 22.8x |
| `stay_cluster_home_work` | 45.63 / 39,246 | 3.64 / 562 | 2.00 / 3,231 | 12.5x / 22.8x |
| `user_selection` | 2.566 / 16,054 | 0.0115 / 20 | 0.0041 / 123 | 224x / 624x |
| `home_work_od` | 0.578 / 2,084 | 0.0367 / 26 | 0.0158 / 101 | 15.7x / 36.6x |
| `od_matrix` | 4.263 / 6,300 | 0.0555 / 27 | 0.0196 / 114 | 77x / 218x |
| `od_flow` | 1.860 / 3,442 | 0.0635 / 29 | 0.0195 / 116 | 29x / 95x |
| `stay_count` | 2.340 / 4,355 | 0.0113 / 21 | 0.0048 / 86 | 207x / 490x |
| `summarize` | 1.720 / 3,575 | 0.0161 / 18 | 0.0049 / 115 | 107x / 351x |
| `gravity` | 213.2 / 1,395 | 0.387 / 432 | 0.373 / 360 | 551x / 572x |
| `epr` | 186.7 / 296 | 0.242 / 161 | 0.0866 / 150 | 771x / 2,156x |

### Sorted order
| Case | sparkmobility | fastmob pandas | fastmob polars | Speedup pandas / polars |
|---|---|---|---|---|
| `stay_grid` | 31.75 / 31,061 | 2.50 / 341 | 1.14 / 2,370 | 12.7x / 28.0x |
| `stay_grid_home_work` | 33.41 / 29,462 | 2.41 / 478 | 1.15 / 2,353 | 13.8x / 29.0x |
| `stay_cluster_home_work` | 47.99 / 43,354 | 2.62 / 273 | 1.79 / 2,516 | 18.3x / 26.8x |
| `user_selection` | 2.414 / 12,388 | 0.0108 / 19 | 0.0039 / 123 | 224x / 621x |
| `home_work_od` | 0.579 / 2,100 | 0.0331 / 23 | 0.0125 / 99 | 17.5x / 46.4x |
| `od_matrix` | 4.318 / 5,275 | 0.0445 / 27 | 0.0131 / 99 | 97x / 330x |
| `od_flow` | 1.816 / 3,249 | 0.0310 / 25 | 0.0119 / 98 | 59x / 153x |
| `stay_count` | 2.294 / 3,720 | 0.0114 / 18 | 0.0043 / 87 | 200x / 527x |
| `summarize` | 1.674 / 3,528 | 0.0156 / 18 | 0.0056 / 115 | 107x / 297x |
| `gravity` | 213.6 / 1,395 | 0.420 / 432 | 0.383 / 363 | 509x / 558x |
| `epr` | 187.9 / 296 | 0.241 / 159 | 0.0933 / 150 | 780x / 2,013x |

The speedup is sparkmobility time divided by fastmob time.

### Effect of input order
- **fastmob:** sorted input helps stay detection (pandas 3.12 → 2.50 s, polars 1.72 → 1.14 s on `stay_grid`) and the OD cases (about 1.1–2x). The other cases are unchanged.
- **sparkmobility:** order barely matters. The only visible gain is stay detection, about 5–18% faster on sorted input. `stay_cluster_home_work` is about 5% slower.

### Data loading (fastmob only)
The fastmob timings above start from data already in memory. Loading the full CSV takes this long (5 runs, average):

| Order | pandas | polars |
|---|---|---|
| Sorted | 20.4 s | 5.52 s |
| Raw | 21.4 s | 5.47 s |

Adding the load time to `stay_grid` gives about 7.3 s for polars and 23.5 s for pandas, against 36 s for sparkmobility (raw order).

sparkmobility's stay-detection time includes reading parquet and writing results. I did not time its load separately. The pandas speedup is much smaller once load time is included, but fastmob is still faster.

## Memory
- Stay detection: sparkmobility peaks at 29–43 GB. fastmob pandas uses 0.3–1 GB and polars 2.4–3.2 GB, so polars trades memory for speed.
- Aggregation cases: sparkmobility uses 2–16 GB (`user_selection` is the largest at 12–16 GB). fastmob uses under 130 MB, because it works on the small staged stay-point frames.
- Gravity: 1.4 GB (sparkmobility) vs 0.36–0.43 GB.
- EPR: 296 MB (sparkmobility) vs 150–160 MB.

## Correctness cross-check
I did not run a full untimed cross-check, only compared output row counts from the checkpoints. The outputs are not equivalent, so the speedups do not measure identical work.

| Case | sparkmobility rows | fastmob rows | Note |
|---|---|---|---|
| `stay_grid` | 283,168 | 67,456 | different stay-detection algorithms; sparkmobility emits about 4.2x more stays |
| `stay_cluster_home_work` | 15,100 | 64,687 | the other direction: sparkmobility returns far fewer |
| `home_work_od` | 104 | 149 | OD pairs found |
| `od_matrix` / `od_flow` | 365,559 / 99,287 | 21,854 | different output definitions; I did not investigate why |
| `stay_count` | 58,707 | 6,152 | different output definitions |
| `summarize` | 376 | 182 | fastmob's is one row per user; sparkmobility's has several distribution tables |
| `gravity` | 3,998,000 | 3,998,000 | same |
| `epr` | 469,931 | 470,732 | close; random generators |

On the earlier 5-user subset the stay counts were 14,530 (sparkmobility) vs 6,772 (fastmob). I have not verified home/work agreement or per-user stay counts on the full data.

## sparkmobility problems encountered
- The TestPyPI release (1.0.1) is an old layout without `ClusterStayDetection`. I used GitHub main.
- The package's JAR download failed with "Connection reset by peer", so I fetched it with curl.
- The default time window (2020–2030) silently yields 0 stays on GeoLife. I set 1990–2030.
- Invalid coordinates (latitude up to 400) are dropped by sparkmobility's bounding box, while fastmob keeps them.
- Gravity needs a `distance` column in km, and EPR needs hex-string H3 IDs. Neither is documented as far as I found.
- `sparkmobility.models` is not a regular package, so imports must name the submodule.
- The native TimeGeo binary does not build without Arrow, Parquet and H3 C++ libraries.

## Caveats
1. **Different algorithms.** The two libraries detect stays differently, so equal parameters do not give equal outputs. Speedups above are time ratios, not same-work ratios.
2. **Timed regions differ.** Spark's includes parquet read and write. fastmob's starts from in-memory frames (see the load-time section).
3. **Several fastmob entries are compositions of its API** (`user_selection`, `home_work_od`, `summarize`). A dedicated function could be faster or slower.
4. **Gravity and EPR:** sparkmobility does a fit and a generate. fastmob's EPR only generates, because it has no `fit`. This favours fastmob.
5. **Spark local mode on one host.** This does not test Spark's distributed scaling, which is where it is meant to be used.
6. **Xeon only.** Ryzen and Core i7 were not run.
7. **Background load.** The host had roughly 3–4 cores busy with unrelated daemons during the run.
8. **Memory is a peak-RSS delta against a load-only baseline.** The Spark JVM and the Python process are measured differently from fastmob's single process.

## Files
- Harness: `benchmarks/sparkmobility/run_table_benchmarks.py`; data prep: `prepare_geolife.py`; driver: `run_all.sh`.
- Results: `results/py312_intel_xeon_silver_4316_40c/` (checkpoints, JSON, `tables/sparkmobility_comparison.{csv,tex}`).
- Load times: `results/fastmob_load_times.json`. Run log: `results/full_run.log`.
