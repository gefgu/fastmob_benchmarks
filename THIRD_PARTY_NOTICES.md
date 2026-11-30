# Third-party notices

This repository's own code and text are MIT-licensed (`LICENSE`). It **benchmarks** the libraries below; it does not
redistribute their code. It also redistributes **no dataset and no file derived from a dataset**: there are no tracked
fixtures or reference data, and data, results and environments are git-ignored. Every dataset is downloaded or derived
by each user under the dataset's own terms (`bash scripts/fetch_data.sh --help`).

Versions below are the exact pins in `benchmarks/environments/<library>.txt` (fastmob: `pyproject.toml` and
`uv.lock`). The licence fields were read from each package's installed metadata on 2026-11-29 and were not
re-checked against upstream; confirm them before relying on them. MoveTK's licence is the licence text in
`licenses/movetk/LICENSE`, taken at the commit pinned in `scripts/setup_movetk.sh`.

## Libraries compared (installed from package indexes into their own environments, not redistributed)

| Library | Version | Licence (package metadata) |
|---|---|---|
| fastmob | 0.3.4 (PyPI) | see the package on PyPI; not re-read for this table |
| scikit-mobility (skmob) | 1.3.1 | BSD |
| MovingPandas | 0.22.4 | BSD |
| PTRAIL | 1.0 | BSD |
| HuMobi | 0.1.17 | BSD 3-Clause |
| trackintel | 1.4.2 | MIT |
| TransBigData | 0.5.3 | BSD |
| Tracktable | 1.7.3 | BSD-3-Clause |
| PyMove | 3.0.1 | MIT |
| SparkMobility | GitHub commit pinned in `benchmarks/environments/sparkmobility.README.md` | not recorded in package metadata; check upstream |

Optional tools used by extras and not redistributed: PySpark (PyPI), Docker image `osrm/osrm-backend`, R packages
(stplanr, sf, jsonlite, osrm) from conda-forge, Miniforge and conda-forge packages for the MoveTK toolchain. Their
licences were not reviewed for this repository.

## MoveTK (C++)

`benchmarks/{outliers,simplify,jump_lengths,preprocessing}/movetk_cpp/` contain small drivers that link MoveTK, which
`scripts/setup_movetk.sh` clones and builds locally under `movetk/` (git-ignored). MoveTK is licensed under the
Apache License 2.0 (`licenses/movetk/LICENSE`). The MoveTK sources are not committed here.

## Datasets (not redistributed)

Sources and checksums are in `scripts/data_manifest.json`.

| Dataset | Used by | Obtained | Terms |
|---|---|---|---|
| Brightkite (SNAP `loc-brightkite_totalCheckins`) | measures, motifs (optional), next_location, MoveTK outliers | automatic download, sha256 verified | SNAP states no explicit licence; research use; cite Cho, Myers and Leskovec (KDD 2011); do not redistribute the raw or derived files |
| GeoLife GPS Trajectories 1.3 (Microsoft Research Asia) | preprocessing, trajectory_hierarchy, network, sparkmobility, MoveTK, radius_of_gyration_30gb | automatic download, sha256 recorded by the repository author | research use under the terms on the download page; cite the GeoLife papers; do not redistribute |
| YJMob100K (HuMob Challenge), Zenodo record 10836269 | mobility_laws, motifs, social_recast, stvd_emd, optional tiers | manual download and manual conversion | terms set by the dataset authors (research use, citation) |
| OpenStreetMap extract (for example BBBike Beijing) | optional OSRM rows of `network` | manual | ODbL 1.0, attribution required |
| Overture Maps transportation theme | `network` | fetched live at run time by fastmob | ODbL 1.0 |

Outputs of the benchmarks (tables, figures, result JSON) are derived from these datasets only as aggregate timings
and memory figures; the runners store file names and hashes, not records.
