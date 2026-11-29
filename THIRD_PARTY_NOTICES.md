# Third-party notices

This repository's own code is MIT-licensed (`LICENSE`). It **benchmarks** the libraries below; it does not
redistribute their code, except where stated. Versions are the ones frozen in `benchmarks/environments/locks/`.
License fields were read from each package's installed metadata on 2026-11-29; confirm against upstream before a
public release.

## Libraries compared (installed from PyPI into their own virtual environments, not redistributed)

| Library | Version | License (package metadata) |
|---|---|---|
| scikit-mobility (skmob) | 1.3.1 | BSD |
| MovingPandas | 0.22.4 | BSD |
| PTRAIL | 1.0 | BSD |
| HuMobi | 0.1.17 | BSD 3-Clause |
| trackintel | 1.4.2 | MIT |
| TransBigData | 0.5.3 | BSD |
| Tracktable | 1.7.3 | BSD-3-Clause |
| PyMove | 3.0.1 | MIT |
| SparkMobility | see `benchmarks/environments/locks/sparkmobility.txt` | not recorded in package metadata; check upstream |

## MoveTK (C++)

`benchmarks/{outliers,simplify,jump_lengths,preprocessing}/movetk_cpp/` build small drivers against MoveTK,
cloned and built locally (`movetk/`, git-ignored). MoveTK is Apache License 2.0; its license text is in
`licenses/movetk/LICENSE`. The drivers link MoveTK; the MoveTK sources are not committed here.

## Datasets (not redistributed; derived files are git-ignored)

| Dataset | Used for | Terms |
|---|---|---|
| GeoLife (Microsoft Research Asia) | preprocessing, trajectory_hierarchy, network, stvd | Cite the GeoLife papers; check Microsoft's terms for redistribution |
| Brightkite (SNAP) | measures, next_location, jump_lengths | SNAP dataset terms; cite Cho et al. 2011 |
| YJMob100K / HuMob challenge | large-scale and generative-model suites | Challenge data-use terms |
| OpenStreetMap extract | network benchmarks | ODbL 1.0, attribution required |

`benchmarks/generative_models/reference_data/` contains parquet files derived from GeoLife (see
`PUBLICATION_AUDIT.md`); settle their redistribution terms before the repository is made public.
