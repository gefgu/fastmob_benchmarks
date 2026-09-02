# generative_models i7-10700 notes

## Table regenerated, safely, without any new benchmark run

`REMAINING_BENCHMARKS_PLAN.md` flagged this as "the messiest suite" and
called out an i7 `recovered/<case>/*.json` tree that looked like it needed
manual consolidation. Investigated before touching anything further (per the
plan's own "audit first" instruction) and found:

**The actual data source this script reads is NOT
`fastmob_benchmarks/benchmarks/generative_models/results/<host>/`.**
`run_table_benchmarks.py`'s `LEGACY_RESULTS_DIRS` points at the *sibling*
`fastmob` repo's own `benchmarks/results/py311_intel_core_i7_10700_16c/` and
`.../py312_intel_core_i7_10700_16c/` directories, merged together (by
`size`, unioning metrics per size -- `py311`'s run has 11 metrics across
3 sizes, `py312`'s has only 2 at 1 size; the merge combines both rather than
one overwriting the other). Those directories already had far more complete
large-scale data than this repo's `recovered/` tree -- I initially wrote a
hand-merge of `recovered/` into this directory before realizing it isn't
even read by the harness, and deleted those files again rather than leave
dead output sitting here.

**What `recovered/<case>/*.json` actually is**: unclear -- possibly output
from an earlier, different interrupted attempt at populating the same
large-scale metrics, predating (or parallel to) whatever produced the
richer data now sitting in `fastmob`'s own `py311`/`py312` result dirs.
Left untouched (not deleted -- could still be useful provenance for
whoever ran it), but confirmed it plays no role in table generation as the
harness is currently written.

**Fix applied**: `python3 run_table_benchmarks.py --tables-from
results/py312_intel_core_i7_10700_16c` (pure regeneration, no computation --
`main()` short-circuits straight to `write_tables()` on `--tables-from`,
never touches `run_suite()`/`GEN_INVOCATIONS`). This replaced the previous
stale `py310`-era table with one built from the real, current `py311`+`py312`
legacy data. Before/after: the old table only reflected the original 8
top-level files; the regenerated one reads the full `py311`+`py312` merge,
which is substantially richer (11 trajectory metrics across 3 sizes from
`py311` alone).

## What's still genuinely `n/a` after regeneration, and why

- **Next-Location (order-2 Markov), all 3 tiers**: `next_location/results/
  raw/` does not exist on this host at all -- not a stale/mismatched
  directory, genuinely never run. This needs an actual next_location suite
  run (fastmob vs HuMobi) before this row can fill in; out of scope for a
  table-regeneration pass.
- **DensityEPR/SpatialEPR at the 10,000-agent tier** (both location counts):
  missing from both `py311` and `py312` legacy sources, for fastmob *and*
  skmob. Not a skmob-can't-handle-this-scale case like
  `density_epr_10000a`/`spatial_epr_10000a` at the *location* axis (see the
  script's own comment on that, a different, already-documented skmob
  scaling limit) -- this is the *agent*-count axis at 10,000 agents, which
  the existing legacy runs simply never measured for either library. A
  genuine gap, not a stale-table artifact.
- **Most skmob memory cells show `X.XX`** (present speed number, missing
  memory): skmob's `*_models_memory_large_scale.json` legacy files exist but
  cover fewer (metric, size) cells than the speed files do on this host --
  same asymmetry noted in the Xeon column of this same table.
