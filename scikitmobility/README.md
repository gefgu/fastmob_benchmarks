# scikit-mobility

Benchmark environment for
[scikit-mobility](https://github.com/scikit-mobility/scikit-mobility)
(`skmob`), a toolbox for analyzing and processing mobility data built around
`TrajDataFrame`/`FlowDataFrame`. This is the primary library `fastmob`
already benchmarks itself against most (see
`../../fastmob/benchmarks/skmob_public_api_catalog.json` and the various
`skmob_*` result files under `../../fastmob/benchmarks/results/`).

- PyPI: https://pypi.org/project/scikit-mobility/
- Source: https://github.com/scikit-mobility/scikit-mobility
- Docs: https://scikit-mobility.github.io/scikit-mobility/

## Environment

Python 3.11 venv created with `uv`.

```bash
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
# or, from scratch:
uv pip install --python .venv/bin/python scikit-mobility "numpy<2" "shapely<2"
```

`uv tool install cmake` was required once, machine-wide, before this install
would succeed at all — see "Known issues" below. It only needs to be done
once per machine, not per project.

## Minimal example

`example.py` builds a small `TrajDataFrame` (two users) and computes jump
lengths via `skmob.measures.individual.jump_lengths`:

```bash
.venv/bin/python example.py
```

## Known issues / gotchas

- **Needs `cmake` on `PATH` to install at all.** `scikit-mobility` pins
  `python-igraph>=0.9.1,<0.10.0`, and that old `igraph` release has no
  prebuilt wheel for Python 3.11 — pip/uv builds its C core from source,
  which requires CMake. This sandbox had no system CMake and no `sudo`, so
  it was installed via `uv tool install cmake` (puts `cmake` on
  `~/.local/bin`, no root needed). Building `igraph`'s C core from source
  takes ~3 minutes.
- **Must pin `numpy<2`.** Same root cause as several other projects here:
  `pandas==1.5.3` (pulled in by skmob's `pandas>=1.1.5,<2.0.0` constraint)
  is ABI-incompatible with numpy 2.x (`ValueError: numpy.dtype size
  changed`).
- **Must pin `shapely<2`.** `skmob/tessellation/tilers.py` imports
  `cascaded_union` from `shapely.ops`, which was removed in Shapely 2.0
  (use `unary_union` instead) — `uv pip install scikit-mobility` alone
  resolves shapely 2.x since skmob's own metadata doesn't declare an upper
  bound, so it must be re-pinned by hand.
- With those three pins in place, install and import are clean; no other
  issues found.

## Status

Environment created and minimal example verified to run end-to-end
(2026-07-21). No real benchmark datasets wired up yet — that comes later.
