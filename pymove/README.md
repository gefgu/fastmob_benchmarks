# PyMove

Benchmark environment for [PyMove](https://github.com/InsightLab/PyMove), a
Python library for processing and visualizing trajectories and other
spatio-temporal data, built around a custom `MoveDataFrame`.

- PyPI: https://pypi.org/project/pymove/
- Source: https://github.com/InsightLab/PyMove
- Docs: https://pymove.readthedocs.io/

## Environment

**Python 3.9 venv** (not 3.11 — see "Known issues" below), created with `uv`.

```bash
uv venv .venv --python 3.9
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python pymove "numpy<2,>=1.23"
```

## Minimal example

`example.py` builds a small `MoveDataFrame` (two trajectories) and generates
distance/time/speed-to-previous-point features:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- **Requires Python <=3.10.** PyMove pins `pandas>=1.1.0,<1.4.0`. That
  pandas range has no prebuilt wheel for Python 3.11+, so `uv` falls back to
  building pandas 1.3.5 from source, which fails
  (`ModuleNotFoundError: No module named 'pkg_resources'` — pandas 1.3.5's
  legacy `setup.py` needs `pkg_resources`/`setuptools` in a way modern build
  isolation doesn't provide). Using Python 3.9 gets a prebuilt pandas 1.3.5
  wheel and avoids the build entirely.
- **Must re-pin `numpy` after install to `>=1.23,<2`.** `uv pip install
  pymove` resolves numpy 2.x by default (pymove's own constraint is just
  `numpy`, unbounded), which breaks pandas 1.3.5's compiled ABI
  (`ValueError: numpy.dtype size changed`). Pinning to exactly `numpy<1.22`
  "fixes" the pandas ABI error but then fails matplotlib's own runtime
  version check (`matplotlib requires numpy>=1.23`). `numpy>=1.23,<2` is the
  one range that satisfies both.
- `datetime` must be passed as a string column (or otherwise avoid numpy
  `datetime64` dtype going in) — `MoveDataFrame` does its own datetime
  parsing internally.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
