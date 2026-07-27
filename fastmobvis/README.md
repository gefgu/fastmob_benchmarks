# fastmob_vis

`API_COVERAGE.md` here documents `fastmob_vis` — the optional, Rust-backed
ECharts/Leaflet visualization crate/wheel that lives inside the `fastmob`
Cargo workspace (`../../fastmob/fastmob-vis/`) and is installed via
`pip install fastmob[vis]`.

Unlike the other folders in this repo, this is **not** a third-party
comparison target with its own isolated venv/`requirements.txt` — it's part
of `fastmob` itself. This folder exists only so `fastmob_vis`'s public API
can be documented and cross-referenced from
`FASTMOB_API_COMPARISION.csv`/`.md`'s `visualization` category, matching
`fastmob`'s own `plot_*` functions against the plotting-adjacent surface of
the other 10 libraries.

Regenerate with the same tool used everywhere else in this repo, from a venv
where `fastmob-vis` is installed:

```bash
<venv-with-fastmob-vis>/bin/python scripts/gen_api_doc.py fastmob_vis fastmobvis/API_COVERAGE.md
```
