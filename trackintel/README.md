# trackintel

Benchmark environment for [trackintel](https://github.com/mie-lab/trackintel),
a human mobility and movement analysis framework built around a hierarchy of
GeoDataFrame-based classes: `Positionfixes` -> `Staypoints` -> `Triplegs` ->
`Trips` -> `Tours` -> `Locations`.

- PyPI: https://pypi.org/project/trackintel/
- Source: https://github.com/mie-lab/trackintel
- Docs: https://trackintel.readthedocs.io/

## Environment

Python 3.11 venv created with `uv`. No dependency pinning was needed — it
installs cleanly against current pandas/numpy/geopandas.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python trackintel
```

## Minimal example

`example.py` builds a small `Positionfixes` GeoDataFrame (one user, 6 GPS
fixes forming two clusters) and runs `generate_staypoints()` on it:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- None encountered — clean install and run on Python 3.11.
- `tracked_at` must be a timezone-aware datetime column (trackintel raises
  otherwise); the example uses `tz="UTC"`.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
