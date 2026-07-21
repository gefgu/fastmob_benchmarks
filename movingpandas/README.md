# MovingPandas

Benchmark environment for [MovingPandas](https://movingpandas.org/), a Python
library providing trajectory data structures (`Trajectory`,
`TrajectoryCollection`) and analysis functions on top of pandas/GeoPandas.
This is the library `fastmob`'s own benchmarks already compare against most
heavily (see `../../fastmob/benchmarks/movingpandas_skmob_api_catalog.json`).

- PyPI: https://pypi.org/project/movingpandas/
- Source: https://github.com/movingpandas/movingpandas
- Docs: https://movingpandas.readthedocs.io/ (movingpandas.org)

## Environment

Python 3.11 venv created with `uv`. No dependency pinning was needed — it
installs cleanly against current pandas/numpy/geopandas.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python movingpandas
```

## Minimal example

`example.py` builds a 4-point `Trajectory` from a `GeoDataFrame` and computes
length, duration, and per-point speed:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- A `UserWarning` about missing Stone Soup is expected and harmless unless
  the trajectory-smoothing classes are needed (`pip install stonesoup` extra
  if so).
- Optional viz extras (`hvplot`, `bokeh`, `cartopy`, `geoviews`) are not
  installed — not needed for headless benchmarking.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
