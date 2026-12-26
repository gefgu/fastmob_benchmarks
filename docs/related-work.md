# Related work and library sources

This page lists the libraries this repository compares against, where their sources and documentation live, and a
short record of libraries that were considered but are not benchmarked. It is a source list, not a performance
survey; capability claims about non-benchmarked libraries are limited to what the cited public pages state.

## Libraries benchmarked here

Versions are the exact pins in `benchmarks/environments/<library>.txt` (the Python version in the first line of each
file is the interpreter the environment is built with). Licences are in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

| Library | Source | Documentation | Pin | Used by |
|---|---|---|---|---|
| fastmob | <https://github.com/Fastkit-Mobility/fastmob> | <https://fastkit-mobility.github.io/fastmob/> | `fastmob==0.3.4` in `pyproject.toml` / `uv.lock` | all suites |
| scikit-mobility | <https://github.com/scikit-mobility/scikit-mobility> | <https://scikit-mobility.github.io/scikit-mobility/> | 1.3.1 (`skmob.txt`) | preprocessing, measures, privacy, evaluation, generative_models |
| MovingPandas | <https://github.com/movingpandas/movingpandas> | <https://movingpandas.readthedocs.io/> | 0.22.4 (`movingpandas.txt`) | preprocessing, measures |
| PTRAIL | <https://github.com/YakshHaranwala/PTRAIL> | <https://PTRAIL.readthedocs.io/en/latest/> | 1.0 (`ptrail.txt`) | preprocessing, measures |
| HuMobi | <https://github.com/SmolakK/HuMobi> | README of the repository | 0.1.17 (`humobi.txt`) | measures, next_location, generative_models |
| trackintel | <https://github.com/mie-lab/trackintel> | <https://trackintel.readthedocs.io/> | 1.4.2 (`trackintel.txt`) | measures, trajectory_hierarchy |
| TransBigData | <https://github.com/ni1o1/transbigdata> | <https://transbigdata.readthedocs.io/> | 0.5.3 (`transbigdata.txt`) | measures, network |
| Tracktable | <https://github.com/sandialabs/tracktable> | <https://tracktable.readthedocs.io> | 1.7.3 (`tracktable.txt`) | measures |
| PyMove | <https://github.com/InsightLab/PyMove> | <https://pymove.readthedocs.io/> | 3.0.1 (`pymove.txt`) | preprocessing, measures |
| MoveTK (C++, optional) | <https://github.com/movetk/movetk> | <https://movetk.readthedocs.io/> | commit pinned in `scripts/setup_movetk.sh` | `movetk_cpp/` drivers |
| SparkMobility (optional) | <https://github.com/humnetlab/sparkmobility> | repository | commit pinned in `benchmarks/environments/sparkmobility.README.md` | sparkmobility |
| stplanr (R, optional) | <https://github.com/ropensci/stplanr> | <https://docs.ropensci.org/stplanr/> | conda-forge, not pinned | network (with OSRM) |

Which operation each library is compared on is decided per suite: `comparison_libraries()` in
`benchmarks/preprocessing/run_table_benchmarks.py` and `benchmarks/measures/run_table_benchmarks.py` derives it from
the spec tables. [coverage_matrix.md](coverage_matrix.md) summarises it.

## Libraries considered but not benchmarked

An earlier survey draft listed ten further libraries that were not installed or run here. Sources below; the
capability notes record what the cited public pages say (MT: multi-threaded, SO: SIMD-optimised, ME: memory-efficient
by stated design, SNA: social network analysis, RA: road-aware routing). "Not found" means no statement was located in
the pages checked; it does not mean the capability is absent.

| Library | Sources | Notes from public pages |
|---|---|---|
| MovinPy | <https://github.com/DataStories-UniPi/MovinPy> (no PyPI package found; docs ship as a PDF) | Trajectory cleaning, compression and analysis. MT/SO/ME/SNA/RA: not found |
| MobilityDB | <https://github.com/MobilityDB/MobilityDB>, docs <https://mobilitydb.github.io/MobilityDB/stable-1.2/>, benchmark <https://github.com/MobilityDB/MobilityDB-BerlinMOD> | PostgreSQL/PostGIS extension; inherits PostgreSQL parallel query execution; GiST/SP-GiST spatiotemporal indexes. Not a routing engine |
| MEOS | <https://github.com/MobilityDB/MEOS>, bindings <https://github.com/MobilityDB/PyMEOS> | Library of the MobilityDB temporal types; bounding-box types for pruning. Distinct from the unrelated `adonmo/meos` |
| Traja | <https://github.com/traja-team/traja>, docs <https://traja.readthedocs.io/>, <https://pypi.org/project/traja/> | Animal trajectory toolkit; `batch_process` accepts `n_jobs=-1`; no routing |
| adehabitatLT | CRAN <https://cran.r-project.org/package=adehabitatLT> | Animal movement statistics in R; no performance or network features stated |
| moveVis | <https://github.com/16EAGLE/moveVis>, <https://movevis.org/> | Movement animation (visualisation only) |
| trajectories | CRAN <https://cran.r-project.org/package=trajectories>, <https://github.com/edzer/trajectories> | R S4 classes for trajectory data; selection, generalisation, aggregation |
| trackeR | CRAN <https://cran.r-project.org/package=trackeR>, <https://github.com/trackerproject/trackeR> | Single-athlete fitness-session data; Frick and Kosmidis (2017), J. Stat. Softw. 82(7), doi:10.18637/jss.v082.i07 |
| ArcGIS Pro Network Analyst | <https://www.esri.com/en-us/arcgis/products/arcgis-network-analyst/overview>, <https://doc.esri.com/en/arcgis-pro/latest/help/analysis/networks/what-is-network-analyst-.html> | Commercial, closed source; transportation-network routing (RA) with several solver types |
| MobGap | <https://github.com/mobilise-d/mobgap>, <https://mobgap.readthedocs.io/>, Zenodo <https://zenodo.org/records/18724173> | Gait analysis from wearable inertial sensors, a different notion of "mobility" from GPS trajectories; out of scope for this comparison |

## Positioning

Among the benchmarked libraries, the Python ones (scikit-mobility, MovingPandas, PTRAIL, HuMobi, trackintel,
TransBigData, PyMove) are pandas/GeoPandas-based; Tracktable and MoveTK have C++ cores; SparkMobility runs on Apache
Spark. The trackintel authors' library overview (Martin et al., 2023) was the template for the capability
comparison table of that survey draft; this repository does not reproduce that table, and no per-library parallelism,
SIMD or memory-efficiency verdicts are recorded here for the benchmarked libraries because they were not
re-verified when the earlier results were removed. Measured behaviour (time, peak memory, output agreement) is what
the suites record; see [METHODOLOGY.md](../METHODOLOGY.md).
