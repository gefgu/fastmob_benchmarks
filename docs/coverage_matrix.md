# Coverage matrix

What each suite measures, which runner owns it, which libraries it compares, and what it needs. Derived from the
code on this branch using runner options, spec tables, the data manifest and the frozen Wave 1 plan.
The protocol is in [METHODOLOGY.md](../METHODOLOGY.md); the library list in [related-work.md](related-work.md).

Wave 1 pairs materialized Indexed and Presorted inputs at each user rung. `--order raw` selects Indexed and
`--order sorted` selects Presorted. Eligible fastmob preprocessing functions receive the sorted flag.
Standalone data tiers come from `scripts/fetch_data.sh --quick` or `--full`.

## 1. Suites

| Suite | Measures | Runner | Compared libraries | Orders | Data |
|---|---|---|---|---|---|
| `preprocessing` | 25 operations: filter, compress, stay_locations, cluster, simplify (5), outliers (4), segmentation (6), interpolate_linear, smooth_kalman, distances (DTW, Frechet, Hausdorff, LCSS) | `benchmarks/preprocessing/run_table_benchmarks.py` | fastmob (pandas, polars), skmob, MovingPandas, PTRAIL (per operation, see `comparison_libraries()`) | `--order both`, fixed pair for distances | Wave 1 GeoLife rungs g5, g20, g60, g182 |
| `measures` | 37 individual (28) and collective (9) measures (radius of gyration, entropies, home/work location, jump lengths, OD matrix, ...); writes the comparable, fastmob-only and jump-length tables | `benchmarks/measures/run_table_benchmarks.py` | fastmob, skmob, HuMobi, MovingPandas, PTRAIL, trackintel, Tracktable, TransBigData (per measure) | `--order both` | Wave 1 Brightkite rungs b1412, b5649, b16947, b51406 |
| `mobility_laws` | `daily_lognormal`, `truncated_powerlaw`, `visitation_law` fits | `benchmarks/mobility_laws/run_table_benchmarks.py` | fastmob only (pandas, polars) | none | YJMob100K (manual) |
| `motifs` | Daily motif creation | `benchmarks/motifs/run_table_benchmarks.py` | fastmob only | none | YJMob100K (manual) by default; `--motif-dataset brightkite` |
| `social_recast` | RECAST social-relationship classification | `benchmarks/social_recast/run_recast_benchmark.py` | fastmob only (pandas, polars) | none | YJMob100K (manual) |
| `evaluation` | 9 evaluation metrics (CPC variants, R2, RMSE, NRMSE, information gain, KL, max error) | `benchmarks/evaluation/run_table_benchmarks.py` | fastmob, skmob | none | synthetic, seeded |
| `generative_models` | Next-location, Gravity, Radiation, EPR family, GeoSim, STS-EPR | `benchmarks/generative_models/run_table_benchmarks.py` | fastmob vs HuMobi (next-location) and skmob (spatial models) | none | synthetic, seeded |
| `privacy` | Privacy attacks | `benchmarks/privacy/run_table_benchmarks.py` (engine `speed_suite.py`) | fastmob, skmob | both | built-in 23-row toy repeated, or `--data-path` |
| `network` | Road-network build, snap, distances, routes, OD lines | `benchmarks/network/run_table_benchmarks.py` | fastmob; TransBigData; stplanr/OSRM (optional) | none | GeoLife (full tier), Overture Maps (live), OSM extracts you cut (optional) |
| `sparkmobility` | 12 stay/OD/model computations on GeoLife | `benchmarks/sparkmobility/run_table_benchmarks.py` (`run_all.sh`) | fastmob vs SparkMobility | `--orders raw sorted` | GeoLife parquet from `prepare_geolife.py` |
| `trajectory_hierarchy` | positionfixes to staypoints, triplegs, trips, tours (per stage) | `benchmarks/trajectory_hierarchy/run_suite.sh` | fastmob, trackintel | none | GeoLife tiers (full tier) |
| `next_location` | Order-k Markov next-location fit/predict (per stage) | `benchmarks/next_location/run_suite.sh` | fastmob, HuMobi | none | Brightkite user tiers (full tier); YJMob tiers optional |
| `jump_lengths` (Python libraries) | jump lengths | measured by `measures --names jump_lengths` | see `measures` | see `measures` | Brightkite |
| `*/movetk_cpp` | MoveTK C++ drivers: `outliers`, `simplify`, `preprocessing`, `jump_lengths` | `benchmarks/<name>/movetk_cpp/run_benchmarks.py` | MoveTK vs fastmob rows of the Python suites | none | MoveTK inputs from each driver's `prepare_data.py` (`jump_lengths` uses `benchmarks/jump_lengths/prepare_data.py`; full tier, outliers also quick tier) |
| `stvd_emd` | `build_stvd` and `stvd_emd` before/after regression | `benchmarks/stvd_emd/run_yjmob_benchmark.py` | fastmob only (two builds) | none | YJMob100K (manual) |
| `radius_of_gyration_30gb` | Out-of-core radius of gyration, about 30 GB | scripts in `benchmarks/radius_of_gyration_30gb/` | fastmob (eager, lazy) vs PySpark | none | synthetic scale-up of GeoLife |

