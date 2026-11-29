# Coverage matrix

What each part of the repository benchmarks, which harness owns it, and what is still outside the
[methodology](../METHODOLOGY.md). Built 2026-11-29 from the code in this repo (operation names extracted from the
spec tables; dependencies from imports). "Legacy engine" = a module merged from fastmob's old `benchmarks/` that a
live suite still imports.

## 1. Operation coverage: legacy suites vs per-suite runners

| Legacy module | Ops | Covered by | Verdict |
|---|---|---|---|
| `individual/speed_suite.py` | 24 | `measures` runner (37 ops: all 24 plus `work_location`, `compute_profiles`, `exploration_profiling`, `intermittance_and_degree_of_return`) | Superseded. **Kept in place**: imported by `motifs` and `individual_yjmob_large_scale.py` |
| `collective/speed_suite.py` | 9 | `measures` runner (all 9) | Superseded. Kept: imported by `collective_yjmob_large_scale.py` |
| `preprocessing/speed_suite.py` | 19 | `preprocessing` runner (25 ops: all 19 plus 6) | Superseded. Kept: imported by `preprocessing_yjmob_large_scale.py` |
| `trajectory/speed_suite.py` | interpolate, interpolate_at, smooth, distance | `preprocessing` runner covers `interpolate_linear`, `smooth_kalman`, `distance_*` | **Gap:** `interpolate_at` has no per-suite runner. Kept |
| `models/speed_suite.py` | 10 | `generative_models/speed_suite.py` (same 10 ops, its own copy) | Duplicate. Kept: imported by `speed_models_large_scale.py`, `markov_diary_speed_suite.py`, `correctness_models_large_scale.py`, `model_statistical_baseline.py` |
| `privacy/speed_suite.py` | 8 attacks | `privacy/run_table_benchmarks.py` **wraps it** | **Live engine** — not removable |
| `evaluation/speed_suite.py`, `evaluation/cpc_yjmob.py` | 9 (CPC, CPC-distance, CPL, information gain, KL, max error, NRMSE, R², RMSE) | none | **Unique** — no per-suite runner exists |
| `individual/alternate_backends_jump_lengths.py` | dask/duckdb jump_lengths | none | **Unique** |
| `individual/real_entropy_speed_suite.py` | real_entropy | `measures` (`real_entropy`) | Superseded, kept: used by tests and `scripts/build_api_comparison.py` |

Loose scripts at `benchmarks/*.py` with no per-suite runner (all fastmob-only, not part of cross-library tables):
`h3_tessellation_speed` (H3 vs Rust tessellation), `nearest_candidate_speed` (sklearn vs Rust), `integration_poi_event_speed`,
`network_routes_od_flow_speed`, `profile_classification_kmeans_speed`, `social_recast_parallel_speed`,
`social_recast_yjmob`, `geolife_staypoints` (fastmob vs trackintel), `*_yjmob_large_scale.py` (individual, collective,
preprocessing, network, fitting: 100M-row scale-out on YJMob), `speed_models_large_scale`, `markov_diary_speed_suite`,
`model_statistical_baseline` / `correctness_models_large_scale` (statistical parity, not speed).

## 2. What was removed or moved in this pass

- **Moved to `legacy/scripts/`** (historical pipeline whose inputs stayed in fastmob): `run_full_benchmark_suite.sh`,
  `run_benchmarks.sh`, `run_skmob_benchmarks.sh`, `run_legacy_skmob_*_background.sh`, `continue_benchmarks_background.sh`,
  `monitor_legacy_skmob_speed.sh`, `plot_all_comparisons.sh`, `populate_{skmob,movingpandas,ptrail,pymove,transbigdata}_cache.sh`,
  `run_{memray,samply,scalene}_*.sh`, `run_density_epr_profiles.sh`, `run_markov_diary_benchmark.sh`, `run_model_baseline.sh`.
- **Deleted:** `benchmarks/plot_benchmark_comparisons.py` (+ test), `individual/presortedness_benchmark.py` (+ test;
  superseded by `--order`), tracked `*.log` files, `preprocessing_table_OLD.*`.
- **Not removed (entangled):** the legacy speed suites in section 1, because live code imports them. Their removal
  needs the ports listed in section 4.

## 3. Host coverage (Xeon Silver 4316 / Ryzen 9 9950X3D / Core i7-10700)

Result directories present, from `benchmarks/*/results/`:

| Suite | Xeon | Ryzen | i7 | Note |
|---|---|---|---|---|
| preprocessing | yes (+ old `py310`, `_brightkite4M`) | `_brightkite4M` and `_geolife_full` variants | yes | Ryzen has no plain default-dataset directory |
| measures | yes | yes | yes | Xeon comparison libraries pre-date the unsorted-data fix |
| mobility_laws, motifs, privacy, social_recast | yes | yes | yes | |
| generative_models, network | yes (+ old `py310`) | yes | yes | |
| sparkmobility | yes | no | no | |
| jump_lengths (Python) | flat `raw/` — host unknown | yes | yes | |
| trajectory_hierarchy | flat `raw/` — host unknown | yes | yes | |
| next_location | flat `raw/` — host unknown | no | no | |
| outliers `movetk_cpp` | yes | yes | yes | |
| simplify `movetk_cpp` | yes | yes | yes | plus an old flat `raw/` (history) |
| preprocessing `movetk_cpp` | yes | no | no | |
| jump_lengths `movetk_cpp` | **never run** | **never run** | **never run** | no `results/` directory at all |
| stvd_emd | no results | no results | no results | script only |

## 4. Protocol status and what must be re-run

Every harness now runs on the shared protocol (see the implementation table in [METHODOLOGY.md](../METHODOLOGY.md)).
The legacy engines inherit it through `benchmarks/utils.py`, `privacy/speed_suite.py`, `generative_models/speed_suite.py`
and `models/speed_suite.py`, so the YJMob large-scale scripts, privacy and `generative_models` use the same timing and
memory rules. The MoveTK drivers gained in-driver probes (rebuilt locally; `build.sh` copies
`benchmarks/_common/cpp/bench_protocol.hpp`), and `jump_lengths/movetk_cpp/run_benchmarks.py` is new.

**Re-run required before any paper use** (their checkpoints predate the protocol; the harnesses re-measure them
automatically and announce `stale checkpoint`): every suite on every host. Priority: `preprocessing` and `measures`
comparison libraries on the unsorted file, then the suites whose memory was memray heap numbers
(`mobility_laws`, `network`, `generative_models`, `privacy`, `motifs`).

Still open: `jump_lengths/movetk_cpp` has never produced a results tree; hosts without results (section 3) need runs;
`sparkmobility` on Ryzen/i7; `stvd_emd` has no results.
