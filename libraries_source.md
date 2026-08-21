# Sources for non-installed comparison libraries

These are the 10 libraries in the related-works table that are **not** locally
installed/benchmarked in this repo (the non-italic rows — the italic rows
each have their own folder here with a working `.venv`/`.conda-env` and
`API_COVERAGE.md`). Links below are what `libraries_features.md`'s citations
point back to.

## MovinPy
- Source (GitHub): https://github.com/DataStories-UniPi/MovinPy
- Authors/affiliation: George S. Theodoropoulos, Yannis Theodoridis — Data
  Science Lab, University of Piraeus (https://github.com/DataStories-UniPi)
- No PyPI package found (install via `pip install -r requirements.txt` from
  source); documentation ships as a bundled `documentation.pdf`, not a hosted
  docs site.

## MobilityDB
- Source (GitHub, org): https://github.com/MobilityDB
- Source (core repo): https://github.com/MobilityDB/MobilityDB
- Docs (stable): https://mobilitydb.github.io/MobilityDB/stable-1.2/
- Docs (dev): https://mobilitydb.github.io/MobilityDB/master/
- Benchmark: https://github.com/MobilityDB/MobilityDB-BerlinMOD
- Developed by: Computer & Decision Engineering Dept., Université libre de
  Bruxelles (ULB), under Prof. Esteban Zimányi.
- Note: PL is "SQL" in the table because it's a PostgreSQL/PostGIS extension;
  Python access is via the separate PyMEOS/MEOS bindings (see below), not
  MobilityDB itself.

## Traja
- Source (GitHub): https://github.com/traja-team/traja
- Docs: https://traja.readthedocs.io/
- PyPI: https://pypi.org/project/traja/
- Paper (JOSS): https://www.theoj.org/joss-papers/joss.03202/10.21105.joss.03202.pdf
  (Traja: A Python toolbox for animal trajectory analysis)
- Related (deep-learning research fork): https://github.com/traja-team/traja-research

## MEOS (Mobility Engine, Open Source)
- Source (GitHub): https://github.com/MobilityDB/MEOS
- Python binding (PyMEOS): https://github.com/MobilityDB/PyMEOS
- Docs (MEOS group page): https://mobilitydb.github.io/MobilityDB/master-dev/group__meos.html
- Website: https://libmeos.org/ (DNS did not resolve when checked from this
  environment -- use the GitHub/GitHub Pages links above instead)
- Note: there is also an unrelated, older `adonmo/meos` ("Mobility Engine,
  Open Source" -- same acronym, different project, https://github.com/adonmo/meos).
  The table entry here refers to the MobilityDB-affiliated MEOS.

## adehabitatLT
- CRAN: https://cran.r-project.org/package=adehabitatLT
- Source (read-only CRAN mirror): https://github.com/cran/adehabitatLT
- Vignette: https://cran.r-project.org/web/packages/adehabitatLT/vignettes/adehabitatLT.pdf
  (Calenge, "Analysis of Animal Movements in R: the adehabitatLT Package")
- Dev version: https://clementcalenge.r-universe.dev/adehabitatLT

## moveVis
- Source (GitHub): https://github.com/16EAGLE/moveVis
- CRAN mirror: https://github.com/cran/moveVis
- Website: https://movevis.org/
- Paper: published in *Methods in Ecology and Evolution* (open access;
  linked from the GitHub README above).

## trajectories
- CRAN: https://cran.r-project.org/package=trajectories
- Source (GitHub, maintainer Edzer Pebesma): https://github.com/edzer/trajectories
- Source (read-only CRAN mirror): https://github.com/cran/trajectories
- Vignette: https://cran.r-project.org/web/packages/trajectories/vignettes/article.pdf
  ("Classes and Methods for Trajectory Data")

## trackeR
- CRAN: https://cran.r-project.org/package=trackeR
- Source (GitHub): https://github.com/trackerproject/trackeR
- Vignette: https://cran.r-project.org/web/packages/trackeR/vignettes/trackeR.pdf
- Reference: Frick & Kosmidis (2017), *Journal of Statistical Software*
  82(7), doi:10.18637/jss.v082.i07
- Companion app package: trackeRapp (https://github.com/trackerproject/trackeRapp)

## ArcGIS Pro (Network Analyst extension)
- Product page: https://www.esri.com/en-us/arcgis/products/arcgis-network-analyst/overview
- Docs: https://doc.esri.com/en/arcgis-pro/latest/help/analysis/networks/what-is-network-analyst-.html
  (note: `pro.arcgis.com` now redirects to `doc.esri.com` for this page)
- Commercial/closed-source; no public source repository.

## MobGap
- Source (GitHub): https://github.com/mobilise-d/mobgap
- Docs: https://mobgap.readthedocs.io/en/latest/README.html
- Paper: "From development to deployment: introducing MobGap, the
  open-source tool for mobility assessment with wearable devices" (Gait &
  Posture, 2026), https://www.sciencedirect.com/science/article/abs/pii/S0966636224005873
- Zenodo record: https://zenodo.org/records/18724173
- Developed by: Mobilise-D consortium.
- **Scope flag** (see critique in the paper draft): MobGap analyzes gait
  biomechanics from wearable IMU sensors (e.g. real-world walking speed as a
  clinical digital mobility outcome) -- a materially different notion of
  "mobility" from the GPS/trajectory data every other library in this table
  handles. Worth a sentence in the paper clarifying why it's included, or
  reconsidering whether it belongs in this specific comparison.