`jump_lengths/` keeps only `prepare_data.py` and the MoveTK extra; the retired hyperfine sweep is at tag
`pre-protocol-archive`.

## 2. Optional extras and CI

| Piece | Status |
|---|---|
| MoveTK C++ suites | optional, not exercised by CI; needs `scripts/setup_movetk.sh` and each `build.sh` |
| `sparkmobility` | optional, not exercised by CI; Java 11 and a pinned GitHub checkout; skips cases when the toolchain is absent |
| `network` OSRM / stplanr rows | optional, not exercised by CI; Docker, R, user-supplied OSM extracts |
| YJMob100K-based suites | optional; dataset downloaded and converted manually |
| `radius_of_gyration_30gb` | optional, not exercised by CI; the input builder `make_input.py` is unit-tested on a tiny file |

The test suite uses synthetic inputs and stubbed measurement children, clocks and RSS readings.
Coverage includes Wave 1 checkpoint identity, resume, ordering, ladder generation, V0 normalization,
host policy, pin validation, exports, and the standalone runners' orchestration. The optional native and
external toolchains require separate end-to-end validation.

## 3. Campaign driver

`scripts/campaign.py` runs only the Wave 1 stages in the frozen plan. Preprocessing and measures accept
`--phase speed|memory|all`, `--rungs`, `--ladder`, `--order both` and `--list-cases`. Speed and each memory
mode have separate children with a 1,800-second limit. The campaign uses five timed iterations.

| Stage | Coverage |
|---|---|
| G0 | Wave 1 operation set at g/b smoke and 1M probe rungs in `results_smoke/` |
| V0 | Both backends and orders for tier 1 at gcheck10k and bcheck10k |
| A1, A2 | The 6 tier-1 and 19 tier-2 preprocessing operations, including four fixed-pair distances |
| B1, B2 | The 15 tier-1 and 22 tier-2 measures |

SparkMobility supports paired orders and phase selection as a standalone runner. Its case and staging children
default to 1,800 seconds. The standalone mobility-laws, motifs, social-recast and evaluation runners use the same
child limit. The MoveTK drivers, network cases and trajectory-hierarchy and next-location shell jobs use 1,800
seconds. The generative wrapper uses 1,800-second limits for its invocations. Privacy, STVD EMD and the 30 GB
runner retain their standalone interfaces.

`scripts/run_campaign.sh --suites LIST` remains the legacy sequential wrapper. The Wave 2 staged-suite
port and backend probe are outside Wave 1.

## 4. Removed capabilities

The following existed in earlier versions of this repository and were removed with the pre-protocol results because
they did not follow the protocol, depended on files that are not redistributable, or duplicated a current suite. All
are reachable at the git tag `pre-protocol-archive`.

- `interpolate_at` (trajectory interpolation at given times): no per-suite runner.
- dask and duckdb `jump_lengths` backends.
- Common part of commuters (CPC) profiling on real YJMob100K data. The `evaluation` suite is synthetic-only.
- YJMob100K 100M-row scale-out scripts for the individual, collective, preprocessing, network and fitting engines
  (`mobility_laws`, `motifs` and `social_recast` keep their own size ladders).
- H3 tessellation versus the Rust implementation.
- Nearest-candidate search (scikit-learn versus Rust).
- POI / event integration.
- Profile-classification k-means.
- Density-EPR profiling workload.
- Network routes / OD-flow benchmark on a synthetic grid.
- Social-recast parallel-speed and full-YJMob100K-parquet variants (the current `social_recast` suite remains).
- Markov-diary sweeps over number of agents and diary length (`markov_diary` itself remains in `generative_models`).
- Model statistical-baseline and parity (correctness) checks; speed of the models remains in `generative_models`.
- The shell pipelines of the old per-host campaign drivers and the memray/samply/scalene profiling scripts.
