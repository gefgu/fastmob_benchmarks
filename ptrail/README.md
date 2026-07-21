# PTRAIL

Benchmark environment for [PTRAIL](https://github.com/YakshHaranwala/PTRAIL),
a parallel (pandas/numpy-based) trajectory data preprocessing library with a
custom `PTRAILDataFrame` and kinematic/temporal/contextual feature
generators.

- PyPI: https://pypi.org/project/ptrail/
- Source: https://github.com/YakshHaranwala/PTRAIL
- Docs: https://PTRAIL.readthedocs.io/en/latest/
- Examples: https://github.com/YakshHaranwala/PTRAIL/tree/main/examples

## Environment

Python 3.11 venv created with `uv`.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python ptrail "ipython<8"
```

## Minimal example

`example.py` builds a small `PTRAILDataFrame` (two trajectories) and computes
a `Distance` column via `KinematicFeatures.create_distance_column`:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- **Must pin `ipython<8`.** `ptrail/__init__.py` imports
  `from .visualization import TrajPlotter`, which does
  `from IPython.core.display import display` — that re-export was removed in
  modern IPython (9.x, the version `pip` picks by default), causing
  `ImportError: cannot import name 'display'`. Pinning to `ipython<8`
  restores the shim. `import ptrail` fails entirely without this pin, so
  it's not optional.
- The module path for spatial/kinematic feature helpers is
  `ptrail.features.kinematic_features.KinematicFeatures`, not
  `ptrail.features.spatial_features` (no such module exists despite what
  some older docs/examples imply).
- Pulls in PyQt5 and Folium as transitive dependencies (used by the
  GUI/visualization submodules); the venv is correspondingly large.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
