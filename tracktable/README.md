# Tracktable

Benchmark environment for [Tracktable](https://tracktable.sandia.gov)
(Sandia National Labs), a trajectory analysis/visualization library with a
compiled C++ core (Boost.Geometry-based) exposed via Python bindings, plus
domain modules (`terrestrial`, `cartesian2d`, `cartesian3d`, `feature_vector`)
for points and trajectories.

- PyPI: https://pypi.org/project/tracktable/
- Source: https://github.com/sandialabs/tracktable
- Docs: https://tracktable.readthedocs.io

## Environment

Python 3.11 venv created with `uv`. Ships as prebuilt manylinux wheels
(compiled core included) — no local C++ build required, no pinning needed.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python tracktable
```

Note: `uv pip install tracktable` also pulls in `tracktable-data` (~67 MB of
bundled reference/example datasets) and `cartopy` (map rendering) as
dependencies.

## Minimal example

`example.py` builds a 2-point `Trajectory` in the terrestrial (lon/lat)
domain (Denver -> New York City) and computes its length, end-to-end
distance, and duration via `tracktable.core.geomath`:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- None encountered — clean install and run on Python 3.11.
- Trajectory length/distance/etc. live in `tracktable.core.geomath`, not in
  a per-algorithm submodule (there is no `tracktable.algorithms.length`,
  despite `tracktable.algorithms` existing with `boxiness`, `dbscan`, and
  `distance_geometry` submodules).
- Point coordinates are set via indexing (`p[0] = lon`, `p[1] = lat`), not
  keyword args to the constructor.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
