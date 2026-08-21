# Feature verification for non-installed comparison libraries

Same 10 libraries as `libraries_source.md` (the ones without a local
`.venv`/`.conda-env` + `API_COVERAGE.md` in this repo, so nothing here could
be verified by grepping installed source the way it was for the 10
locally-benchmarked libraries). Every verdict below is backed by a specific
quote/finding and its source link; where no evidence was found, that is
stated explicitly rather than assumed to mean "not available" -- absence of
evidence in what's public isn't proof of absence, just an unverified claim.

Legend matches the paper table: **MT** multi-threaded, **SO** SIMD-optimized,
**ME** memory-efficient (explicit design claim/mechanism, not just "doesn't
crash"), **SNA** social network analysis, **RA** road-aware.

---

## MovinPy
- **MT**: Not found. No parallelism/threading language in the project
  description ("well documented and user friendly functions... clean,
  transform and analyze trajectory data"). — [GitHub](https://github.com/DataStories-UniPi/MovinPy)
- **SO**: Not found.
- **ME**: Not found.
- **SNA**: Not found.
- **RA**: Not found. Focus is trajectory compression/cleaning, not routing.
- **Verdict**: all `-` (unverified, not confirmed absent) pending direct
  inspection of `documentation.pdf` or source, which wasn't accessible via
  web search alone.

## MobilityDB
- **MT**: **Partial (~)**. MobilityDB is a PostgreSQL/PostGIS extension and
  inherits PostgreSQL's parallel query executor (parallel index scans,
  parallel `CREATE INDEX`); MobilityDB has also been extended with Citus for
  distributed/parallel processing of large trajectory datasets. —
  [search summary citing PostgreSQL parallel index-scan docs](https://www.enterprisedb.com/blog/performance-parallel-index-scans-postgresql),
  "MobilityDB emerged as a distributed system by integrating with Citus for
  processing massive trajectory data" (from the MobilityDuck paper survey,
  https://arxiv.org/pdf/2510.07963)
- **SO**: Not found.
- **ME**: **Partial (~)**. GiST/SP-GiST spatiotemporal indexes are the
  documented mechanism for efficient storage/query pruning. — [User's Manual](https://mobilitydb.github.io/MobilityDB/stable-1.2/)
- **SNA**: Not found.
- **RA**: Not found. MobilityDB models/queries moving-object trajectories in
  general (points/regions over time); it is not itself a road-network
  routing engine (that's what its sibling MEOS/PyMEOS + external routers are
  for).

## Traja
- **MT**: **Yes (✓)**. Documented `batch_process` API explicitly supports
  `n_jobs=-1` ("Use all CPUs") to "Process 100 trajectories in parallel". —
  [GitHub README](https://github.com/traja-team/traja)
- **SO**: Not found as SIMD specifically, but has "PyTorch Integration —
  Seamless tensor conversion" for its deep-learning trajectory models, which
  is GPU/vectorized compute, a different (and arguably stronger) form of
  hardware acceleration than classic SIMD. Marked partial (~) with this
  caveat rather than a plain checkmark.
- **ME**: Not found.
- **SNA**: Not found.
- **RA**: Not found. Confirmed absent in the README (no routing/road-network
  language at all; it's a pandas-DataFrame-based animal-trajectory toolkit).

## MEOS
- **MT**: Not found. Design goals section emphasizes correctness, ISO 19141
  standards compliance, and API stability, not parallelism. — [GitHub](https://github.com/MobilityDB/MEOS)
- **SO**: Not found.
- **ME**: **Partial (~)**. `tbox`/`stbox` bounding-box types are explicitly
  described as enabling "fast indexing and pruning" for temporal/spatiotemporal
  queries. — [GitHub](https://github.com/MobilityDB/MEOS)
- **SNA**: Not found.
- **RA**: Not found. MEOS provides the temporal/spatiotemporal type system
  underlying MobilityDB, not road-network routing itself.

## adehabitatLT
- **MT/SO/ME/SNA/RA**: Not found. Vignette describes a focused toolkit for
  animal-movement statistics (regular/irregular trajectories, burst
  segmentation, autocorrelation, time-rediscretization) with no
  performance-, parallelism-, network-, or routing-related language. —
  [CRAN vignette](https://cran.r-project.org/web/packages/adehabitatLT/vignettes/adehabitatLT.pdf)

## moveVis
- **MT/SO/ME/SNA/RA**: Not found. Purpose is visualization only ("creating
  path animations from GPS point data" / synchronized environmental-data
  video animations built on `move2`/`terra`/`ggplot2`); no analysis-side
  performance or network-analysis claims. — [GitHub](https://github.com/16EAGLE/moveVis),
  [movevis.org](https://movevis.org/)

## trajectories
- **MT/SO/ME/SNA/RA**: Not found. Package scope is Track/Tracks/TracksCollection
  S4 classes with selection, generalization (Douglas-Peucker), aggregation,
  and intersection methods -- no stated parallelism or network-routing
  capability. — [CRAN vignette](https://cran.r-project.org/web/packages/trajectories/vignettes/article.pdf)

## trackeR
- **MT/SO/ME/SNA/RA**: Not found. Scope is single-athlete session-based GPS
  fitness data (running/cycling/swimming): cleaning, unit-aware session
  objects, summarizing, visualizing. No multi-user/network dimension of any
  kind (social or road) and no stated performance-engineering features. —
  [CRAN vignette](https://cran.r-project.org/web/packages/trackeR/vignettes/trackeR.pdf),
  Frick & Kosmidis (2017), JSS 82(7), doi:10.18637/jss.v082.i07

## ArcGIS Pro (Network Analyst)
- **MT**: Not found in public docs (commercial/closed-source; no
  multithreading claim in the pages checked).
- **SO**: Not found.
- **ME**: Not found in public docs.
- **SNA**: Not found as *social* network analysis; ArcGIS has separate
  general graph/network tooling, but Network Analyst specifically is
  transportation-network routing, not social-contact-network analysis.
- **RA**: **Yes (✓)**, unambiguously. "Transportation networks, such as
  roads, are best modeled in ArcGIS by network datasets," with worked
  point-A-to-point-B street-routing examples via 8 solver types (route,
  closest facility, service area, vehicle routing problem, etc.). —
  [ArcGIS Pro docs](https://doc.esri.com/en/arcgis-pro/latest/help/analysis/networks/what-is-network-analyst-.html),
  [product page](https://www.esri.com/en-us/arcgis/products/arcgis-network-analyst/overview)

## MobGap
- **MT/SO/ME**: Not found in the paper/docs checked.
- **SNA**: Not applicable/not found -- MobGap analyzes individual gait
  biomechanics (walking speed, gait-cycle metrics) from a single wearable
  IMU sensor per subject; there is no multi-person or network dimension.
- **RA**: Not found/not applicable -- no geographic road-network component;
  "mobility" here means physical gait mobility, not geographic movement. See
  the scope flag in `libraries_source.md`.
- Source: [Gait & Posture paper](https://www.sciencedirect.com/science/article/abs/pii/S0966636224005873),
  [docs](https://mobgap.readthedocs.io/en/latest/README.html)
