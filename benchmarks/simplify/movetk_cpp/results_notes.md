# MoveTK simplify — coverage notes

## Ryzen 9 9950X3D added, 2026-09-01

`results/amd_ryzen_9_9950x3d_32c/` now exists, same 6 cases, all `ok`.
Same missing-`data/geolife_4M.csv` situation as `../../outliers/movetk_cpp`
(see that directory's notes for the shared MoveTK-toolchain-bootstrap
story) but with this suite's own `x_km,y_km` planar-projected schema
instead of raw lat/lon -- reconstructed via a new `prepare_data.py` here
that replicates fastmob-core's `project_local_planar_km`
(`fastmob-core/src/utils/haversine.rs`) exactly, **per user** (each user's
own mean latitude as the projection reference, matching how every fastmob
simplify_* caller actually uses it): `x_km = 6371.0088 * lng_rad *
cos(mean_lat_rad)`, `y_km = 6371.0088 * lat_rad`.

Results: baseline 1.1s, douglas_peucker 1.9s, chan_chin 18.01s, imai_iri
18.07s (vs. Xeon's 3.23s/1.9s-ish/~30s/~30s from the douglas_peucker-only
legacy run plus the later chan_chin/imai_iri backfill -- chan_chin/imai_iri
are noticeably faster here than Xeon's ~30s, consistent with this host's
generally stronger single-thread performance elsewhere in the repo).
fastmob_pandas_baseline 0.83s, fastmob_polars_baseline 0.20s.

## Now also on Core i7-10700, as of 2026-09-01

`results/intel_core_i7_10700_16c/` added, same session/fixes as
`../../outliers/movetk_cpp/results_notes.md`'s i7 entry (conda toolchain
built from scratch with `--override-channels` to avoid a `defaults`/
`conda-forge` ABI mismatch; `data/geolife_4M.csv` regenerated since it was
never committed). This suite's variant of that CSV is the
`uid,row_index,x_km,y_km` local-planar-km projection, not outliers'
`lat,lon,timestamp_s` -- regenerated separately using fastmob-core's own
`project_local_planar_km` formula (`x = R*lng_rad*cos(mean_lat_rad)`,
`y = R*lat_rad`, `R=6371.0088`km, mean latitude taken over this same 4M-row
slice) so the coordinates genuinely match what fastmob's own simplify
operations would see, not an approximation.

i7 numbers (same GNU-time/avg-of-3 method): baseline 2.17s,
douglas_peucker 2.95s, chan_chin 16.09s, imai_iri 16.34s,
fastmob-pandas-baseline 1.39s, fastmob-polars-baseline 0.21s. Faster than
Xeon across the board (baseline 3.33s/douglas_peucker 5.29s/chan_chin
30.93s/imai_iri 29.40s/pandas 2.02s/polars 0.27s) despite fewer cores --
same single-threaded-workload/higher-per-core-clock explanation as the
outliers suite's i7 entry. chan_chin and imai_iri stay close to each other
here too (16.09s vs 16.34s), consistent with the same "same underlying
edge-creation functor" relationship noted below.

## Xeon-only, as of 2026-08-30

`results/raw/` is legacy: from the Xeon Silver 4316 host, unlabeled (no
per-CPU directory, and the JSON doesn't record which host ran it), and
only ever covered `douglas_peucker` + baseline. Kept for historical
reference, not regenerated.

`results/intel_xeon_silver_4316_40c/` is current: produced by the new
`run_benchmarks.py` (added 2026-08-30, GNU `/usr/bin/time -v`, averaged
over 3 runs per case, matching this repo's standard methodology). This is
still Xeon-only — Ryzen and Core i7 have never run this suite. See
`MULTI_CPU_BENCHMARKS.md` and `CLAUDE.md` for the wider pattern (MoveTK is
easy to miss in a multi-CPU audit since it's outside `run_table_benchmarks.py`).

## `chan_chin`/`imai_iri` gap is now closed

Previously `build.sh` compiled all four binaries but nothing ever ran
`chan_chin`/`imai_iri` — no script existed to do it. `run_benchmarks.py`
now covers all four (baseline, douglas_peucker, chan_chin, imai_iri), all
at `epsilon_km=0.05` to match fastmob's own `simplify_douglas_peucker` spec
(`PREPROCESSING_METRICS` in `../../preprocessing/run_table_benchmarks.py`).
chan_chin/imai_iri take ~30s each at 4M rows (confirmed feasible by direct
timed test before committing to the full sweep) — noticeably heavier than
douglas_peucker (~5-9s) or the outliers suite (~3-8s), but well within a
120-180s per-run timeout.

Per MoveTK's own source comments (`simplify_imai_iri.cpp`), ImaiIri is
instantiated with ChanChin as its edge-creation functor — the same
instantiation MoveTK's own test suite uses — so chan_chin's and imai_iri's
outputs (and, consistent with the measurements below, their runtimes) are
expected to be nearly identical on the same input; they aren't two
algorithmically distinct methods here, just two ways of exposing the same
underlying wedge-feasible edge set.

## 2026-08-30 Xeon results vs. fastmob (comparable op only)

GNU-time average of 3 runs, 4M-row GeoLife slice (already projected to
local planar km coordinates), peak RSS via `/usr/bin/time -v` (not
memray — RSS here is a rough magnitude check, not directly comparable to
fastmob's memray-based peak-heap numbers):

| op | MoveTK (C++) | fastmob-pandas | fastmob-polars |
|---|---|---|---|
| baseline (CSV read/parse only, no algorithm) | 3.33s | 2.02s | 0.27s |
| douglas_peucker (eps=0.05km) | 5.29s | 3.06s\* | 2.73s\* |
| chan_chin (eps=0.05km, no fastmob analogue) | 30.93s | — | — |
| imai_iri (eps=0.05km, no fastmob analogue) | 29.40s | — | — |

\*douglas_peucker fastmob numbers are from `../../preprocessing/results/
py313_intel_xeon_silver_4316_40c/checkpoints/` (different, larger fastmob
GeoLife file with extra columns — not this driver's plain 4-column
x_km/y_km CSV) and time the algorithm only, on already-loaded data; not
directly additive with the baseline row above (different input files,
different measurement boundary).

`fastmob_pandas_baseline`/`fastmob_polars_baseline` are the fair
apples-to-apples counterpart to MoveTK's own baseline: `pd.read_csv`/
`pl.read_csv` on the **exact same** `data/geolife_4M.csv` these drivers
read, nothing else. Polars parses this file ~12x faster than MoveTK's
hand-rolled C++ parser (0.27s vs 3.33s); pandas is somewhat faster too
(2.02s vs 3.33s). fastmob is ~2x faster than MoveTK's douglas_peucker
itself at this scale, on both backends — a smaller algorithmic gap than
outliers/, since MoveTK's own per-run overhead there is what the outliers
baseline mostly measures. chan_chin/imai_iri have no fastmob equivalent;
their ~30s cost (vs. ~5-6s for douglas_peucker, same epsilon, same data)
reflects genuine optimal/near-optimal simplification (wedge intersection +
edge reconstruction) rather than douglas_peucker's simpler recursive
splitting.
