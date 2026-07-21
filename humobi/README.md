# HuMobi

Benchmark environment for [HuMobi](https://github.com/SmolakK/HuMobi), a Python
library for human mobility data processing built on pandas/GeoPandas
`TrajectoriesFrame`s (individual mobility measures, preprocessing, and
next-location prediction models).

- PyPI: https://pypi.org/project/HuMobi/
- Source: https://github.com/SmolakK/HuMobi
- Docs / demos: README on the GitHub repo (Colab notebook linked there)

## Environment

Python 3.11 venv created with `uv`:

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
```

`requirements.txt` is a frozen, working dependency set (`uv pip freeze`
output). It pins `pandas<2.0` and `numpy<2.0` deliberately — see "Known
issues" below.

To reproduce from scratch instead of the lockfile:

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python humobi "pandas<2" "numpy<2"
```

## Minimal example

`example.py` builds a small in-memory `TrajectoriesFrame` (two users, a few
points each) and computes jump lengths between consecutive points:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- **Must pin `pandas<2.0` and `numpy<2.0`.** The PyPI release (0.1.17) uses
  `pandas.Index.is_object()` (removed in pandas 2.0) internally in
  `humobi/structures/trajectory.py`, so `TrajectoriesFrame(...)` raises
  `AttributeError: 'Index' object has no attribute 'is_object'` on pandas
  >=2. `pandas<2` also requires `numpy<2` (ABI mismatch otherwise).
- `humobi.measures.individual.num_of_distinct_locations` (and other
  location-frequency measures) expect a pre-computed `labels` column, i.e.
  the frame must already be run through HuMobi's stop-detection /
  clustering preprocessing first — it is not usable on raw lat/lon points.
  `jump_lengths` works directly on raw geometry, which is why the example
  uses it.
- Installs TensorFlow and Biopython as transitive dependencies (used by the
  prediction-model and sequence-alignment submodules); the venv is
  correspondingly large (~1-2 GB).

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
