# benchmarks/

One directory per suite, plus shared code. The protocol is [../METHODOLOGY.md](../METHODOLOGY.md); the suite-by-suite
table (libraries, orders, data, CI coverage) is [../docs/coverage_matrix.md](../docs/coverage_matrix.md). Results are
written by the runners to `benchmarks/<suite>/results/<host label>/` and are git-ignored.

| Directory | Suite |
|---|---|
| [`_common/`](_common/) | Shared protocol code: `measure`, `runner`, `metadata`, `env`, `datasets`, `process_bench`, C++ probe header |
| [`environments/`](environments/) | Exact pins per comparison library; Spark recipe in [`sparkmobility.README.md`](environments/sparkmobility.README.md) |
| [`preprocessing/`](preprocessing/) | 25 preprocessing operations, fastmob vs skmob / MovingPandas / PTRAIL |
| [`measures/`](measures/) | 37 individual and collective measures across up to nine libraries |
| [`mobility_laws/`](mobility_laws/), [`motifs/`](motifs/), [`social_recast/`](social_recast/) | fastmob-only suites on YJMob100K |
| [`evaluation/`](evaluation/) | Evaluation metrics, fastmob vs skmob (synthetic) |
| [`generative_models/`](generative_models/) | Mobility models, fastmob vs HuMobi / skmob (synthetic) |
| [`privacy/`](privacy/) | Privacy attacks, fastmob vs skmob |
| [`network/`](network/) | Road-network operations; optional OSRM/stplanr ([README](network/README.md)) |
| [`trajectory_hierarchy/`](trajectory_hierarchy/), [`next_location/`](next_location/) | Staged pipelines vs trackintel / HuMobi ([README](trajectory_hierarchy/README.md), [README](next_location/README.md)) |
| [`jump_lengths/`](jump_lengths/) | MoveTK jump lengths under `movetk_cpp/`; see [README](jump_lengths/README.md) |
| [`outliers/`](outliers/), [`simplify/`](simplify/) | MoveTK C++ drivers only (`movetk_cpp/`) |
| [`sparkmobility/`](sparkmobility/) | fastmob vs SparkMobility on GeoLife (optional) |
| [`radius_of_gyration_30gb/`](radius_of_gyration_30gb/) | Out-of-core radius of gyration, fastmob vs PySpark (optional; [README](radius_of_gyration_30gb/README.md)) |
| [`stvd_emd/`](stvd_emd/) | STVD / EMD before-after regression script |
| [`tests/`](tests/) | Unit and smoke tests on synthetic data |

Figures: `plot_benchmarks.py` (conventions in [../docs/plots.md](../docs/plots.md)).
Entry point for the whole pipeline: `bash ../scripts/reproduce.sh` (see the top-level [README](../README.md)).
Optional suites (MoveTK, Spark, network, YJMob-based, 30 GB) are not exercised by CI.
