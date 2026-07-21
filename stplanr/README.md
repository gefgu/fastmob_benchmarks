# stplanr

Benchmark environment for [stplanr](https://github.com/ropensci/stplanr), an
R package for sustainable transport planning: origin-destination (OD) data
handling, desire lines, route networks, and route-optimization helpers,
built on `sf`.

- CRAN: https://cran.r-project.org/package=stplanr
- Source: https://github.com/ropensci/stplanr
- Docs: https://docs.ropensci.org/stplanr/

## Environment

This is the only R project in this repo, so instead of `uv` it uses a local
**conda environment** (`.conda-env/`) providing R itself plus `r-stplanr`
from conda-forge — there was no system R and no root access in this
sandbox, so CRAN's usual `install.packages("stplanr")` (which needs system
R and compiles some deps from source) wasn't an option; conda-forge ships
prebuilt binaries for both.

```bash
conda create -y -p ./.conda-env -c conda-forge r-base r-stplanr
```

Reuse the existing env:

```bash
./.conda-env/bin/Rscript example.R
# or interactively:
./.conda-env/bin/R
```

The env is ~1.7 GB (R + compiled geospatial stack: `sf`, `GDAL`, `GEOS`,
`PROJ`, etc.) and is `.gitignore`-worthy if this repo is ever put under git.

## Minimal example

`example.R` loads stplanr's bundled sample OD dataset (`stplanr::flow`) and
zone centroids (`cents_sf`), converts the first 5 OD pairs into spatial
desire lines with `od2line()`, and sums their length:

```bash
./.conda-env/bin/Rscript example.R
```

## Known issues / gotchas

- No system R was available and there is no `sudo` in this sandbox, so R
  had to come from conda-forge rather than apt/CRAN. If a future session
  has real system R + `install.packages()` access, `install.packages("stplanr")`
  from CRAN also works — the conda env here is just what was
  feasible without root.
- No dependency pinning was needed; `r-stplanr` and its `sf`/`sp`/`rgeos`
  stack installed and ran cleanly on the first try.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
