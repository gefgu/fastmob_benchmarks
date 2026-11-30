# Coverage matrix

What each suite measures, which runner owns it, which libraries it compares, and what it needs. Derived from the
code on this branch (runner `--help`, spec tables, `scripts/data_manifest.json`, `scripts/run_campaign.sh`).
The protocol is in [METHODOLOGY.md](../METHODOLOGY.md); the library list in [related-work.md](related-work.md).

Orders: "Indexed" = genuinely unsorted input, "Presorted" = sorted input plus the presorted kwarg for fastmob
(METHODOLOGY.md, section 2). `--order raw` is Indexed, `--order sorted` is Presorted. Data tiers refer to
`scripts/fetch_data.sh --quick` (Brightkite) and `--full` (adds GeoLife and derived tiers). Every runner is invoked as
`python benchmarks/<suite>/run_table_benchmarks.py` unless stated otherwise.

## 1. Suites

| Suite | Measures | Runner | Compared libraries | Orders | Data |
|---|---|---|---|---|---|
| `preprocessing` | 25 operations: filter, compress, stay_locations, cluster, simplify (5), outliers (4), segmentation (6), interpolate_linear, smooth_kalman, distances (DTW, Frechet, Hausdorff, LCSS) | `benchmarks/preprocessing/run_table_benchmarks.py` | fastmob (pandas, polars), skmob, MovingPandas, PTRAIL (per operation, see `comparison_libraries()`) | both (`--order both`) | GeoLife sorted/unsorted (full tier) |
| `measures` | 37 individual (28) and collective (9) measures (radius of gyration, entropies, home/work location, jump lengths, OD matrix, ...); writes the comparable, fastmob-only and jump-length tables | `benchmarks/measures/run_table_benchmarks.py` | fastmob, skmob, HuMobi, MovingPandas, PTRAIL, trackintel, Tracktable, TransBigData, PyMove (per measure) | `--order raw` / `--order sorted` | Brightkite sorted/unsorted 4M (quick tier) |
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

`jump_lengths/` still holds the superseded per-library scripts and `run_hyperfine.sh`, which exits with a
retirement message. Their output is not comparable with the current protocol.

## 2. Optional extras and CI

| Piece | Status |
|---|---|
| MoveTK C++ suites | optional, not exercised by CI; needs `scripts/setup_movetk.sh` and each `build.sh` |
| `sparkmobility` | optional, not exercised by CI; Java 11 and a pinned GitHub checkout; skips cases when the toolchain is absent |
| `network` OSRM / stplanr rows | optional, not exercised by CI; Docker, R, user-supplied OSM extracts |
| YJMob100K-based suites | optional; dataset downloaded and converted manually |
| `radius_of_gyration_30gb` | optional, not exercised by CI; the input builder `make_input.py` is unit-tested on a tiny file |

What the unit tests cover (`tests/` and `benchmarks/tests/`, synthetic data only, no benchmark runs; run them with
`bash scripts/reproduce.sh test`; the CI workflow in `.github/workflows/` runs a subset):
the shared protocol (`test_common_protocol.py`, `test_common_fmt_output.py`), the data manifest and path tooling
(`test_datasets_manifest.py`, `test_datasets_followups.py`), one-iteration smoke runs of `motifs`, `evaluation`,
`privacy`, `preprocessing`, `measures`, `mobility_laws`, `social_recast` and `generative_models` tables/children
(`test_motifs_evaluation_runners.py`, `test_speed_privacy_suite.py`, `test_ws3b_runners.py`), the SparkMobility
toolchain-skip logic (`test_extras_sparkmobility.py`), the 30 GB input builder (`test_extras_radius_input.py`),
and plotting (`benchmarks/test_plot_benchmarks.py`). `network`, the MoveTK drivers, `trajectory_hierarchy`
(plotting test only), `next_location` and `stvd_emd` have no automated run test.

## 3. Campaign driver

`scripts/run_campaign.sh --suites LIST` runs suites one after another, one runner at a time. Known suite names:
`preprocessing,measures,mobility_laws,motifs,generative_models,privacy,evaluation,social_recast,network,next_location,trajectory_hierarchy,sparkmobility,movetk`.
The default is `preprocessing,measures`. `stvd_emd` and `radius_of_gyration_30gb` are run by hand.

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
