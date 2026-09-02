# Ryzen 9 9950X3D generative_models notes

## 2026-09-01: closed the next_location_memory gap, regenerated table

Per `REMAINING_BENCHMARKS_PLAN.md`'s generative_models audit item: the
`gen_invocations_log.json`/`speed_gap/` tree here is leftover from an
earlier session's per-case gap-filling investigation and was left as-is
(not rerun) -- its outputs (`fastmob_models_*_large_scale.json`,
`skmob_models_*_large_scale.json`) are exactly what `run_table_benchmarks.py`
still expects and were all correctly reused (`status: "reused"`).

The plain (non-large-scale) `fastmob_models_speed.json`/`memory.json` and
`skmob_models_speed.json`/`memory.json` files that Xeon has and Ryzen
doesn't are **not a per-host gap**: `load_data_sources()` sources those
exclusively from the fixed `LEGACY_RESULTS_DIRS`
(`../fastmob/benchmarks/results/{py311,py312}_intel_core_i7_10700_16c`),
never from a per-host `output_dir`. No host's own run ever produces them
fresh -- Xeon's copies are inert leftovers, not evidence of a real gap.
Nothing to fill here.

The real, per-host gap was `next_location_memory_{fastmob,humobi}_{1M,10M,100M}.json`:
only `fastmob_1M` existed (as a stale `error` checkpoint predating
`data/brightkite_users_yjmob1M.csv`'s creation). Root causes fixed:

- `next_location_memory_fastmob_1M` re-errored because the checkpoint was
  stale (written before the yjmob CSV tiers existed) -- deleted and rerun,
  now `ok` (2.1s).
- `humobi_1M`/`humobi_10M` errored with `ModuleNotFoundError: No module
  named 'memray'` -- humobi's `.venv` never had memray installed. Fixed via
  `uv pip install --python humobi/.venv/bin/python memray`, then deleted
  the two stale error checkpoints and reran.
- `fastmob_10M`, `fastmob_100M`, `humobi_100M` had no prior checkpoint and
  ran clean on the first attempt (24.0s, 256.6s, 142.5s respectively).

All 6 next_location_memory cells are now `ok`; the full 25-row
`model_generation_table.tex` (regenerated, see that file) has no more
gaps beyond scikit-mobility's own genuine DensityEPR/SpatialEPR@10k-agents
scale ceiling (documented in the table's own note) and two Gravity/Radiation
`X.XX` memory placeholders inherited unresolved from the earlier session's
`speed_gap/` investigation (skmob memory not captured at those two specific
cells -- speed was, memory wasn't; not something this pass touched).

Also worth flagging: `write_tables()` unconditionally overwrites a
**shared, non-host-labeled** `../placeholder.tex` (not just this
directory's own `tables/model_generation_table.tex`) every time *any*
host runs this script. That file hadn't been touched since the suite's
original Aug 6 2026 commit (`git log` shows exactly one prior commit
touching it) -- it was already stale/orphaned, not a maintained
"canonical Xeon" file, so this run's overwrite with real Ryzen numbers is
an improvement, not a regression. But the underlying design is a real
cross-host clobbering risk for whichever host runs this script next; if
`placeholder.tex` is ever meant to reflect one specific host's numbers,
`run_table_benchmarks.py`'s `write_tables()` should stop writing to it
unconditionally.

**Confirmed on merge**: pulling in a concurrent i7 campaign produced a real
conflict on this exact file (i7's session ran this same script and
overwrote it with its own numbers). Resolved by keeping this session's
(Ryzen's) version -- it has real Next-Location numbers where i7's had
`n/a`, so it's the more complete of the two, but neither is more
"canonical" than the other. i7's own numbers are not lost: they're
preserved in its proper per-host location,
`results/py312_intel_core_i7_10700_16c/tables/model_generation_table.tex`.

Caught and fixed one self-inflicted mistake before it landed: running
`run_table_benchmarks.py` with the plain `python3` (3.14, this host's
system interpreter, not any project venv) resolved
`build_env_slug()`/`get_default_output_dir()` to a bogus new
`py314_amd_ryzen_9_9950x3d_32c` directory instead of the existing
`py312_...` one -- caught immediately from the printed `output dir:` line,
killed before any real work landed there, and the empty directory was
removed. Always invoke this script with `/home/gustavo/fastmob/.venv/bin/python`
(3.12) on this host, matching the existing label.
