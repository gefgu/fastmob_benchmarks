# TransBigData

Benchmark environment for
[TransBigData](https://github.com/ni1o1/transbigdata), a Python package for
transportation spatio-temporal big data processing: gridding, GPS
preprocessing/map-matching, trajectory cleaning, and OD analysis.

- PyPI: https://pypi.org/project/transbigdata/
- Source: https://github.com/ni1o1/transbigdata
- Docs: https://transbigdata.readthedocs.io/

## Environment

Python 3.11 venv created with `uv`. No dependency pinning was needed — it
installs cleanly against current pandas/numpy/geopandas.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python transbigdata
```

## Minimal example

`example.py` derives a rectangular grid over a small bounding box with
`tbd.area_to_params` and snaps 5 sample GPS points onto grid cells with
`tbd.GPS_to_grid`:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- None encountered — clean install and run on Python 3.11.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
