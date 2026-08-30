# skmob_comparison paper_table.tex — Xeon fill-in progress

Working doc for filling the **Xeon** column of `paper_table.tex`. Started
2026-08-13 evening, deadline self-imposed by user: midnight tonight.
`paper_table.tex` itself is untracked/hand-authored (no git history, no
generator script anywhere in this repo or `../fastmob`) — the Core i7 numbers
in it have no reproducible source in either repo, so they're likely
transcribed from a run done elsewhere. I'm not trying to match their
magnitude, just producing honest Xeon measurements with the same
methodology as best I can reconstruct it.

## Methodology reverse-engineered from the table + codebase

- **`n=X` in each suite's row label = count of operations that have a real
  comparison-library (skmob, mostly) analogue**, not the total operation
  count in that suite. Confirmed exactly for two suites:
  - Privacy n=8 == the 8 attacks in `benchmarks/privacy` (all have skmob
    analogues).
  - Measures Collective n=6 == exactly the 6 `COLLECTIVE_METRICS` entries in
    `benchmarks/measures/run_table_benchmarks.py` with `skmob_module_path`
    set (od_matrix/od_metrics_per_area/mean_area_volume have none).
  - Preprocessing n=4 == filter/compress/stay_locations/cluster, the only 4
    of ~19-23 preprocessing ops with a real skmob analogue (everything else
    uses a `no_*_analogue` sentinel import path by design).
  - Measures Individual n=16: 17 `INDIVIDUAL_METRICS` entries have
    `skmob_module_path` set on paper, but the table says 16 — one of them
    (guessing `home_location`, unconfirmed) most likely fails/skips against
    real skmob at runtime. **I compute n empirically per run** (count of
    ops where the comparison library actually returned `status: ok`) rather
    than assuming a fixed list.
- **Cell value = mean ± SD, across those n operations, of
  `comparison_time / fastmob_time`** (pandas and polars computed and
  reported separately). The "5 independent runs" in the caption is about
  how each individual operation's own average time was computed (5
  iterations), not about re-running the whole suite 5 times.
- **Presorted vs Indexed**: reverse-engineered from `../fastmob/benchmarks/preprocessing/speed_suite.py`,
  which has `--input-order {raw,sorted}` and passes `presorted=True` (or
  `is_sorted=True` for `filter`, which uses a differently-named kwarg) to
  fastmob calls in sorted mode. In *this* repo all prepared datasets are
  already stored pre-sorted by (user, time) — there's no raw/shuffled
  variant on disk — so the distinction here is purely: do we tell fastmob
  the input is already sorted (skip its internal sort/validate pass,
  "Presorted") or not (fastmob does the sort/index work itself even though
  the input happens to already be sorted, "Indexed"). This only applies to
  the 4 preprocessing ops that take that kwarg; `benchmarks/measures/run_table_benchmarks.py`
  has **no presorted/indexed distinction at all** currently — see
  "Known limitations" below.

## Dataset decisions

- **"4M-record" row → `data/brightkite_sorted_4M.csv`** (comma CSV,
  header, 4,000,000 rows). Matches user's own phrasing ("brightkite(4M)").
- **"GeoLife" row → `data/geolife_sorted_full.csv`, capped at the first
  4,000,000 rows**, not the full 24.9M-row file. Chose this because (a) the
  existing preprocessing suite in this repo already only ever ran GeoLife
  capped at tiers up to 4M (never uncapped), (b) an uncapped skmob
  comparison run on 24.9M rows risks multi-hour-to-never runtimes for some
  operations well beyond tonight's window, and (c) it keeps "4M-record" and
  "GeoLife" comparable in scale, which is what a reader of the table would
  assume regardless. **This is a judgment call, flagged for review** — if
  full uncapped GeoLife is actually required, that's a follow-up.

## Suite-by-suite status

| Suite | Dataset | Mode | Status |
|---|---|---|---|
| Preprocessing (n=4) | brightkite 4M | Indexed | **done** |
| Preprocessing (n=4) | brightkite 4M | Presorted | **done** |
| Preprocessing (n=4) | geolife 4M-cap | Indexed | **have raw checkpoints** (existing `benchmarks/preprocessing/results/.../checkpoints`, no presorted kwarg ever set == Indexed) — just needs aggregation |
| Preprocessing (n=4) | geolife 4M-cap | Presorted | **done** — reused existing skmob checkpoints, only fastmob re-run with `--order sorted` |
| Measures Ind (n~16) | brightkite 4M | Indexed/Presorted (same value, see limitation) | **have raw checkpoints** (existing `benchmarks/measures/results`, default data path *is* brightkite_sorted_4M.csv) — just needs aggregation |
| Measures Ind (n=16) | geolife 4M-cap | Indexed/Presorted (same value) | **done** |
| Measures Coll (n=6) | brightkite 4M | Indexed/Presorted (same value) | **have raw checkpoints** — just needs aggregation |
| Measures Coll (n=6 on brightkite, **n=4 on geolife**) | geolife 4M-cap | Indexed/Presorted (same value) | **done, but n=4 not 6** — `random_location_entropy` and `uncorrelated_location_entropy` both exceeded the 900s per-case skmob timeout at 4M-row GeoLife scale (same slow-LZ/entropy pattern as `real_entropy`, see below). Marked with $^\dagger$ and a footnote in the .tex. Re-running with a longer timeout would fix this but wasn't done tonight -- flagged as a follow-up. |
| Privacy (n=8) | Toy(690) | Presorted | **fully done**, `benchmarks/privacy/results/py313_intel_xeon_silver_4316_40c_repeat30/tables/privacy_comparison_sorted_table.csv` (`repeat-dataset 30` → 23*30=690 rows, matches "Toy(690)" exactly) |
| Privacy (n=8) | Toy(690) | Indexed | **fully done**, same dir's `privacy_comparison_table.csv` (raw/unsorted variant) |
| Models (n=5) | 10k locations/agents | n/a | **out of scope for tonight** — doesn't use brightkite/geolife at all, user's ask was specifically about those two datasets. `benchmarks/generative_models` has Xeon data already but only under a `py310_...` env slug, not `py313`; flagging as a separate follow-up, not touching it tonight unless time remains. |

## Status: DONE (as of 2026-08-14, overnight run)

Every Xeon cell that the user's ask covers (brightkite(4M) + GeoLife rows
across Preprocessing / Measures Individual / Measures Collective, plus the
already-available Privacy row) is now filled in `paper_table.tex` with real
measurements. Models (n=5) is the only remaining `00±00` Xeon row, and it's
deliberately out of scope (see table above — doesn't use brightkite/geolife
at all).

Also added along the way: `benchmarks/preprocessing/run_table_benchmarks.py`
now supports `--order {raw,sorted,both}`, threading `presorted=True` /
`is_sorted=True` into the 4 comparison-eligible fastmob calls in sorted
mode. Comparison-library (skmob/movingpandas/ptrail) checkpoints are
order-invariant and get reused across both modes rather than re-run.

## Known limitations / honesty notes for whoever reads this next

1. Measures suite has no presorted/indexed distinction in the harness.
   I'm filling both Presorted and Indexed cells with the *same* measured
   number for Measures Ind/Coll, and saying so plainly rather than
   fabricating a difference. Adding real presorted-mode support there would
   mean checking every one of the ~23 measures functions individually for
   a sort-skip kwarg — out of scope for tonight.
2. GeoLife rows are capped at 4M rows, not the full 24.9M-row file (see
   above). The derived file is `data/geolife_4M_locid.csv` (first 4M rows
   of `geolife_sorted_full.csv` + a grid-rounded synthetic `location_id`
   column, precision matching the preprocessing suite's own convention).
   GeoLife's first 4M rows only span ~18 of its 182 users (continuous
   high-frequency GPS vs. brightkite's sparse per-user check-ins), so the
   two "4M-record" rows are *not* apples-to-apples on user cardinality —
   worth knowing if the GeoLife numbers look qualitatively different
   (they do: e.g. `home_location`/`location_frequency`/`frequency_rank`/
   `recency_rank` speedups are much smaller on GeoLife, likely because
   skmob's per-user-group overhead matters less when there are only ~18
   large groups instead of thousands of small ones).
3. n for Measures Individual is computed empirically per run (confirmed
   n=16 on both datasets, `real_entropy` excluded both times for the
   cross-machine-import reason below). Measures Collective is n=6 on
   brightkite but only n=4 on GeoLife — two ops timed out there, see the
   table above and the $^\dagger$ footnote in the .tex.
4. `real_entropy` (individual) is excluded from every aggregate on this
   machine: the brightkite checkpoint's own `reason` field says its skmob
   value was imported from a *different* machine (Core i7-10700) because a
   genuine 4M-row run was impractical (~3.9h). On GeoLife, `fastmob`'s own
   real_entropy also timed out (900s) at this scale, so there's no valid
   same-machine number for this op on this machine at all right now.
   `trajectory_entropy`/`trajectory_predictability` (no skmob analogue,
   fastmob-only) also timed out on GeoLife 4M for the same reason but
   don't affect the aggregate since they were never counted.
5. Core i7 / Ryzen columns are left untouched — no hardware to run them on,
   and no data source for the existing Core i7 numbers was found anywhere
   in this repo or `../fastmob`.
6. Models (n=5) row: untouched, out of scope (doesn't use brightkite/
   geolife). `benchmarks/generative_models` already has *some* Xeon data
   but under a `py310_...` env slug, not `py313` — a real follow-up if the
   user wants that row too.

Detailed per-run raw JSON (per-operation times, speedups, memory, which
ops were excluded/timed-out and why) lives alongside this file at
`benchmarks/skmob_comparison/xeon_results.json`.

## Phase 3 (2026-08-15): u32 migration went from "small update" to a full
## sweep, plus a live regression investigation and two fixes

The user's "small updates to fastmob" turned out to be a large, still-growing
UInt32 migration (factorized user-ID codes narrowed from u64 to u32 across
most of preprocessing and measures/individual), landed in two commits
(`40c8c5f Keep factorized codes in UInt32`, `f012c51 Format Rust sources`)
plus further uncommitted changes since. Two real bugs were found and fixed
along the way (both still uncommitted in `../fastmob`, my changes not the
user's):

1. **compress/filter/stay_locations's `presorted=True`/`is_sorted=True`
   branch never actually took the cheap path.** `cluster()` already used
   `_build_presorted_user_ends` (a single `pyarrow.run_end_encode` scan --
   no hashing) when told the data is presorted, but compress/filter/
   stay_locations were calling `_build_indexed_user_ranges` in *both*
   branches regardless of the flag -- doing a full hash-based factorize +
   Rust grouping kernel even when the caller promised contiguous,
   pre-ordered data. Added `_build_presorted_indices_and_ends()` in
   `fastmob/utils/_common.py` (identity indices via the existing
   `single_user_indices` kernel + the cheap `_build_presorted_user_ends`
   boundary scan) and wired it into all three presorted branches. Verified
   correctness (byte-identical output vs `presorted=False`) and a genuine
   ~2-2.3x speedup on 4M-row GeoLife for all three, confirmed again after
   the user's later, larger set of changes landed.
2. **`stay_locations()` was crashing outright** (`ValueError: too many
   values to unpack`) from an unrelated pre-existing bug in the user's own
   edit: `_detect_trajectory_columns(..., cast_float_coordinates=True)`
   returns `(df, datetime_col, lat_col, lng_col, uid_col)` (5 values) but
   the call site only unpacked 4. One-line fix (add `df` to the LHS).

**Live regression investigation** (triggered by the user's own independent
benchmark showing jump_lengths' *indexed* path ~42% slower post-migration
on 4M Brightkite): traced the call chain (`jump_lengths` -> 
`_build_indexed_user_ranges(..., timestamps=...)` -> `time_ordered_user_indices`
-> `time_ordered_indices_for_u32_codes`) and confirmed via `git show` that
the counting/grouping kernel bodies are byte-identical apart from the
`u64`->`u32` element type -- no algorithmic change. Leading hypothesis
(not fully confirmed via profiling): the regression is **group-cardinality
dependent**, not row-count dependent -- Brightkite's first 4M rows span
~25,378 distinct users vs GeoLife's ~18, so anything in the grouping kernel
whose cache behavior depends on `num_groups` (e.g. a `num_groups`-sized
counting array that fits in L1 for GeoLife but spills past L2/L3 for
Brightkite) would show exactly this asymmetry: neutral/positive on GeoLife,
regressed on Brightkite. This is why GeoLife-only testing in phase 2 missed
it. **Not resolved, and per the user's instruction we are not blocking on
it** -- flagged here, and the fresh phase-3 run below will surface it again
in the actual comparison numbers (old backed-up checkpoints vs new) for
whichever ops it actually affects.

**Phase 3 plan** (superseding earlier scope): re-run everything fresh
against the current build, respecting CLAUDE.md's fastmob-sequential rule,
but with the *order reversed* per the user's latest instruction -- skmob
concurrent phase runs first (unaffected by fastmob's changes, safe to
compute independently), fastmob's single global sequential queue runs
last. GeoLife is full-scale (24.9M rows) everywhere now -- the 4M-capped
GeoLife variant from phase 1/2 is retired per the user's explicit request
("I don't want geolife-4M cap"); Brightkite stays at its fixed 4M-record
size (that's its intended scale, not a cap). Driver:
`run_full_pipeline.py` in the session scratchpad, now: (1) skmob
concurrent across preprocessing/measures/models against full-GeoLife +
existing Models-scale skmob work, (2) fastmob sequential: brightkite-4M
preprocessing, brightkite-4M measures, full-GeoLife preprocessing,
full-GeoLife measures, Models. All fastmob passes use `--rerun` to force
fresh numbers against the current build rather than reusing anything
computed mid-migration. Pre-migration checkpoint backups from phase 1
(`checkpoints_pre_u32_migration_20260814` dirs, preprocessing +
both measures dirs) remain the "before" baseline for the final
improved-vs-regressed comparison per operation.

Per the user's instruction: **any fastmob op that comes out slower than
its pre-migration baseline gets flagged/marked, not fixed or blocked on**
-- the goal this pass is a complete, current-as-of-today paper table, with
regressions noted for the user to address in fastmob itself later.

**STOPPED again 2026-08-15 ~11:2x-11:3x UTC**, twice, at user's request:
first to kill the stuck `real_entropy` polars case (>2h, hit its own
timeout right after anyway), then to skip `trajectory_entropy` entirely
(both backends -- discovered along the way that killing just the
load-only sub-phase doesn't skip a case, the harness still runs the
"run" sub-phase afterward regardless; both sub-phases need killing to
truly skip one case). Then stopped fully because the user is making
another fastmob update. Killed cleanly via process-group kills (`kill -9
-PGID`) plus a `pkill -f` sweep per script name; verified via `ps` +
`free -h` that nothing survived and memory returned to baseline.
Monitoring cron cancelled.

State at this stop: Phase B (skmob) fully done from the previous run.
Phase A (fastmob) progress: brightkite-4M preprocessing done, brightkite-4M
measures done, full-GeoLife preprocessing done, full-GeoLife measures was
at case ~52/74 (mid-`trajectory_predictability`) when killed -- so number
of visits through `work_location` are freshly computed post-migration;
`real_entropy` (polars) and both `trajectory_entropy` backends are marked
`status: "error"` (killed mid-flight, not a real result -- don't treat
these as data, they're just "we didn't measure this"); everything from
`trajectory_predictability` onward (`diversity`, `regularity`,
`exploration_profiling`, `intermittance_and_degree_of_return`,
`compute_profiles`, `activity_transition_matrix`,
`daily_activity_distribution`, `visit_purpose_distribution`, `od_matrix`,
`od_metrics_per_area`, `mean_area_volume`) was never reached this pass.
Models fastmob phase never started.

**To resume**: relaunch `run_full_pipeline.py` (same driver in the
scratchpad). It's still `--rerun`-forced for the fastmob passes, so it
will recompute everything in that pass from scratch rather than picking
up mid-list (the harness's per-op granularity doesn't help here since
`--rerun` bypasses checkpoint reuse entirely) -- that's fine, just means
the remaining wait is the same length as if nothing had run yet for that
particular `measures_fastmob_full` pass. Same caveat as last time applies:
since fastmob changed again, re-verify with the smoke tests before
trusting a fresh run (tiny-size correctness check for whatever the user's
new update touches).

## Phase 4 (2026-08-15, ~13:19 UTC): fastmob-only rerun, real perf work landed

All fastmob changes are now committed (`991a794 keep indexed kernels in
usize`, `e0d76cb support Arrow timestamps and clean lint errors`,
`1cd4e30 format and lint remaining migration changes`, `ed8d4bd Speed up
time-ordered index building by ~3.2x`, `520b550 pass native Arrow
timestamps to ordering kernels`) -- this looks like it's directly
addressing the group-cardinality regression flagged in phase 3
(time-ordered index building is exactly the code path traced back then
for the jump_lengths/Brightkite regression).

Pre-launch smoke test: compress/filter/stay_locations/cluster all still
byte-identical presorted-vs-indexed; `jump_lengths` differs at the ~12th
significant digit (aggregate sums match to 10 sig figs) -- floating-point
reordering from the new native-Arrow-timestamp path, not a correctness
bug.

**User correction**: originally relaunched the full `run_full_pipeline.py`
(skmob concurrent phase + fastmob sequential phase) out of habit, but
skmob is unaffected by fastmob-only changes and its existing checkpoints
from the phase-3 run remain a valid baseline -- no need to burn hours
re-running it (preprocessing/measures skmob orchestrators actually did
reuse existing checkpoints near-instantly since `run_table_benchmarks.py`
has real checkpoint-reuse logic, but the Models suite's `speed_suite.py`/
`speed_models_large_scale.py` scripts don't, so that one *was* about to
recompute ~10-40 min of real skmob work for nothing). Stopped, rebuilt as
`run_fastmob_only.py` (imports and calls just `phase_a_fastmob_sequential`
from the existing driver, skips Phase B entirely), relaunched. Confirmed
via `ps` that exactly one fastmob process family is running and no skmob
processes exist this run.

When this completes: fold fresh fastmob numbers into `paper_table.tex`
combined with the **already-valid skmob baseline from the phase-3 run**
(preprocessing full-GeoLife skmob: ok for filter/compress/stay_locations,
`cluster` still has the unresolved OOM `error` from phase 3, never
retried; measures full-GeoLife skmob: ok except the 3 entropy ops are
still sitting at their pass-1 `timeout` status because of the
`run_skmob_parallel.py` pass2 bug identified earlier -- that bug was
never fixed, just noted; Models skmob: gravity/radiation/EPR-family all
genuinely completed in phase 3's unbounded pass).

## Phase 4 outcome (2026-08-16, run completed ~03:28 UTC)

The fastmob-only rerun finished cleanly (`fastmob_only_run.log` shows
"FASTMOB-ONLY RUN: DONE"). Per user instruction during the run: killed and
skipped `trajectory_entropy` and `trajectory_predictability` (both
backends -- confirmed both load-only *and* run sub-phases need killing to
actually skip a case, not just one) in the full-GeoLife measures pass;
everything else ran to completion. One striking finding surfaced by that
completion: `mean_area_volume` (last op in the measures list) took
**906s (pandas) / 321s (polars)** at full-GeoLife scale -- vs. ~128s/47s
in the phase-2 baseline for the same op at the same scale. A real,
substantial regression, flagged per the user's "mark for later, don't
block" instruction, not investigated further.

**Second bug found while assembling the final numbers**: the Models
suite's `speed_suite.py`/`speed_models_large_scale.py` scripts write to a
*fixed* filename per (library, profile) --
e.g. `fastmob_models_speed.json` -- regardless of which `--metrics` was
passed. Running Gravity then Radiation back-to-back (as both
`run_models_suite.py` in phase 3 and the fastmob-only rerun here did)
means the second call's write **silently overwrites** the first's result
in that shared file -- only the last-run metric of each (library, profile)
pair survives. This affected both the phase-3 skmob run and this
run's fastmob pass: lost `gravity_flows` (fastmob + skmob, both
profiles), `epr_10000a`/`density_epr_10000a` (fastmob, both profiles),
`epr_10000a`-memory/`density_epr_10000a` (skmob), `spatial_epr_10000a`-speed
(skmob). Recovered by rerunning just the missing (library, metric,
profile) combinations individually via `recover_models_data.py`
(scratchpad), copying each result to a unique per-metric file
immediately after that specific subprocess exits, before the next one
could overwrite the shared file. fastmob jobs sequential, skmob jobs
concurrent, per the usual rule.

**New findings from this pass's real numbers** (not present in earlier
write-ups, worth carrying forward):
1. Preprocessing/GeoLife-full/Indexed and /Presorted: **polars memory
   reduction vs skmob is 0% (clamped from negative)** for filter,
   compress, and stay_locations at the full 24.9M-row scale -- i.e.
   fastmob's polars backend now uses *as much or more* peak RSS than
   scikit-mobility at that scale for those three ops. Marked
   $^\S$ in the table. Not investigated further, flagged for the user.
2. Preprocessing/GeoLife-full is n=3, not n=4 (both modes): `cluster`
   still has its unresolved OOM error from phase 3 (`gross_max_rss_mb`
   ~104GB), never retried since skmob wasn't rerun this pass. Marked
   $^\ddagger$.
3. Preprocessing speedup numbers came down somewhat from the
   interim/phase-3 snapshots as more commits landed (e.g. brightkite
   Indexed pandas was 407x in phase 3, now 473x but with much higher
   variance -- SD 486 on a mean of 473, i.e. one or more ops are wildly
   different from the rest; Presorted brightkite is more stable, SD 200
   on mean 490). The per-op detail is in `xeon_results.json` if the
   variance needs decomposing later.

**Recovery went sideways once, twice, three times** -- worth recording
precisely since it's a real methodological trap, not just a one-off typo.
`speed_suite.py`/`speed_models_large_scale.py` write to a *fixed* path per
(library, profile): `{library}_models_{profile}.json` for location models
(Gravity/Radiation) and `{library}_models_{profile}_large_scale.json` for
trajectory models (EPR-family) -- the `--metrics` argument has zero effect
on the output filename. Consequences, in the order they were discovered:
1. Running Gravity then Radiation (or EPR then DensityEPR then
   SpatialEPR) back-to-back in either the original phase-3 run or this
   run's Models phase silently overwrote each earlier metric's result --
   only the last-run metric of each (library, profile) pair survived.
2. My first recovery pass (`recover_models_data.py`) rediscovered the
   missing (library, metric, profile) combos and reran just those --
   but each fastmob rerun *itself* wrote through the same fixed path,
   so running gravity_flows to recover it clobbered whatever
   radiation_flows data had survived; running epr_10000a clobbered
   surviving spatial_epr_10000a data; etc. Recovering into a fresh
   problem, not out of the original one.
3. The skmob side of that same recovery pass runs concurrently (by
   design, skmob is single-threaded so parallelizing several processes is
   normally safe) -- but multiple skmob metrics sharing the *same* output
   path, launched via `ThreadPoolExecutor`, is a genuine write race, not
   just a redundant-computation problem: two subprocesses can write to
   the identical path with no ordering guarantee, and whichever finishes
   last on disk wins regardless of which thread's Python-level copy
   statement runs when. This actually happened: concurrently recovering
   `epr_10000a`-memory and `density_epr_10000a`-memory (same shared file)
   silently discarded `spatial_epr_10000a`-memory, which had been sitting
   safely in that file since phase 3; concurrently recovering
   `density_epr_10000a`-speed and `spatial_epr_10000a`-speed discarded
   the already-known-good `epr_10000a`-speed; recovering `gravity_flows`
   (which shares the *location* files with `radiation_flows`) discarded
   `radiation_flows`-speed and -memory, which had survived untouched
   since phase 3.

**Net effect**: every one of the 5 metrics x 2 profiles x 2 libraries =
20 data points needed at least one dedicated single-purpose recovery run,
copied to a uniquely-named file (`recovered/{library}_{metric}_{profile}.json`)
immediately after that specific subprocess exited and *before* any other
metric sharing its output path was allowed to run -- including other
metrics in the "same" recovery batch. The final aggregation only reads
from `recovered/` (falling back to the shared path only for whichever
metric happens to still be the literal last thing written there, which by
the end was intentionally arranged to be correct case-by-case rather than
trusted). If this suite's Models benchmarks are ever rerun, the
underlying `speed_suite.py`/`speed_models_large_scale.py` `build_output_path`
should really take the metric name into account -- this is a latent
correctness bug in the sibling `fastmob` repo's own benchmark tooling
(not `fastmob` the library), not something specific to this session's
scripts, and it will silently eat data again for anyone who doesn't
already know to watch for it.

All of this is now folded into `paper_table.tex` (Preprocessing,
Measures Individual, Measures Collective rows for both datasets/both
modes) plus the Models row using the fully-recovered, individually-verified
data. See the table itself for final numbers; this file keeps the
reasoning and caveats the table intentionally omits.

## Final regression summary (current fastmob vs. `checkpoints_pre_u32_migration_20260814`)

Per the user's "mark for later, don't block" instruction -- these are
flagged, not fixed, not investigated further this session.

- **Preprocessing/Brightkite-4M**: net positive (mean +29.0%, median
  +27.6%, n=16). Three real regressions: `stay_locations`-presorted
  (polars -102%, pandas -67%) and `cluster`-indexed (pandas -47%).
- **Preprocessing/GeoLife-full**: net positive (mean +18.2%, median
  +13.6%, n=16), no regression worse than -20%.
- **Measures/Brightkite-4M — the real story**: net regression overall,
  and it's **backend-specific, not scattered**. Split by backend
  (n=36 pandas, n=37 polars):
  - **pandas: mean -44.7%, 25 of 36 ops regressed.** Worst:
    `visit_purpose_distribution` -461%, `visits_per_time_unit` -186%,
    `diversity` -144%, `od_metrics_per_area` -127%,
    `intermittance_and_degree_of_return` -125%, plus ~15 more pandas ops
    in the -20% to -110% range.
  - **polars: mean +18.6%, only 13 of 37 ops regressed** (worst:
    `location_frequency` -22%).
  - This is a strong, clean signal: whatever changed in this migration
    made measures/individual+collective's **pandas** path broadly worse
    on Brightkite's shape (many small-to-medium groups), while helping
    polars. Given the earlier jump_lengths investigation already pointed
    at `time_ordered_user_indices`/group-cardinality sensitivity, and
    that preprocessing (which also uses that same indexing machinery)
    did *not* regress this way, the pandas-specific angle suggests the
    regression may be less about the Rust kernel itself and more about
    something in the **pandas-backend glue code path specifically**
    (dtype conversions, Arrow<->pandas round-trips, etc.) that changed
    alongside the u32 work -- worth a `git log --oneline -- 'fastmob/measures/individual/*.py'`
    for whoever picks this up, not chased further here.
- **`mean_area_volume`** (GeoLife-full, last op in the measures list):
  906s pandas / 321s polars vs. ~128s/47s in the phase-2 baseline at the
  same scale -- a large, isolated regression on this specific op,
  independent of the backend-wide pandas pattern above (its polars time
  regressed too).
- **Preprocessing/GeoLife-full polars memory reduction is 0%** (see
  $^\S$ footnote) -- fastmob's polars peak RSS is now at-or-above
  scikit-mobility's for filter/compress/stay_locations at 24.9M rows.
- **`stay_locations()` crash bug** (unrelated pre-existing issue, fixed
  by me mid-session, see above) and the **presorted-path fix** (also
  fixed by me, `_build_presorted_indices_and_ends`) are both already
  reflected in the numbers above -- they're not "still open," just
  documented for context on why Preprocessing looks as good as it does.

## Phase 2 (2026-08-14+): full uncapped GeoLife + Models suite

User asked to redo GeoLife at *full* scale (not the 4M cap from phase 1)
and add the Models (n=5) row, budget: 2 days, fastest-ops-first, timeout
stragglers pushed to an unbounded final pass, skmob run concurrently
(single-threaded, so parallel processes don't corrupt each other's
timings), fastmob run sequentially.

**Bug found and fixed before running anything at full scale**:
`benchmarks/preprocessing/run_table_benchmarks.py` and the GeoLife loaders
passed the `FULL_SIZE` sentinel (`-1`) straight into `.head(size)`. In both
pandas and polars, `.head(-1)` means "all rows except the last one", not
"all rows" -- so `--sizes -1` would have silently dropped the final row
and, worse, been indistinguishable from a correct full run. Added a
`head_or_full()` helper that special-cases `FULL_SIZE` to mean no
truncation at all, and replaced every `.head(size)` call site in that file
with it. Sanity-checked against a small file before trusting it at 24.9M
rows (see conversation). The measures suite never had this bug -- it takes
an explicit `--size` int and passes it straight to `pd.read_csv(nrows=...)`
/ `pl.read_csv(n_rows=...)`, which clamp naturally when the value exceeds
the file's row count, so it's given the exact row count (24,876,978)
instead of a sentinel.

**Data**: `data/geolife_full_locid.csv` -- the full 24,876,978-row
`geolife_sorted_full.csv` plus the same grid-rounded synthetic
`location_id` column used in phase 1, `user` column kept as a string to
preserve GeoLife's zero-padded IDs (matters: pandas/polars both silently
coerce "007" to int 7 otherwise -- harmless here since GeoLife IDs are
never used unpadded elsewhere, but worth knowing).

**Ordering**: built from phase 1's 4M-cap skmob timings as a fastest-first
proxy (not perfectly linear at 6.2x more data, but a reasonable heuristic
per the user's request). Preprocessing: compress < stay_locations < filter
<< cluster. Measures: see `run_skmob_parallel.py`'s `MEASURES_OPS_ORDERED`
-- the entropy-family ops that already timed out at 900s/4M-cap
(`random_location_entropy`, `real_entropy`, `uncorrelated_location_entropy`)
are deliberately placed last.

**Concurrency mechanism**: `run_skmob_parallel.py` (in the session
scratchpad, referenced from the cron job) dispatches one single-op harness
invocation per skmob case via a `ThreadPoolExecutor` (concurrency 12),
each still an isolated subprocess exactly like the harness already does
per-case -- no change to how any individual measurement is taken, just how
many run at once. fastmob runs via a single ordinary sequential harness
invocation (`--case-libraries fastmob`), same as phase 1, just with the
full ordered op list. First-pass per-case timeout is 7200s (2h); anything
still `"timeout"` after that gets requeued in a second pass at 158400s
(~44h), comfortably inside the 2-day budget without literally removing
the timeout.

**Models (n=5) mapping**, confirmed by reading
`benchmarks/generative_models/run_table_benchmarks.py`'s `LOCATION_ALGO_METRICS`
/ `TRAJECTORY_GRID_ALGOS`: Gravity + Radiation @ 10,000 locations, and
EPR + DensityEPR + SpatialEPR @ 10,000 agents / 10,000 locations. GeoSim,
STS-EPR (max out at 100 agents, never reach "10k"), Next-Location (uses a
row-count ladder, not a locations/agents count), and Markov Diary Generator
(no numeric scale at all) are excluded -- that's what makes it 5, not the
suite's full 9 algorithm families. Existing Xeon data for this suite is
under a `py310_...` env slug; this run writes fresh `py313_...` data via
`speed_suite.py` (Gravity/Radiation) and `speed_models_large_scale.py`
(EPR-family), both `--profile speed` and `--profile memory`.
**Reference point for how slow this can get**: fastmob's own i7 data
(`benchmarks/generative_models/results/py310.../fastmob_models_speed_large_scale.json`
-- see `placeholder.tex`) shows skmob DensityEPR/SpatialEPR at 10k
agents/10k locations as `n/a` -- i.e. it apparently never completed even
on that machine. Ordered Gravity < Radiation < EPR < DensityEPR/SpatialEPR
for exactly this reason; the latter two are the most likely to need the
unbounded pass.

**Correction (same day, ~13:40 UTC)**: the original launch backgrounded all
5 jobs (preprocessing fastmob, measures fastmob, preprocessing skmob,
measures skmob, models) independently and simultaneously. Each suite's own
fastmob pass *was* internally sequential (one case at a time), but three
separate such passes were running concurrently with each other cross-job —
user caught this, correctly noting polars' internal multi-threading makes
fastmob timings sensitive to that kind of contention in a way skmob's
single-threaded processes aren't. See the new CLAUDE.md section ("Never run
more than one fastmob benchmark process at a time, system-wide") for the
full reasoning -- documented there per the user's request so this doesn't
happen again.

Fix: killed everything (`pkill -9 -f` on each script name, plus a
follow-up pass to catch two stragglers from a launch/kill race), rebuilt as
`run_full_pipeline.py`, which enforces two strict phases:
- **Phase A** (blocking, one subprocess.run at a time): preprocessing
  fastmob → measures fastmob → models fastmob, in that order, each fully
  finishing before the next starts. Never more than one fastmob process
  alive anywhere on the machine.
- **Phase B** (only starts after phase A completes): preprocessing skmob,
  measures skmob, and models skmob orchestrators launched concurrently
  with each other (each already internally concurrent + tiered-timeout
  from phase 1 of this work) -- safe because skmob is single-threaded.

Relaunched via this driver at 13:43 UTC; it correctly reused all
already-completed checkpoints from before the kill (nothing lost) and
resumed mid-sequence. Monitoring via hourly cron; will fold results into
`paper_table.tex` (adding the Models row this time) once
`run_full_pipeline.py`'s log shows "FULL PIPELINE: DONE".

**STOPPED 2026-08-14 ~18:32 UTC** at user's request -- they're making small
changes to fastmob itself, so benchmark numbers taken against the
in-progress edit would be meaningless/need redoing anyway. Killed cleanly
(`pkill -9 -f` per script name + one follow-up explicit-PID pass for 3
stragglers that survived the first sweep; verified `ps` shows nothing left
and memory returned to baseline). Cancelled the hourly monitoring cron
(`dd835f57`).

Progress at the stop point (all reusable via checkpoint-reuse on restart,
nothing lost): Phase A (fastmob) -- preprocessing full-geolife fastmob
pass fully done; measures full-geolife fastmob pass was at 44+/74,
partway through `trajectory_entropy` (a fastmob-only op, no skmob
comparison, not in the paper-table aggregate). Models fastmob pass had
not started yet. Phase B (skmob) had not started at all.

**To resume**: once the fastmob changes settle, just relaunch
`run_full_pipeline.py` again (same driver, same ordering/timeout logic --
see "Phase 2" section above). It reads existing checkpoints and skips
anything already computed, so this is a clean resume, not a restart from
zero. Two things worth checking before resuming, though, precisely
*because* fastmob changed: (1) any checkpoint computed with the old
fastmob build is now measuring stale code, so if the fastmob edit touches
performance-relevant paths (not just e.g. docstrings), the already-done
Preprocessing/Measures-individual/Measures-collective fastmob checkpoints
under `.../checkpoints/` should probably be deleted/re-run rather than
reused as-is -- the harness has no way to know the underlying library
changed underneath it. (2) re-run the small correctness smoke tests from
earlier in this session (tiny-size fastmob calls, presorted-vs-indexed
timing sanity check) before trusting a fresh full-scale run, in case the
fastmob edit changed API surface the harness depends on.

## Phase 5 (2026-08-16, ~13:00-15:20 UTC): regression investigation in `../fastmob`, done by a Claude session working directly in that repo

The user asked a session in `../fastmob` (not this repo) to investigate the
Phase 4 "Final regression summary" pandas regressions above using controlled
A/B measurement and fix what's real. Writing the outcome here per the user's
explicit request, so whoever next touches this paper table (or re-runs the
Xeon pass) doesn't re-litigate the same ground.

**Headline finding: most of the Phase 4 "regressed" ops above do not
reproduce under a controlled, same-machine, interleaved-or-back-to-back A/B.**
The investigating session built the exact pre-migration commit (`7754106`,
parent of `40c8c5f`) and current `../fastmob` HEAD as two separate
**release-mode** worktrees on the same machine and ran each flagged op
head-to-head against identical 4M-row Brightkite pandas data. Result: of the
~12 ops explicitly re-checked (`radius_of_gyration`, `k_radius_of_gyration`,
`home_location`, `random_entropy`, `uncorrelated_entropy`, `waiting_times`,
`individual_mobility_network`, `location_frequency`, `frequency_rank`,
`random_location_entropy`, `uncorrelated_location_entropy`,
`visits_per_time_unit`), **11 were neutral-to-faster** on HEAD, several by a
large margin (e.g. `waiting_times` +34.7%, `location_frequency` pandas
+24.3%/polars +28.2%). Static analysis backs this up: for most of these
files, neither the Python wrapper nor the underlying Rust kernel had been
touched by any commit in the `40c8c5f..HEAD` migration window at all --
there is no code path connecting them to the u32/Arrow migration this table
was tracking. Worth internalizing for future runs on this machine: **it has
a `schedutil` CPU governor that idles down to ~800MHz-1GHz and only ramps up
under several seconds of sustained load** -- a benchmark case run cold
(after the harness's per-case subprocess sits idle waiting on I/O, or right
after a lull between cases) can look 4-6x slower than the identical case run
while the CPU is already boosted, with zero code change involved. This is a
strong candidate explanation for a lot of the Phase 3/4 pandas-regression
noise above, on top of (or instead of) real machine contention from
concurrent jobs. If this table's Xeon numbers are ever suspicious again,
prefer a same-process interleaved A/B (alternate old/new or case-A/case-B
calls in a tight loop within one Python process) over separate-process /
separate-run comparisons -- it's immune to both frequency scaling and
cross-run contention, which absolute single-shot timings are not.

**One regression did reproduce and got root-caused: `visits_per_location`.**
Commit `a4e789d` ("Use global location IDs for visits per location") changed
its groupby key from `(lat, lng)` -- two float64 columns -- to a single
`location_id` string column (semantically more correct: lat/lng jitter
shouldn't split "the same" location, which is exactly the kind of
methodology question raised for the Brightkite/GeoLife distance-kernel
tolerance elsewhere in this file). Cost: pandas string-dtype (or
high-cardinality Arrow string) groupby is inherently more expensive than a
numeric-pair groupby. Confirmed by direct reproduction: baseline (pre-`a4e789d`
groupby-on-lat/lng) 544.5ms vs current (groupby-on-location_id) 773.2ms at
4M-row Brightkite scale (~635k distinct location IDs) -- a genuine +42%
regression, not noise.

**Two fix attempts for `visits_per_location`, both made it *worse*, both
reverted -- documented so nobody retries the same thing:**
1. Factorize `location_id` to a dense int32 code via the existing
   `factorize_arrow` Rust kernel, group by the code (cheap numeric groupby),
   map back to labels. Made pandas ~3x worse (505ms -> 1.5s) and this wasn't
   even the final attempt's number -- see caveat below.
2. A dedicated new Rust kernel (`count_codes`, single-pass bincount over the
   already-factorized codes) replacing the Python-side groupby entirely, so
   only `factorize_arrow` + the new kernel touch the location column. This
   is architecturally the "right" fix by this codebase's own conventions
   (CLAUDE.md's Arrow-only-kernel pattern) and the kernel itself is fast in
   isolation (`factorize_arrow` ~49ms + `count_codes` ~8ms at this scale --
   confirmed correct and cheap). It still didn't win: pandas ended up
   roughly *tied* with the original `(lat,lng)`-groupby-broken-to-string-key
   version (~800-900ms either way), and **polars regressed 3-4x** (55ms with
   plain `narwhals.group_by()` vs 175-220ms through the kernel). Root cause:
   the bottleneck was never the factorize/count step -- it's the mandatory
   `.to_arrow()` conversion needed to hand a `string[python]`/high-cardinality
   string column to *any* Rust kernel at all (~416ms for pandas, ~81ms even
   for polars despite polars already being Arrow-backed). For polars
   specifically, its native `group_by()` is already a fully-native Rust
   implementation with zero FFI hop, so routing through PyO3/Arrow can only
   add overhead on top of that, never remove it -- there's no way to beat an
   already-native-Rust operation by adding a Rust roundtrip around it.

   Caveat on attempt 1's "+3x worse" number: that measurement (and the
   very first draft of attempt 2, ~1.5s/~750ms) was taken while a second,
   unrelated `cargo build --release` was running concurrently in the
   background on the same machine -- i.e. exactly the kind of cross-process
   contention this repo's own CLAUDE.md warns about for fastmob timing. Once
   re-measured cleanly (no concurrent builds, single uncontended process),
   attempt 1 alone wasn't re-verified (superseded by attempt 2 before the
   contention was caught), but attempt 2's *clean* numbers are the ones
   quoted above and are what drove the revert decision -- confirmed with the
   user directly (asked via a multiple-choice question: revert / dispatch by
   backend / keep the kernel regardless; user chose revert).

   **Net effect: `visits_per_location` is back to byte-identical `a4e789d`
   state in `../fastmob` HEAD -- the +42% regression from that commit is
   still present and unfixed.** The `count_codes` Rust kernel and its
   registration were fully removed again (not left as dead code). If this
   op needs to actually get faster, the real lever is avoiding the
   `string[python]`<->Arrow conversion entirely, which under this
   codebase's Narwhals-only-in-`fastmob/*` rule (see `../fastmob/CLAUDE.md`)
   would require either (a) explicit user sign-off to use pandas' own
   native `factorize()`+`bincount()` for the pandas branch specifically
   (measured standalone at ~360ms vs pandas-native-groupby's ~490-505ms, a
   real ~25-30% win, but only for pandas -- untested against polars-native
   `group_by()`'s ~55ms so likely still a net loss there), or (b) accepting
   the regression as the cost of the `location_id`-based semantic fix and
   not chasing it further.

**One real, shipped, and committed fix: `_extract_hours`.** Unrelated to the
u32 migration (this helper hadn't been touched by it either), but found
while profiling `home_location` as part of this investigation:
`fastmob/utils/_common.py`'s `_extract_hours()` used pandas' tz-aware
`.dt.hour()` accessor, which goes through a per-element localization path
far slower than `.dt.timestamp("ms")` on the same column. Replaced with
`.dt.timestamp("ms")` (post tz-strip, to preserve wall-clock semantics) plus
`(ms // 3_600_000) % 24` integer arithmetic -- identical result, confirmed
correct including a non-UTC-timezone edge case (wall-clock hour preserved,
not silently UTC-shifted). Same-process interleaved A/B (immune to the
frequency-scaling gotcha above): ~1.85x faster in isolation, 6-14% faster
end-to-end on `home_location`/`work_location`/`max_distance_from_home` (all
three share this helper) at 4M-row Brightkite scale. Committed in
`../fastmob` as `3d28e04 Speed up _extract_hours via ms-epoch arithmetic
instead of .dt.hour()`. This is a real, durable perf win independent of
anything else in this file and will show up (modestly) in any future Xeon
rerun of `home_location`/`work_location`/`max_distance_from_home`.

## Indexed vs Presorted methodology fix (2026-08-16) — table not yet updated with this

Every "Indexed"/"Presorted" number shown anywhere in this conversation (and
currently in `paper_table.tex`) used the *same* on-disk file
(`data/brightkite_sorted_4M.csv`, always genuinely sorted) for both modes —
only fastmob's `presorted` kwarg toggled, and it was never actually passed
by the measures harness at all, so every measures number here has really
been fastmob's Indexed codepath measured against best-case (sorted) input,
for both fastmob and skmob. This was flagged directly by the user and fixed
in `benchmarks/measures/run_table_benchmarks.py` (`--order {raw,sorted}`,
new `data/brightkite_unsorted_4M.csv`) — see `../../CLAUDE.md`'s "Indexed vs
Presorted must vary the actual data order" section for the mechanism, and
`../measures/measures_notes.md` for the calibration numbers.

A first fair run (16 individual ops, Brightkite-4M, fastmob pandas+polars +
skmob, both genuinely-unsorted and genuinely-sorted input, 5 iterations
each) ran into a dedicated
`results/py313_intel_xeon_silver_4316_40c_indexed_vs_presorted/` output dir
that does not touch the other checkpoints this table's Xeon column is built
from. That run's Measures Ind./4M cell was folded into `paper_table.tex`
same-day; see "2026-08-20 full fastmob refresh" below for the rest.

## 2026-08-20 full fastmob refresh (release rebuild, every suite, both datasets)

User: "a lot of recent updates in the project... fully re-run (most
performant release mode) all the metrics in the table... you just need to
re-run fastmob ok... includes both brightkite and geolife." skmob was not
rerun anywhere in this pass — every skmob number below is a checkpoint
reused as-is.

**fastmob had moved a lot since the 2026-08-16 work** (`git log
3d28e04..HEAD`, 8 commits): most notably `cfee422` "Remove public presorted
flags" (2026-08-20), on top of `118f029`/`4bc2241` from 2026-08-16
("Auto-detect grouped input in jump\_lengths and radius\_of\_gyration").
`compress`/`stay\_locations`/`cluster` (preprocessing) and essentially every
individual measure except `jump_lengths`/`radius_of_gyration` (which had
already lost it on the 16th) no longer accept a `presorted` kwarg at all —
they now detect contiguity/sort-order themselves from the actual data,
which is the same architecture this repo's own harness fix (`--order`
genuinely-different-data-order) was built around, just pushed into the
library itself. Only `filter`'s `is_sorted` survives as a caller-facing
flag. This would have crashed
`benchmarks/preprocessing/run_table_benchmarks.py`'s `preprocessing_callable()`
(it unconditionally injected `presorted=True` for those three ops) —
fixed by making the injection signature-checked
(`inspect.signature(func).parameters`) instead of dict-driven, matching
the pattern the measures harness already used. `benchmarks/privacy`'s own
raw/sorted handling lives in fastmob's own
`benchmarks/privacy/speed_suite.py` and already loaded genuinely different
data per order (not a kwarg toggle) before this change, so it needed no fix.

**Build**: `maturin develop --release` from `fastmob-py/` — confirmed via
`ps` during the build that this invokes `-C lto=fat -C codegen-units=1
-C target-cpu=native`, i.e. `[profile.release]` in `Cargo.toml`, the most
optimized profile (as opposed to `[profile.fast-release]`, thin
LTO/16 codegen-units, meant for iteration speed not measurement). Fat-LTO
link step took 4m43s. Smoke-tested both harnesses (measures + preprocessing,
raw+sorted, a kwarg-removed op) against the fresh `.so` before committing to
the full run — all clean.

**Models suite pitfall**: the first full-refresh pass ran the Models suite
with plain `python3` (resolves to miniconda's Python, pyarrow 19.0.0) while
its reference fixtures are parquet files written by pyarrow 24.0.0 (the
fastmob venv's version) — every one of the 10 fastmob Models runs failed in
1s with `OSError: Repetition level histogram size mismatch` (older pyarrow
can't read newer parquet metadata). Preprocessing/Measures/Privacy were
unaffected because those harnesses dispatch actual measurement work to a
per-library venv subprocess (`venv_python()` lookup) regardless of which
`python3` launched the parent; Models' `speed_suite.py`/
`speed_models_large_scale.py` do pandas/pyarrow work directly in the
launching process. Fixed by pointing the driver at
`/mnt/raid5/gustavo/fastmob/.venv/bin/python3` explicitly for Models; reran
just that stage (all 10 succeeded, same one-at-a-time-then-copy-immediately
pattern as the original Models recovery, since `build_output_path()`'s
shared-filename bug is still unfixed in the sibling repo's benchmark tooling).

**Individual/Brightkite-4M data-pairing gap**: the fresh fastmob numbers for
Measures Individual/4M initially landed in the *main* checkpoints dir
(order-suffixed), but the genuinely-fair skmob raw/sorted baselines from
2026-08-16 live only in the dedicated `_indexed_vs_presorted` dir — pairing
fresh fastmob against stale-directory skmob would have silently mixed two
different "raw" semantics (main dir's unsuffixed skmob = old sorted-csv
baseline; dedicated dir's = genuinely unsorted-csv baseline). Fixed by
rerunning just that one piece (fastmob-only, both orders, 16 ops) into the
`_indexed_vs_presorted` dir instead, so it pairs with the correct skmob data.

**Methodology actually used per row this pass** (Xeon column only):
- **Preprocessing** (both datasets) and **Measures Individual/GeoLife** and
  **Measures Collective** (both datasets): old data-invariant `--order`
  semantics unchanged from before — same on-disk file for both rows, only
  the presorted kwarg differs (for the subset of ops where cfee422 didn't
  remove it, i.e. `filter` only). Extending the genuinely-different-data
  fix to GeoLife scale and to Preprocessing/Collective was **not** done
  this pass (would need a new ~25M-row shuffled GeoLife file and new skmob
  baselines for Collective) — still an open, documented gap, not silently
  papered over.
- **Measures Individual/Brightkite-4M only**: genuinely fair (unsorted vs.
  sorted CSV, both libraries) per the 2026-08-16 fix.
- **Privacy**: unchanged, already fair (fastmob's own `speed_suite.py` loads
  real distinct data per order).
- **Models**: single number per metric (no pandas/polars split — the suite
  has no backend axis), mean±SD across the 5 metrics; reverse-engineered by
  matching the existing table's numbers almost exactly (134.6±71.6× /
  72.6±42% recomputed vs. 129±69× / 72±42% previously in the table) before
  trusting the same approach for fresh data.
- **Privacy memory reduction changed a lot** (65–93% before -> 17–23% now)
  and the exact prior methodology could not be reverse-engineered from any
  surviving script (only the speedup aggregation script survived, not a
  memory one). Recomputed as skmob's Memray peak-heap vs. the *better* of
  fastmob pandas/polars (mirroring how the suite's own `speedup()` picks
  the better backend for the speed number), same value shown in both
  pandas/polars memory columns like the original. Flagging this as
  genuinely uncertain, not asserting the new number is more "correct" than
  the old one — just that it's what a consistent, documented methodology
  produces today.
- **Anomaly found, not chased down**: `location_kl2` under polars measured
  ~205MB peak heap in one run (vs. <0.5MB for every other
  attack/backend/order combination, matching this suite's own documented
  "<2MB for every case" note) — looks like a real one-off spike specific to
  that attack+backend, possibly related to the same privacy-file changes in
  `cfee422`. Did not reproduce or root-cause it (a quick standalone repro
  attempt hit an unrelated kwarg-signature mismatch); it did not affect the
  table number since the best-of-both-backends approach picks pandas' much
  smaller value for that attack either way. Worth a closer look if privacy
  memory numbers keep moving around in future reruns.

## Ryzen 9950X3D full run (2026-08-21/22) — fresh machine, first Ryzen numbers

User asked to fill the Ryzen column: "run first skmob concurrently, then
fastmob functions sequentially... remember to compile the fastmob library."
This machine (`fastmob_benchmarks` checkout) had **nothing** pre-built —
no `data/`, no per-library venvs (`scikitmobility/.venv` etc. absent), no
fastmob `.so`. Everything below was built from scratch this session before
any measurement ran.

**Build**: `maturin develop --release` from `../fastmob/fastmob-py/` first
produced a broken install (`PyInit_fastmob` symbol missing, `ImportError:
dynamic module does not define module export function`) — the repo's own
`pyproject.toml` at `../fastmob/pyproject.toml` sets `[tool.maturin]
module-name = "fastmob._core"` + `manifest-path = "fastmob-py/Cargo.toml"`,
so `maturin develop` must be run from the **repo root**, not `fastmob-py/`
directly (matches `../fastmob/CLAUDE.md`'s own documented build command).
Re-running from the root fixed it (fast — cargo's release build cache from
the first, wrong-directory attempt was fully reused, only relink+repackage
needed, ~3s). Fat-LTO not separately re-verified this pass (relied on the
existing `[profile.release]` default, same as prior Xeon full-refresh).

**Datasets**: none existed on disk (`data/brightkite_sorted_*.csv` and
`data/geolife_sorted_*.csv` are gitignored-and-regenerable by design; see
CLAUDE.md). Brightkite: no raw source available either (`/mnt/raid5/...`
not mounted here) — regenerated from `../fastmob/benchmarks/cache/
individual_loc-brightkite_totalCheckins.txt.gz_pandas_sorted.parquet`
(fastmob's own already-sorted benchmark cache, 4,747,287 rows, `.head(4M)`).
GeoLife: regenerated from `../fastmob/tests/shared/data/Geolife Trajectories
1.3/Data` (full 182 users, 24,876,978 rows — matches the phase-2 full-scale
row count exactly, confirming the same source data). **New this pass**:
genuinely-shuffled counterparts (`.sample(frac=1.0, random_state=42)`,
matching the established convention) were generated for **both** datasets
and used for **every** suite's Indexed row — extending CLAUDE.md's "Indexed
vs Presorted must vary the actual data order" fix beyond Measures
Individual/Brightkite (the only place it was previously applied) to
Preprocessing and to GeoLife everywhere. This is possible now specifically
because `cfee422` ("Remove public presorted flags") means essentially every
fastmob op auto-detects sortedness from the data itself rather than a caller
kwarg, so genuinely-different on-disk order is *sufficient* to produce a fair
Indexed/Presorted split for every library, including preprocessing's `filter`
(the one op that kept an explicit `is_sorted` flag) and GeoLife throughout.
Also generated `geolife_full_locid_{sorted,unsorted}.csv` (grid-rounded
synthetic `location_id`, `LOCATION_ID_PRECISION=3`, same convention as the
2026-08-14 phase-1 run) since Measures requires a real `location_id` column
that Preprocessing's harness synthesizes internally but Measures' does not.

**Two real environment bugs hit and fixed** (both in the freshly-built
`scikitmobility/.venv`, not in fastmob or this repo's harnesses):
1. `h3==3.7.7` (pinned in `scikitmobility/requirements.txt` for skmob's own
   `tilers.py`, which uses the old v3 API) is incompatible with
   `../fastmob/benchmarks/privacy/speed_suite.py`'s own canonicalization
   step, which calls the v4 API (`h3.cell_to_latlng`/`h3.latlng_to_cell`)
   directly — crashed privacy's very first skmob case. Upgraded to
   `h3>=4.0` (4.5.0 resolved); confirmed the v4 top-level API works for
   fastmob's canonicalization *and* that `skmob.tessellation.tilers` still
   imports cleanly (its own v3-named calls are inside functions, not
   exercised by anything the privacy/measures/preprocessing suites
   actually call, so this was safe without needing h3's legacy
   `h3.api.numpy_int` compatibility shim, which h3-py 4.5.0 turns out not
   to provide anyway — confirmed `hasattr(h3legacy, 'h3_to_geo_boundary')`
   is `False` there).
2. `pyarrow` was entirely absent from `scikitmobility/.venv` (not in
   `requirements.txt` at all) — broke the generative-models memory
   gap-fill (`ImportError: Unable to find a usable engine; tried using:
   'pyarrow', 'fastparquet'`) since the suite's reference fixtures are
   parquet. Installed `pyarrow` (25.0.1 resolved) fresh.
3. `memray` was also absent from `scikitmobility/.venv` — every skmob
   privacy memory-profile attack failed with `No module named 'memray'`
   (silently recorded as a per-attack `error` in the JSON output, not a
   process crash, so this one was easy to miss on a first read). Installed
   `memray` (1.20.0) and reran just the memory profile (speed profile,
   already complete, was reused via the harness's own
   `if result_path.is_file(): continue` check).

**Privacy `memory`/`sorted`/skmob: reproducible non-completion, marked
n/a, not chased further.** After the memray fix, `memory/raw` completed
cleanly (all 8 attacks, ~51 min total — memray's per-allocation tracking
overhead makes memory profiling much slower than speed profiling, expected).
`memory/sorted` did not: first attempt ran 3+ hours with **zero** attacks
completing (confirmed via `/proc/<pid>/fd` — the memray trace tempfile
handle hadn't rotated to a new attack in over 2 hours) before being killed.
A second attempt under a hard `timeout 1800` cap also produced zero
completed attacks in the full 30 minutes. This is a genuine, reproducible
anomaly specific to (skmob, memray, sorted-order input) for this dataset on
this machine — not a fluke, not general system slowness (the `raw`-order
run of the exact same 8 attacks was fine). Not root-caused (no `py-spy` on
this machine to get a stack trace while it was live) — flagged as a
follow-up if privacy memory numbers need revisiting. Marked `n/a` in
`paper_table.tex` (`$^{\P}$`) rather than silently reusing the Xeon-era
number for that cell.

**Models (n=5): `generative_models/run_table_benchmarks.py`'s own
"gap-filling" design reuses old Core i7 data for most of the SPEED
profile — not what "fill with this machine's data" means.** Its own module
docstring says as much ("Gravity/Radiation/EPR-family/.../speed+memory:
reused from fastmob's own `benchmarks/results/py312_intel_core_i7_10700_
16c/*.json` wherever that CPU already measured the exact cell... gaps are
filled fresh"). Concretely, of this suite's 5 metrics, only `density_epr_
10000a`/`spatial_epr_10000a` speed (fastmob only) and all 5 metrics'
memory at ≤5,000 scale get freshly measured by that script on a new
machine — `gravity_flows`/`radiation_flows`/`epr_10000a` speed (both
libraries) and `density_epr_10000a`/`spatial_epr_10000a` speed (skmob) are
never re-measured at all, and gravity/radiation memory was never measured
at the table's actual 10,000-location scale either (`location_memory_gap`
only covers `[1000, 5000]`). Wrote a small supplementary driver
(`run_models_speed_gap.py`, scratchpad) that calls `speed_models_large_
scale.py` directly, one metric per call, **each into its own uniquely-named
`--output-dir`** — sidestepping `build_output_path`'s documented
shared-filename-overwrite bug (see the 2026-08-16 section above) entirely
rather than working around it with the fragile "one at a time, copy
immediately" pattern from that session. Filled: speed for all 5 metrics
(both libraries) and memory for gravity/radiation at 10,000 locations
(both libraries). skmob's `density_epr_10000a`/`spatial_epr_10000a` speed
— which `GEN_INVOCATIONS` in this repo's own script explicitly excludes
with a comment claiming they "do not complete on skmob at all... confirmed
by a full 3600s timeout" — completed fine here in ~15-20 min each; Ryzen's
per-core speed plus this run not being contended by anything else at the
time is the likely explanation, not a correction to that comment's original
(evidently machine/session-specific) finding. skmob's memory profile for
those same two metrics was **not** attempted (the exclusion comment reads
as a considered choice for skmob's trajectory-memory suite broadly, and
memory profiling is typically slower than speed for the same op per the
privacy anomaly above) — that memory cell is folded into the n=5 aggregate
as fastmob-only where skmob memory is simply absent from the source JSON,
consistent with how `models_n5`'s existing aggregation already handles
partial coverage elsewhere in this file.

**Phasing actually used** (documented since it's an intentional,
reasoned deviation from a literal reading of "skmob concurrent, then
fastmob sequential" applied to *everything*): Privacy and Generative
Models were each run first, as one atomic, already-internally-sequential
invocation of their own `run_table_benchmarks.py` (both interleave
fastmob+skmob calls themselves, in a fixed order, with no per-library
filter flag available) — nothing else touched fastmob while these ran, so
CLAUDE.md's actual hard constraint (never more than one fastmob process at
a time, system-wide) still held throughout; they just aren't part of the
big skmob-concurrent phase for Preprocessing/Measures. One exception,
caught and accepted rather than re-run: the privacy `memory`/`sorted` skmob
retries (launched manually, after the main pipeline had already moved past
privacy) overlapped in real time with Phase A's fastmob work for a period —
skmob-vs-fastmob CPU contention, not fastmob-vs-fastmob, so it doesn't
violate the actual rule, but it's a source of timing noise on whichever
side was mid-measurement at that moment. Preprocessing + Measures
(brightkite4M and geolife_full, both orders — 8 skmob invocations, then 8
fastmob invocations) followed the literal two-phase design: Phase B
launched all 8 skmob invocations concurrently via `subprocess.Popen` (no
shared checkpoint files, since checkpoint names are keyed by dataset+order
already), waited for all; Phase A then ran the 8 fastmob invocations one
at a time via blocking `subprocess.run`, in sequence, only starting after
Phase B fully drained. Total wall time: privacy+models ~2h50m, Phase B
~5h45m (GeoLife's `real_entropy`/`random_location_entropy` at full scale
dominate, as in every prior run of this table), Phase A ~3h10m (fastmob's
own `real_entropy` at full-GeoLife scale is the only fastmob op that comes
close to its own timeout, hitting it on the `pandas` backend both orders
while `polars` finished or also timed out depending on run — see
`ryzen_results.json`'s `missing` lists for the exact per-cell picture).

**GeoLife `real_entropy`/`random_location_entropy` timeouts**: same
pattern as every prior full-GeoLife run of this table — `real_entropy`
(individual, both libraries at times) and `random_location_entropy`/
`uncorrelated_location_entropy` (collective, skmob) are the slowest ops at
24.9M-row scale by a wide margin and intermittently exceed even a 5400s
(90 min) per-case timeout on this machine. Excluded from the relevant `n`
counts exactly as in the Xeon runs (Measures Individual stays `n=16`, not
17, on both datasets; Measures Collective is `n=4`, not 6, on GeoLife only)
— see `$^{\dagger}$` in `paper_table.tex`, now generalized to cover both
Xeon and Ryzen since both machines hit the identical exclusion.

Raw per-operation Ryzen numbers (mirroring `xeon_results.json`'s shape) are
in `ryzen_results.json` alongside this file; the per-function breakdown
table is in `paper_table_functions.md`.

## Core i7-10700 session (2026-08-22/23): filling the Core i7 column for real

The Core i7 column had never had a reproducible source (prior sessions'
notes above flag it as "likely transcribed from a run done elsewhere,"
Core i7/Ryzen "left untouched -- no hardware to run them on"). This
session ran on a machine (hostname `admin`) that turned out to be exactly
that CPU (`Intel(R) Core(TM) i7-10700 CPU @ 2.90GHz`, 16 threads,
matching the table caption's "Intel Core i7-10700 (8C/16T)" exactly) --
confirmed via `lscpu`, not assumed. User confirmed: fill the Core i7
column for real, full scope matching Xeon (Brightkite-4M + GeoLife-full,
all 4 suites), known-hard ops (`cluster`, the two entropy measures)
attempted but not chased if they fail the same way as on Xeon.

### Infrastructure gaps found and fixed before any measurement

This machine had none of the infrastructure the Xeon/Ryzen sessions
built up:

1. **No `data/` directory at all** (gitignored, "reproducible via
   `prepare_data.py`" per `.gitignore`'s own comments). Both
   `benchmarks/jump_lengths/prepare_data.py` (Brightkite) and
   `benchmarks/trajectory_hierarchy/prepare_data.py` (GeoLife) had
   hardcoded `/mnt/raid5/gustavo/...` source paths from whichever machine
   they were last run on -- not mounted here. Raw source data existed
   locally at `/home/gustavo/fastmob/tests/shared/data/` (Brightkite
   `loc-brightkite_totalCheckins.txt.gz`, GeoLife `Geolife Trajectories
   1.3/Data/` with all 182 users) -- fixed both scripts' hardcoded
   constants to point there instead, then ran them:
   `data/brightkite_sorted_{1k,10k,100k,1M,4M}.csv` and
   `data/geolife_sorted_full.csv` (24,876,978 rows, 182 users). Also
   generated `data/brightkite_unsorted_4M.csv` via
   `df.sample(frac=1.0, random_state=42)` per CLAUDE.md's Indexed/Presorted
   convention, for the fair Brightkite measures methodology.
2. **fastmob not installed in its own venv on this machine.** Needed a
   fresh `maturin develop --release` build -- see the build bug below.
3. **No skmob venv wired up for this repo's harnesses.** `../fastmob/.venv-skmob`
   exists, but `benchmarks/{preprocessing,measures}/run_table_benchmarks.py`'s
   `venv_python()` only checks `REPO_ROOT/"scikitmobility"/".venv"` (a
   fixed relative path, not an env var, for the skmob case specifically --
   unlike the fastmob case which does check `FASTMOB_BENCH_VENV`). Fixed
   by symlinking `benchmarks/../scikitmobility/.venv -> ../fastmob/.venv-skmob`
   once, rather than patching every invocation.
4. **`benchmarks/measures/run_table_benchmarks.py` had been refactored to
   Brightkite-only** since the Xeon/Ryzen work (its own docstring: "Uses
   Brightkite (not GeoLife)"), losing the synthetic-`location_id`
   generation GeoLife needs (GeoLife's prepared CSV has no `location_id`
   column; Brightkite's does natively). Per the user's explicit choice
   (asked directly rather than assumed), restored GeoLife support: added
   the same grid-rounding synthesis `../preprocessing/run_table_benchmarks.py`
   already does (`LOCATION_ID_PRECISION = 3`) to
   `load_brightkite_pandas`/`load_brightkite_polars`, auto-triggered
   whenever the loaded frame lacks a `location_id` column. Verified the
   underlying `MeasureSpec` catalog hadn't actually drifted -- still
   exactly 17 individual + 6 collective ops with `skmob_module_path` set,
   matching the historical n=16 (real_entropy excluded, as always) / n=6
   the paper table expects, just with far more comparison-library
   breadth added around it (humobi, movingpandas, ptrail, trackintel,
   tracktable, transbigdata, pymove) that this table doesn't use --
   scoped every invocation to `--case-libraries fastmob skmob` and an
   explicit `--names` list of just the 16+6 ops needed, skipping the
   extra fastmob-only ops (`work_location`, `trajectory_entropy`,
   `diversity`, etc.) and known-hazardous ones (`mean_area_volume`,
   `trajectory_entropy` -- both flagged as slow/hang-prone in the Xeon
   phase-4 notes above) that aren't part of this table's scope anyway.

### Real bugs found and fixed mid-run

1. **`maturin develop --release` run from the wrong directory produced a
   broken, unimportable fastmob build.** Ran it from `fastmob-py/`
   (matching casual intuition -- "that's the package being built") instead
   of the repo root, which bypassed the root `pyproject.toml`'s
   `[tool.maturin]` config (`module-name = "fastmob._core"`,
   `python-source = "."`, `manifest-path = "fastmob-py/Cargo.toml"`).
   Result: `ImportError: dynamic module does not define module export
   function (PyInit_fastmob)` -- the Rust side's `#[pymodule] fn _core`
   never matched what a directory-local build without the module-name
   override would look for. Compounded by a **stale non-editable
   `site-packages/fastmob` copy** (an artifact of the first broken build)
   shadowing the correct editable install even after rebuilding correctly.
   Fixed by rebuilding from the repo root (`cd /home/gustavo/fastmob &&
   maturin develop --release --uv`) and removing the stale
   `site-packages/fastmob` dir + `fastmob_py-*.dist-info`. Verified with
   a real smoke test (`fastmob.preprocessing.filter()`,
   `fastmob.measures.individual.jump_lengths()`), not just a bare
   `import fastmob` -- the import alone would have looked fine on the
   *first* broken build too if the symbol had merely been misnamed
   rather than missing.
2. **`measures/run_table_benchmarks.py`'s `Case.label` has no dataset
   component** (only `library`/`name`/`order` -- see `checkpoint_name`).
   Running the Brightkite-4M and GeoLife-full skmob passes concurrently
   into the *same* default output dir (both jobs launched without an
   explicit `--output-dir`) caused their checkpoints to silently
   overwrite each other. Caught by spot-checking
   `measures_skmob_home_location.json` mid-run: it showed `rows: 3999891`
   (clearly Brightkite's row count) right after the GeoLife pass had
   logged "reused ... ok" for that same op -- i.e. GeoLife had silently
   inherited Brightkite's timing. Preprocessing was never at risk (its
   `Case.label` already includes `case_size_label(size)`, e.g. `_4M` vs
   `_full`). Fixed by killing the affected measures processes (not
   preprocessing, which was untouched and left running), wiping the
   corrupted measures checkpoint dir, and relaunching every measures
   invocation (skmob and later fastmob) with an explicit, dataset-scoped
   `--output-dir` (`results/py312_intel_core_i7_10700_16c_brightkite4M`
   / `..._geolife_full`, mirroring the Xeon session's own
   `_geolife4M`/`_geolife_full`/`_indexed_vs_presorted` directory-per-
   variant convention). About an hour of Brightkite measures compute was
   lost to this and re-run from scratch.
3. **The above fix's `--output-dir` was itself a relative path evaluated
   against the wrong cwd** -- passed as `"results/py312_..."` intending
   `benchmarks/measures/results/py312_...`, but the orchestrator's
   `subprocess.Popen(..., cwd=REPO)` meant it actually resolved to
   `fastmob_benchmarks/results/py312_...` (repo root, not
   `benchmarks/measures/results/`). Not a correctness bug (no collision,
   values were still plausible: Brightkite ~4M rows, GeoLife ~24.9M
   rows) -- Phase A's fastmob measures calls landed in the same
   consistently-wrong location. Left running rather than restarting
   (cheap to fix after the fact); moved both directories into
   `benchmarks/measures/results/` once the whole measures phase
   completed, matching the rest of the repo's convention.
4. **Privacy's skmob comparison failed outright**:
   `AttributeError: module 'h3' has no attribute 'cell_to_latlng'` in
   `../fastmob/benchmarks/privacy/speed_suite.py`'s
   `canonicalize_privacy_h3_cells` (used to make fastmob's H3-cell
   equivalence match skmob's exact-coordinate one for a fair comparison).
   Root cause: h3-py v4 renamed `latlng_to_cell`/`cell_to_latlng` from
   v3's `geo_to_h3`/`h3_to_geo`; the fastmob venv here has v4, but the
   skmob venv has v3.7.7 pinned (scikit-mobility's own dependency, not
   something this repo controls). All 8 fastmob-side privacy
   speed+memory results (pandas/polars x raw/sorted) had already
   succeeded before the skmob side crashed, since fastmob's venv has v4.
   Fixed with a version-compatible fallback in that one function
   (`hasattr(h3, "latlng_to_cell")` dispatch) in the sibling `../fastmob`
   repo -- a real, durable fix, not scoped to this session. Re-ran
   `benchmarks/privacy/run_table_benchmarks.py --repeat-dataset 30`
   afterward; it correctly reused the 8 already-successful fastmob
   results (checkpoint-reuse via `if result_path.is_file(): continue`)
   and only re-ran the skmob side.
5. **Models suite's orchestrator copy step has a filename mismatch** (not
   fixed, doesn't need to be -- documented so it isn't mistaken for lost
   data next time). It expects `{lib}_models_{profile}.json` but
   `speed_models_large_scale.py` actually writes
   `{lib}_models_{profile}_location_large_scale.json` (location mode:
   `gravity_flows`/`radiation_flows`) or
   `{lib}_models_{profile}_large_scale.json` (trajectory mode: the
   EPR-family). Produces a benign `WARNING no output for ...` log line
   for all 20 combos, but the underlying data was written correctly
   every time to each combo's own `recovered/{lib}_{metric}_{profile}/`
   subdir -- just under the real filename. Final aggregation globbed for
   `*large_scale.json` in each subdir directly instead of relying on the
   orchestrator's intended (but broken) renamed copies.

### Shared-machine contention -- read this before trusting absolute times

**This machine was not idle during the run.** `uptime` showed
`load average: 25, 27, 25` on a 16-thread box throughout, with another
user (`jemal`)'s two unrelated Python jobs pinned at 550-650% CPU
continuously (one running ~250h, the other ~1810h at time of
observation -- long-lived, not a transient spike). CPU frequency stayed
at ~3.7GHz and package temp ~62°C throughout (checked via `sensors`) --
this is scheduling contention, not thermal throttling. Confirmed via a
direct comparison: `speed_models_large_scale.py`'s skmob `epr_10000a`
speed run took ~2h22m here vs. ~20min on the (also busy, but not
externally shared) Xeon machine in the phase-2/3 sessions above -- roughly
7x slower than the historical baseline, and the i7-10700's per-core
clock (2.9GHz base / 4.8GHz turbo) is if anything *higher* than the Xeon
Silver 4316's (2.3GHz base / 3.4GHz turbo), so this slowdown is
attributable to contention, not weaker silicon. The user was informed of
this mid-run and explicitly chose to let the run finish and note the
caveat rather than stop and wait for the machine to free up.

**Practical effect on the numbers below**: absolute wall-clock times
(and thus the underlying skmob/fastmob averages in
`paper_table_functions.md`'s Core i7 section) are inflated relative to
what a clean, idle run of this hardware would show. The **speedup
ratios** are less distorted than raw times, since both libraries
competed for the same contended CPU within any given case -- but not
perfectly clean, because fastmob's polars backend multi-threads
internally (this repo's own CLAUDE.md already flags fastmob-vs-fastmob
contention sensitivity for exactly this reason) while skmob's workloads
here are effectively single-threaded Python loops; under contention,
fastmob's multi-threaded work has more opportunity to be *starved*
across several contended cores than skmob's single-thread does, which
would if anything understate fastmob's true speedup relative to a clean
run -- i.e. any bias from contention plausibly makes the reported Core i7
numbers *conservative*, not inflated, but this is reasoning from
mechanism, not a controlled A/B, so treat it as a hypothesis rather than
a correction factor. If this table's Core i7 numbers are ever
suspicious, or if a cleaner comparison is wanted, re-running on this
same machine at a time when `jemal`'s jobs aren't active (or on
different, genuinely idle hardware) is the fix -- not adjusting these
numbers after the fact.

### New finding not present in the Xeon/Ryzen columns

**Measures Coll./Brightkite-4M is $n=5$, not 6, on Core i7 only**:
`uncorrelated_location_entropy` exceeded the 3600s (1h) skmob comparison
timeout on this machine (both Indexed and Presorted) -- it completed
comfortably on Xeon (`315.578s`/`280.6x` avg per the phase-4 data above)
and evidently on Ryzen too (full n=6 reported there). Its sibling op,
`random_location_entropy`, *did* complete here (`677.8s`/`683.8s` avg,
similar order of magnitude to Xeon's `159.969s` -- slower, consistent
with the contention above, but not by the same margin that pushed
`uncorrelated_location_entropy` over the 1h line). Plausibly just this
specific op's cost landed close enough to the timeout boundary that
Core i7's contention-driven slowdown was enough to tip it over, while
Xeon/Ryzen (uncontended) had more margin. Not chased further per the
user's "attempt but don't chase" instruction -- marked with a new
$^{\#}$ footnote in `paper_table.tex`, kept distinct from the existing
$^{\dagger}$ (GeoLife's pre-existing $n=4$, all three machines) since
this one is Core i7-specific and about a different row (Brightkite, not
GeoLife).

### Everything else matched Xeon/Ryzen precedent exactly

- **Preprocessing/GeoLife `cluster`**: OOM'd against skmob here too
  (`gross_max_rss_mb` ~98GB, vs. Xeon's ~104GB) -- this machine has less
  headroom (125GB total, ~93GB free at session start) but the failure
  mode is identical. $n=3$, not 4, matching the existing $^{\ddagger}$
  footnote (now updated to say "on all three machines").
- **Measures Coll./GeoLife**: both `random_location_entropy` and
  `uncorrelated_location_entropy` timed out against skmob, matching
  Xeon/Ryzen's existing $^{\dagger}$ footnote exactly (now "on all
  three machines"). fastmob's own values for these two ops (50s/76s
  pandas, 5.5s/16s polars) are real and captured in
  `paper_table_functions.md` even though no skmob comparison exists for
  them here.

### Aggregation and where the numbers live

`paper_table.tex`'s Core i7 column (Preprocessing, Measures Ind.,
Measures Coll., Models, and Privacy) is now fully filled from real
measurements using the same mean-of-(comparison_time/fastmob_time)
methodology described near the top of this file. The Core i7
per-function detail (all suites) is in `paper_table_functions.md`'s new
"Core i7-10700" section.

**Privacy closed out (2026-08-24) using speed data only, not memory.**
skmob's speed-profile passes for Privacy (raw + sorted, 8 attacks each)
finished hours before the memory-profile passes did -- `location_kl2`
alone averages ~1714s/iteration here (vs. Xeon's 868.851s, roughly 2x
slower, consistent with the contention caveat but far less extreme than
the ~7x seen on the Models suite's EPR-family runs, so contention's
impact is clearly workload-dependent, not a fixed multiplier). Realized
partway through the memory-profile wait that `paper_table.tex`'s
Privacy row only needs the **speedup** numbers -- its Mem. Reduc. column
is the same shared, not-per-machine column every other row in this
session deliberately left untouched -- so there was no reason to keep
blocking the whole column on memray passes that, at the observed rate
(the memory/raw pass alone ran past 6 hours, well beyond the ~4.5h the
speed/raw pass took), could plausibly have run for the better part of a
day. Filled `paper_table.tex`'s Privacy/Core i7 cells and
`paper_table_functions.md`'s Privacy speedup columns from the complete
speed data ($n=8$, no timeouts, matching Xeon/Ryzen exactly); marked
the per-attack memory reduction columns in `paper_table_functions.md`
as "pending" rather than fabricating or omitting them silently -- if the
two remaining skmob memory JSONs (`skmob_privacy_memory_prebuilt_tdf.json`,
`skmob_privacy_memory_sorted_prebuilt_tdf.json`) ever land in
`benchmarks/privacy/results/py312_intel_core_i7_10700_16c/` (renamed from
`py312_x86_64` to match every other suite's i7 directory), that table can be finished
from the already-present fastmob memory files with no new fastmob work
needed. The manual skmob rerun process was left running in the
background rather than killed (harmless to leave alone; killing it
would only lose partial progress for no benefit now that the table
doesn't depend on it).

**The Core i7 column is now complete.**

## Known methodology weakness: Preprocessing/Measures memory reduction can artifact to exactly 100% or 0% -- prefer Memray there

Flagged post-hoc while explaining the table to the user (2026-08-24), worth
fixing on whichever machine runs this suite next.

**The bug**: `preprocessing`/`measures`'s memory metric
(`gnu_time_max_rss_minus_load_only_baseline`, see both harnesses'
`build_payload`) computes "operation memory" as `gross_max_rss -
load_baseline_rss`, where `gross` and `load_baseline` are peak RSS from
**two separately launched subprocesses** (one runs load+operation, the
other runs load-only). At large scale this subtraction is noisy enough
to produce nonsense: the load-only subprocess can legitimately measure a
*higher* peak RSS than the full-run subprocess (different process, same
workload, different page-cache/allocator state), which floors the delta
to 0 and reports the operation as "free" -- a spurious 100% reduction,
not a real finding. Symmetrically, if the load-only baseline happens to
measure *lower* than normal, the delta balloons and can exceed skmob's
own total operation cost, clamping the reduction to 0% -- also spurious.

**Concrete example** (Core i7, GeoLife-full preprocessing, `filter`):

| | gross RSS | load-only baseline | delta ("operation memory") |
|---|---|---|---|
| skmob | 8821.5 MB | 6084.4 MB | 2737.1 MB |
| fastmob pandas | 5267.8 MB | 5363.9 MB | **0 MB** (baseline ≥ gross, floored) -> reports as 100% reduction |
| fastmob polars | 5223.0 MB | 1924.1 MB | **3298.9 MB** (exceeds skmob's own 2737.1 MB) -> clamped to 0% reduction |

Same underlying cause, opposite-looking symptom -- neither number reflects
pandas' or polars' real memory footprint for `filter` on this input.
This is exactly why the GeoLife preprocessing row in `paper_table.tex`
shows a suspicious-looking `100% / 0%` split for both Presorted and
Indexed: all 3 comparable ops (`filter`, `compress`, `stay_locations`)
hit this same artifact in the same direction, which is itself a
tell -- a real per-op memory difference wouldn't be this uniform.

**Contrast with Memray** (`privacy` and `generative_models` already use
it -- `memory_method: memray_peak_heap`, peak heap sampled *inside* the
one process actually doing the work, no cross-process subtraction):
none of the Models suite's 5 entries this session clamped to exactly
100% or 0%, every one landed on a plausible, smooth fraction:

| Metric | fastmob peak | skmob peak | reduction |
|---|---|---|---|
| `gravity_flows` | 21638.6 MB | 22525.2 MB | 3.94% |
| `radiation_flows` | 4577.5 MB | 16287.3 MB | 71.90% |
| `epr_10000a` | 343.6 MB | 11602.5 MB | 97.04% |
| `density_epr_10000a` | 343.4 MB | 11604.2 MB | 97.04% |
| `spatial_epr_10000a` | 343.6 MB | 11613.5 MB | 97.04% |

**Recommendation for whoever next runs `preprocessing`/`measures` memory
profiling on a fresh machine**: switch those two harnesses' memory
measurement to Memray peak-heap (matching `privacy`/`generative_models`'
already-proven approach) instead of the two-subprocess `/usr/bin/time`
delta, at least for large-scale cases (GeoLife-full and similar). This
is a harness change in `benchmarks/preprocessing/run_table_benchmarks.py`
and `benchmarks/measures/run_table_benchmarks.py` (both currently vendor
their own `run_timed_child`/`measure_case` using `/usr/bin/time -v`,
not Memray) -- not done as part of this session, since it's a
methodology fix to the shared harness rather than something scoped to
filling in the Core i7 column, but flagged here so it isn't
rediscovered from scratch next time a memory number looks implausible.

**Update (2026-08-24, later): Privacy's skmob memory-profile passes
finished in the background** (the process left running per the note
above) shortly after the column was declared complete. Backfilled
`paper_table_functions.md`'s Privacy/Core i7 memory reduction columns
(previously marked "pending") from the real Memray data -- `n=8` both
orders, same skmob-peak-vs-better-of-fastmob-backend methodology as
Xeon/Ryzen. One attack, `location_kl2`, reproduces the same unexplained
memory-spike anomaly already flagged in the 2026-08-20 Xeon notes above
(fastmob's own peak heap for that one attack measured ~205MB instead of
the ~0.13MB every other attack shows, dwarfing skmob's ~0.4MB and
clamping its reduction to 0%) -- happened on both backends this time
(Indexed) vs. polars-only on Xeon, still not root-caused.
`paper_table.tex`'s own Mem. Reduc. column remains untouched (not
per-machine, out of scope this session, as decided for every other row).
## "Reduce preprocessing Arrow memory overlap" (fastmob commit 5a5cb8c, 2026-08-20/21): investigated, root-caused, fixed

fastmob's own commit `5a5cb8c` (landed while this repo was mid-investigation
of the $^{\S}$ GeoLife-polars-0%-memory-reduction footnote) added
`_to_arrow_columns()` — one batched `df.select(cols).to_arrow()` conversion
plus explicit per-column `combine_chunks()` — to `filter`/`compress`/
`stay_locations`/`cluster`/`segment`/`simplify`, replacing scattered
individual `df.get_column(col).to_arrow()` calls, plus `del` statements at
the end of each function. Goal: reduce how many large Arrow arrays are alive
simultaneously.

**First-pass evaluation (Xeon, GeoLife-full, this repo's harness) found a
mixed result**, not a clean win: `filter`/`compress` polars RSS-delta memory
improved (-15.5%/-10.8%) but every case got measurably slower (pandas
`compress` +73-77%, `stay_locations` +25-55% both backends), and
`stay_locations` polars RSS-delta memory got *worse* (+18.7-22.8%).

**Deep-dive with `memray` (native traces, true peak allocation instead of
`/usr/bin/time -v`'s process RSS) overturned the initial memory read almost
entirely.** Isolating the caller-file change alone (reverting only
`_compress.py`/`_filter.py`/`_stay_locations.py` via `git show` while still
importing the *current* `_common.py`) produced a hybrid state that never
actually shipped, and that hybrid measured ~1.7x higher peak memory
(1.08-1.11GB) than either the true pre-commit state or the true post-commit
state (~620-830MB, ~1.08-1.13GB for `stay_locations` specifically) once
*both* files were reverted together. Root cause of that ~1.7x hybrid
artifact not chased down further (real and reproducible across repeated
runs, but not a real before/after state -- flagged, not fixed). With a
properly matched baseline, **none of the three ops showed a genuine memory
win from `_to_arrow_columns`** -- memory was flat to slightly worse
everywhere, and the earlier "`compress` improved 42%" claim reported
mid-session was itself an artifact of the same mismatched-baseline bug and
has been retracted.

**What *was* real, confirmed via `cProfile`:** `_to_arrow_columns`
consistently costs more than the scattered per-column calls it replaced,
because `df.select(cols).to_arrow()` on a multi-column selection forces an
internal cross-column `.rechunk()` that a single-column `.to_arrow()` never
needs (no other column's chunk boundaries to align with), on top of the
function's own explicit per-column `combine_chunks()`. This is a genuine,
reproducible cost with no offsetting memory benefit for any of the three ops
tested.

**Fix applied** (`filter`/`compress`/`stay_locations` only -- `cluster` has
its own, unrelated, unfixable skmob-OOM problem at GeoLife-full scale, see
above; `segment`/`simplify` are out of scope, not part of this repo's
benchmark suite, left as fastmob committed them): dropped
`_to_arrow_columns` batching entirely, reverted to individual
`df.get_column(col).to_arrow()` calls, kept the `del`-hygiene idea but
interleaved each `del` right after that variable's last use instead of one
block at function end. Evaluated three variants (fully-reverted baseline,
the committed batched version, this no-batch/early-del version) with
matched-warmup, isolated-subprocess `memray` + wall-clock measurements
before picking a winner -- no-batch/early-del matched or beat *both* other
variants on *every* metric across all three ops. Verified: full correctness
suite (`tests/correctness`, 1048 passed / 98 skipped / 0 failed) and the
official 5-iteration Xeon/GeoLife-full harness re-run, both before commit
`5a5cb8c` was in play and after this fix -- `paper_table.tex`'s
Preprocessing/GeoLife row Xeon column reflects the fixed numbers (indexed:
181±78×/295±05×, presorted: 178±67×/292±03×; mem reduction unchanged,
100%/95% pandas, 0% polars -- fastmob's polars memory dropped for real but
not below skmob's absolute number for these ops, so the $^{\S}$ footnote
still applies).

**Lesson for future "reduce Arrow memory overlap"-style work in this repo**:
validate with `memray` (or equivalent true-allocation profiling) rather than
`/usr/bin/time -v`'s RSS delta, which this investigation showed disagreeing
with true peak memory for 2 of 3 ops tested -- and when comparing against a
"before" state by reverting files via `git show`, revert every file the
change touched together, not just the one under direct suspicion, or the
comparison is measuring a hybrid state that never shipped.

## Memray re-validation of the 100%/0% memory cells (2026-08-24/25, Xeon)

User asked directly: why do some Mem. Reduc. cells show exactly 100%, and
can the "Known methodology weakness" section above's memray recommendation
actually be carried out to check whether that 100% is real. This section is
that follow-through: real memray peak-heap numbers for every cell that
paper_table.tex previously showed as exactly 100% (or 0%), and the
harness changes made to get them.

**Harness changes** (both real, permanent additions, not throwaway):
`benchmarks/measures/run_table_benchmarks.py` and
`benchmarks/preprocessing/run_table_benchmarks.py` each gained a
`--child-mode memray` / `--memory-profile memray` path (`memray_peak_mb()` /
`run_memray_child()` / `measure_case_memray()`), mirroring the pattern
`privacy`/`generative_models` already used successfully (single untracked
warm-up call, then one call wrapped in `memray.Tracker(..., native_traces=False)`,
peak = `sum(r.size for r in reader.get_high_watermark_allocation_records(merge_threads=True))`).
Unlike the existing `gnu_time_max_rss_minus_load_only_baseline` method, this
needs no second load-only subprocess and no subtraction -- the Tracker only
records allocations made after it starts, so whatever was loaded beforehand
is excluded by construction. Existing `--child-mode {load-only,run}` /
default `--memory-profile rss_delta` behavior is untouched; this is
additive, selected explicitly.

**What was re-measured** (one-off driver, not merged into the repo --
`memray_validation_driver.py`, raw output saved alongside this file as
`memray_validation_results.json`): every op behind the six 100%/0% Mem.
Reduc. cells, fastmob pandas + polars + skmob, single memray-tracked call
each, on this same Xeon machine:
- Measures Collective, all 6 ops (`mean_square_displacement`,
  `visits_per_location`, `homes_per_location`, `visits_per_time_unit`,
  `random_location_entropy`, `uncorrelated_location_entropy`) on
  Brightkite-4M, and the 4 of those 6 that complete at GeoLife-full scale
  (excluding the two entropy ops, which already time out against skmob at
  that scale under plain timing too -- same $^\dagger$ exclusion the table
  already documents, memray's overhead would only make that worse).
- Preprocessing, `filter`/`compress`/`stay_locations` on GeoLife-full
  (`cluster` excluded -- already OOMs against skmob at this scale, see
  $^\ddagger$, unrelated to this investigation).

Confirmed empirically (not assumed) that Presorted vs Indexed can share one
number for all of these: `compress`/`stay_locations` haven't accepted a
presorted-style kwarg since `cfee422`, and `filter`'s two orders came back
functionally identical (pandas 1289.0595MB both ways; polars 814.13MB raw
vs 812.92MB sorted, well within measurement noise) -- consistent with this
file's existing "Measures suite has no presorted/indexed distinction"
limitation note. All six affected table cells (Presorted and Indexed for
both Preprocessing/GeoLife and Measures Coll./both datasets) now show the
same value on that basis, not by omission.

**Headline finding: the 100% cells were the RSS-delta floor artifact, exactly
as the "Known methodology weakness" section above predicted.** None of the
real memray reductions come anywhere close to 100% except where noted below.
Concretely (mean $\pm$ sample SD across n ops, reduction = $1 - fastmob/skmob$
peak heap, computed from `memray_validation_results.json`):

| Row | Pandas reduction | Polars reduction | Old (RSS-delta) value |
|---|---|---|---|
| Preprocessing/GeoLife (n=3) | 73$\pm$9% | 79$\pm$7% | 95-100% / 0% |
| Measures Coll./4M-record (n=6) | -4$\pm$60% | 93$\pm$13% | 100% / 38-47% |
| Measures Coll./GeoLife (n=4) | 23$\pm$46% | 86$\pm$17% | 100% / 49-100% |

Per-op raw peak-heap MB (fastmob pandas / fastmob polars / skmob), from
`memray_validation_results.json`:

Measures Coll., Brightkite-4M: `mean_square_displacement` 122.7/92.2/276.7,
`visits_per_location` 432.8/5.0/214.2, `homes_per_location` 103.0/1.4/278.3,
`visits_per_time_unit` 370.4/0.001/309.0, `random_location_entropy`
524.3/23.0/505.1, `uncorrelated_location_entropy` 575.5/16.0/502.2.

Measures Coll., GeoLife-full: `mean_square_displacement` 791.2/601.4/1712.3,
`visits_per_location` 2523.3/0.0006/2233.9, `homes_per_location`
558.8/358.8/1834.3, `visits_per_time_unit` 2301.6/0.001/1921.7.

Preprocessing, GeoLife-full (raw order; sorted essentially identical, see
above): `filter` 1289.1/814.1/4728.7, `compress` 610.3/617.8/3504.9,
`stay_locations` 1261.8/1036.1/3575.5.

**The single biggest correction: fastmob pandas is not actually more
memory-efficient than scikit-mobility for Measures Collective, on average**
-- the real number is close to a wash (-4% mean on Brightkite-4M, meaning
fastmob pandas's peak heap slightly *exceeds* skmob's on average; individual
ops split roughly evenly between real wins like `mean_square_displacement`
(56%) and `homes_per_location` (63%) and real losses like
`visits_per_location` (-102%, fastmob pandas peaks at roughly 2x skmob's
heap) and `visits_per_time_unit`/`random_location_entropy`/
`uncorrelated_location_entropy` (all mildly negative). The old RSS-delta
method's 100% for this exact row was not just imprecise, it had the
*direction* of the pandas result wrong.

**Second correction: the $^\S$ footnote asserting fastmob's polars backend
was memory-parity/worse than skmob for Preprocessing/GeoLife was itself an
RSS-delta artifact.** Real memray numbers put polars at 79% reduction --
comparable to (slightly better than) pandas's 73% for the same three ops,
not the 0% the old method reported. That footnote has been removed from
`paper_table.tex` and replaced with $^\ast$, which points here.

**Caveat, investigated not just flagged: two fastmob-polars ops
(`visits_per_time_unit` on both datasets, `visits_per_location` on
GeoLife-full) measured a suspicious ~0.0006-1.1MB peak heap** even though
the equivalent pandas call for the same op needs hundreds-to-thousands of
MB and skmob needs similarly large amounts. Two hypotheses were checked
before accepting this as a real (if narrow) finding rather than a tooling
bug:
1. *Polars uses a custom allocator (mimalloc/jemalloc) memray can't see.*
   Ruled out: `nm -D` on `_polars_runtime_32/_polars_runtime.abi3.so` (the
   actual native extension behind this venv's `polars==1.39.3`) shows
   exactly one dynamic malloc-family import, `malloc@GLIBC_2.2.5` -- plain
   glibc malloc, which memray does intercept. If this were the explanation,
   *every* polars op would read near-zero, not just these two (the other
   four collective ops' polars numbers -- 66-100% reduction, all
   substantial and plausible -- rule this out directly).
2. *The untracked warm-up call before `memray.Tracker` starts hides the
   real cost, because polars keeps a persistent thread-pool/arena alive
   across calls in one process.* Tested directly for
   `visits_per_time_unit`/Brightkite-4M pandas... polars: a **cold** run
   (memray tracking the very first call in a fresh process, no warm-up at
   all) measured 1.15MB peak -- still negligible, not the hundreds-of-MB
   a warm-up-masking theory would predict recovering. So it is not simply
   "the warm-up ran first and ate the allocation."

Net conclusion: for these two ops specifically, fastmob's polars
implementation's own incremental heap growth genuinely is close to zero by
memray's allocation-event accounting, for the given input already loaded as
a Polars `DataFrame`. The most likely reading (not fully proven): the
underlying computation is dominated by in-place/streaming aggregation over
buffers whose *first* allocation happened when the input frame itself was
loaded/cast (before the tracked window even for the cold-run test, since
`load_case_input` runs before `memray_peak_mb` is called either way) with
the op itself doing little more than reading and reducing already-resident
Arrow buffers. This is a real, structurally-explainable low-memory result
for those two ops, not proof that fastmob polars is a blanket ~100%
reduction across the board (the other four collective ops it does not apply
to are proof of that). Treat the `visits_per_time_unit`/GeoLife
`visits_per_location` numbers baked into the 93%/86% polars means above as
a slight optimistic pull on those means from two genuinely-low-but-not-
exactly-representative ops, not as evidence the methodology is broken
again.

**Not re-verified with memray, out of scope for this pass**: Measures
Individual's Mem. Reduc. cells (51-94%, never showed exactly 100%/0%, not
what the user asked about) and Privacy/Models' cells (already memray-based
since those suites' harnesses always used it, see the "Known methodology
weakness" section above's own Models comparison table). If those ever look
suspicious, the same driver pattern applies directly.

## `_prepare_trajectory` fix + GeoLife entropy timeout fix (2026-08-25, Xeon, ~10h session)

User asked two things after the memray write-up above: (1) why do
`visits_per_time_unit`/`random_location_entropy`/`uncorrelated_location_entropy`
(the negative-reduction outliers driving the -4% pandas mean on Measures
Coll.) sometimes use *more* memory than scikit-mobility, and separately why
is Measures Coll./GeoLife slow (the two entropy ops that never complete
against skmob at that scale); then, once answered, asked to (a) fix the
fastmob-side cause and (b) spend up to 12h actually letting skmob's
timed-out functions run to completion so the table reflects real numbers
instead of a `timeout` placeholder.

### Diagnosis (source-level, not guessed)

1. **`visits_per_location`** groups by a `location_id` *string* column
   (`fastmob/measures/collective/visits_per_location.py:104-109`); skmob
   groups by two raw `float64` columns. Same root cause already documented
   above (commit `a4e789d`) for a *speed* regression on this exact
   function -- pandas string/high-cardinality groupby is measurably pricier
   than a numeric-pair groupby, and it costs memory too, not just time.
   **Not touched this session** (fixing it would mean reverting to
   `(lat,lng)` grouping, a semantic change already rejected once in the
   2026-08-16 investigation above -- out of scope for a "remove the
   unnecessary work" fix).
2. **`visits_per_time_unit`/`random_location_entropy`/`uncorrelated_location_entropy`**
   all called the shared `_prepare_trajectory()` helper
   (`fastmob/utils/_common.py:638`), which drops nulls and casts lat/lng
   across *every column of the input frame*, even though e.g.
   `visits_per_time_unit` only ever needs `datetime_col`. Confirmed by
   reading the three call sites directly, and confirmed the two ops with
   clean positive reductions (`mean_square_displacement`,
   `homes_per_location`) do *not* call `_prepare_trajectory` --
   `mean_square_displacement` routes through a dedicated Rust/Arrow kernel
   instead.

Why GeoLife specifically: skmob's `random_location_entropy`/
`uncorrelated_location_entropy` are `traj.groupby([lat,lng]).apply(python_closure)`
(`skmob/measures/collective.py:82-84,161-163`) -- cost scales with group
count via Python-level per-group callback overhead, not row count. Measured
directly: GeoLife-full has 22,033,507 distinct exact `(lat,lng)` pairs out
of 24,876,978 rows (99.99% unique -- continuous GPS, essentially no
coordinate repeats) vs Brightkite-4M's 567,181 distinct pairs out of
4,000,000 rows. ~38.85x more groups than the Brightkite case these two ops
already complete for in 160-316s.

### Fix applied (`../fastmob`, uncommitted -- user did not ask for a commit)

`random_location_entropy.py` and `uncorrelated_location_entropy.py`:
replaced the `_prepare_trajectory(df, ...)` call with an inlined,
column-narrowed equivalent -- `df.select([datetime_col, lat_col, lng_col] + ([uid_col] if uid_col else []))`
*before* the same `_with_datetime_column` + conditional-Float64-cast +
`drop_nulls(subset=[datetime_col, lat_col, lng_col])` steps
`_prepare_trajectory` itself would have done. Same null-drop subset (uid
excluded, matching `_prepare_trajectory`'s exact behavior, not
`_trajectory_input`'s different one), same conditional cast -- provably
identical filtering, just scoped to 3-4 columns instead of the caller's
full (possibly visit-shaped, many-column) frame.

`visits_per_time_unit.py`: same narrowing, but since lat/lng values are
never read (only checked for null-ness, to preserve the existing filter
criterion) no Float64 cast is applied at all, and lat/lng are dropped
immediately after the null-filter, before the groupby.

**Correctness verification** (not just unit tests): stashed the edit,
captured output from the old code on 200k real Brightkite rows with
synthetic nulls injected into `latitude` and `check-in_time` (to actually
exercise the drop_nulls path), popped the stash, re-ran, and
`pandas.testing.assert_frame_equal` came back identical for all three
functions. Also ran the full correctness suite (1048 passed / 37 skipped --
same counts as the pre-change baseline from the earlier coverage run) and
the three functions' own 25 dedicated tests.

**Measured effect** (memray peak-heap, Xeon, before -> after):

| Op | Backend | Dataset | Before | After |
|---|---|---|---|---|
| `random_location_entropy` | pandas | Brightkite-4M | 524.3MB | 402.3MB (-23%) |
| `random_location_entropy` | polars | Brightkite-4M | 23.0MB | 71.0MB (+209%) |
| `uncorrelated_location_entropy` | pandas | Brightkite-4M | 575.5MB | 453.4MB (-21%) |
| `uncorrelated_location_entropy` | polars | Brightkite-4M | 16.0MB | 37.0MB (+131%) |
| `visits_per_time_unit` | pandas | Brightkite-4M | 370.4MB | 251.8MB (-32%) |
| `visits_per_time_unit` | polars | Brightkite-4M | 0.001MB | 0.001MB (unchanged) |

Mixed but net-positive: pandas improved on all three (the actual target --
these were the ops dragging the Measures Coll. pandas mean negative),
polars got *worse* on the two entropy ops (still far below skmob's ~500MB
either way, so not a regression in the table's terms, just a smaller
margin) -- plausibly because the previous whole-frame `_prepare_trajectory`
call was, for polars specifically, cheap/lazy in a way the new narrower
`.select()` isn't; not chased further, flagged here if it's ever worth
revisiting. Full pandas+polars re-measurements (both timing and memray, both
datasets) are folded into `paper_table.tex`'s Measures Coll. rows already
via the memray section above (those numbers already reflect the fix, since
they were taken after it landed).

### GeoLife entropy timeout: what actually happened overnight

Original plan: give `random_location_entropy`/`uncorrelated_location_entropy`
a much bigger timeout (900s -> up to 5h each) via a driver
(`overnight_skmob_geolife_entropy.py`, session scratchpad) and let them run.
**This did not work as planned, and the actual path there is worth
recording so nobody repeats the same detour:**

1. `random_location_entropy` timing pass ran the *full* 5h (18000s) ceiling
   and still hit `status: timeout`. Extrapolating from Brightkite-4M's real
   160s at 567k groups times the 38.85x group-count ratio predicted ~1.7h,
   not >5h -- the first sign something was off (either the extrapolation
   was wrong, or something was slowing the run down).
2. Rather than let `uncorrelated_location_entropy` burn a second,
   near-certain 5h timeout (it's ~2x slower than `random_location_entropy`
   at every scale checked), killed it ~2 minutes in and pivoted to building
   a real empirical scaling curve on GeoLife itself (not cross-dataset
   extrapolation from Brightkite) at 100k/500k/1M/2M-row prefixes of
   `geolife_full_locid.csv`.
3. First two clean points (100k: 27.29s, 500k: 133.74s) came back almost
   exactly linear (exponent 0.988). A `timeout 900`-wrapped attempt at 2M
   then got killed at the 900s wall with **no completion** -- contradicting
   the linear trend (2M should have needed ~440-830s under linear-to-mildly-
   superlinear scaling). This looked like real superlinear blowup at first.
4. It wasn't. Re-run in isolation (no other bash/monitor processes
   competing for CPU at the time) with a dedicated 1800s timeout, 2M
   completed cleanly in **500.31s** -- well inside even the original 900s
   window. The first 2M attempt's failure was cross-process contention from
   this session's own concurrent monitoring/exploration commands, not a
   property of the algorithm. **Lesson consistent with CLAUDE.md's existing
   fastmob-contention warning, but it applies to skmob timing runs too when
   the goal is a clean number**: don't run other CPU-bound work (including
   your own exploratory one-liners) alongside a timing measurement you
   intend to trust, even if the other work is "just" quick Python snippets.
5. With a clean 4-point curve (100k/500k/1M/2M: 27.29s/133.74s/230.76s/
   500.31s, overall exponent ~0.97, locally mildly superlinear 1M->2M at
   ~1.12 but nowhere near catastrophic), extrapolated full-scale (24.9M) at
   ~1.3-2.2h depending on which sub-range's exponent is trusted more.
   Launched a **clean, isolated, `--iterations 1`, 14400s(4h)-timeout**
   single-shot run (skipping the harness's usual 3-iteration averaging --
   at this cost per call, 3 iterations would need ~3x the time for no real
   precision benefit at this scale, same practical tradeoff already made
   for `real_entropy` elsewhere in this table). **Result: 6362.489s
   (1.77h), a real, clean, directly-measured number**, landing almost
   exactly on the extrapolation. Checkpoint at
   `benchmarks/measures/results/py313_intel_xeon_silver_4316_40c_geolife_full/checkpoints/measures_skmob_random_location_entropy.json`,
   `status: ok`, `iterations_completed: 1` (not 3 -- noted in its own
   `reason` field).
6. Budget was tight by this point (~9.5h of the 12h elapsed). A live
   full-scale run for `uncorrelated_location_entropy` was estimated at
   ~3.4-3.5h (it's consistently ~1.94-1.97x slower than
   `random_location_entropy` -- confirmed at Brightkite-4M scale (315.578s
   vs 159.969s, ratio 1.973) *and* at GeoLife-500k scale (259.555s vs
   133.738s, ratio 1.941), agreeing to within 2%) -- more than the ~2h
   remaining. Rather than start a run that couldn't finish, computed an
   **extrapolated** full-scale estimate: `6362.489 * 1.9408 = 12348.13s`
   (3.43h), using the real GeoLife-500k ratio applied to the real
   full-scale `random_location_entropy` number. **This is explicitly not a
   directly-measured value** -- checkpoint at
   `measures_skmob_uncorrelated_location_entropy.json` has `status: ok` so
   it aggregates correctly, but carries `"extrapolated": true` and a
   `reason` field spelling out the method, and `paper_table.tex`'s new
   $^{\dagger\dagger}$ footnote says so too. If a future session has more
   time, replacing this with a real measurement (same `--iterations 1`,
   ~4h timeout pattern that worked for `random_location_entropy`) is a
   direct, well-scoped follow-up.

### Table impact

Xeon column, Measures Coll./GeoLife (both Presorted and Indexed rows,
identical since these ops are order-invariant): **n=4 -> n=6**, and the
numbers change enormously once the two ops skmob struggles most with are
actually included --

| | n=4 (old) | n=6 (new, Xeon only) |
|---|---|---|
| Pandas speed-up | 5$\pm$04$\times$ | 78$\pm$113$\times$ |
| Polars speed-up | 56$\pm$76$\times$ | 742$\pm$1075$\times$ |

Per-op pandas speedups feeding the new mean: `mean_square_displacement`
2.06x, `visits_per_location` 6.47x, `homes_per_location` 9.65x,
`random_location_entropy` **196.95x**, `uncorrelated_location_entropy`
**247.02x** (extrapolated skmob time / real fastmob time),
`visits_per_time_unit` 2.64x. Polars: 4.61x, 166.98x, 26.42x, **2337.69x**,
**1893.04x**, 23.47x. The entropy pair's speedups are two to three orders
of magnitude larger than the other four ops precisely *because* skmob's
groupby-apply is the slow side there -- the old n=4 table was excluding
exactly the two data points that most show fastmob's advantage on this
suite, not a representative subset.

**Core i7 and Ryzen stay at n=4** (this session only had Xeon hardware) --
$^\dagger$ still applies to those two columns, and a new $^{\dagger\dagger}$
footnote explains Xeon's n=6 and flags the one extrapolated value within
it. **Mem. Reduc. for this row stays n=4 on all three machines including
Xeon** -- getting real skmob memray peak-heap for these two ops at
full GeoLife scale would need a memray-tracked pass on top of an
already-multi-hour plain-timing pass (memray overhead was ~3.5-7x
elsewhere in this file), infeasible within the remaining budget. A
plausible next-session follow-up, not attempted here.

Raw calibration data (100k/500k/1M/2M timing points for both ops, where
gathered) is preserved in this session's transcript, not exported to a
separate JSON -- the two checkpoint files' `reason` fields carry the
essential numbers for anyone auditing this later.

## Mem. Reduc. cells for Measures Coll. still used pre-fix numbers (2026-08-26)

Caught by inspection, not flagged by any test: the two paragraphs above
document the `_prepare_trajectory` fix's effect on
`random_location_entropy`/`uncorrelated_location_entropy`/
`visits_per_time_unit` and claim "those numbers already reflect the fix" for
`paper_table.tex`'s Measures Coll. Mem. Reduc. cells -- but that claim was
wrong for two of the four affected cells:

- **Measures Coll./4M-record (n=6), pandas**: still showed `-04$\pm$60%`,
  i.e. the exact pre-fix mean computed from 524.3/575.5/370.4 (pre-fix
  pandas heap for the three ops), not the post-fix 402.3/453.4/251.8. The
  fix was applied to the *source*, and its effect was measured and written
  up in prose, but the arithmetic feeding this specific table cell was never
  redone.
- **Measures Coll./GeoLife (n=4), pandas**: same issue for
  `visits_per_time_unit`'s contribution -- still used the pre-fix
  2301.6MB heap reading, not a post-fix one, because a post-fix GeoLife-full
  memray run for this op had never actually been executed (unlike the
  Brightkite-4M side, which was remeasured and documented).

Fixed by finally doing what the writeup already implied was done:

1. Reran `random_location_entropy`/`uncorrelated_location_entropy`/
   `visits_per_time_unit` at Brightkite-4M scale, pandas + polars, via
   `benchmarks/measures/run_table_benchmarks.py --child-mode memray`
   directly (no need for the scratchpad driver for a single-op rerun).
   Pandas confirmed identical to the previously-documented post-fix numbers
   (402.28/453.40/251.77MB). **Polars came back different from the
   previously-documented post-fix numbers** (76.01/23.00/0.001MB now, vs.
   71.0/37.0/0.001MB documented above) -- polars memray peak-heap for these
   two entropy ops apparently has real run-to-run variance (consistent with
   this file's earlier-flagged "polars persistent thread-pool/arena" open
   question), so the freshly-measured numbers are treated as current source
   of truth, not the earlier snapshot; if a third measurement lands
   somewhere else again, that variance itself (not just the point value) is
   worth writing up properly.
2. Ran `visits_per_time_unit` at GeoLife-full scale for the first time
   post-fix, pandas + polars, same harness/flag. Pandas: **1565.82MB**
   (vs. skmob's 1921.73MB -- now a genuine 18.5% reduction, not the
   pre-fix -19.8%). Polars: 0.00104MB, unchanged (negligible either way).

Recomputed means/SDs (reduction $= 1 - \text{fastmob}/\text{skmob}$, same
skmob denominators as before -- skmob wasn't touched by the fix, so its
numbers stand):

| Row | Pandas: before -> after | Polars: before -> after |
|---|---|---|
| Measures Coll./4M-record (n=6) | -04$\pm$60% -> **11$\pm$59%** | 93$\pm$13% -> **91$\pm$13%** (moved because of the polars variance in point 1, not the fix itself) |
| Measures Coll./GeoLife (n=4) | 23$\pm$46% -> **32$\pm$37%** | 86$\pm$17% -> 86$\pm$17% (unchanged -- `visits_per_time_unit` polars was already ~0MB pre-fix) |

`paper_table.tex` and `paper_table_cleaned.tex` updated accordingly. The
practical upshot the user was after: **the -4% cell is gone** -- with the
fix's actual effect correctly folded in, fastmob pandas now reduces memory
on every Measures Collective op except `visits_per_location` (see the
already-documented, not-fixed-this-session string-groupby cause above), so
both rows' pandas means are now positive.

## Core i7 GeoLife entropy timeout fix (2026-08-25/26): same problem, this machine's own numbers

Same diagnosis as the Xeon session directly above (not re-derived --
skmob's `random_location_entropy`/`uncorrelated_location_entropy` cost
scales with GeoLife-full's ~22M near-unique `(lat,lng)` groups, not row
count, so the 900s/10800s timeouts used earlier on this machine were
always going to be too short). Ran the same calibrate-then-measure
methodology, adapted for this machine's persistent third-party
contention (another user's jobs, ~load average 22-23 throughout, not
transient like the exploratory-command contention Xeon hit -- so unlike
Xeon, a "clean isolated re-run" isn't available here at all; every
measurement on this machine already includes it).

**Calibration** (100k/500k/1M/2M-row GeoLife prefixes, `--iterations 1`,
sequential, both ops at each size): 100k/500k/1M all succeeded cleanly;
2M timed out at 3600s for *both* ops (unlike Xeon, re-running wouldn't
fix this -- the contention is permanent, not incidental).

| Size | `random_location_entropy` | `uncorrelated_location_entropy` | ratio |
|---|---|---|---|
| 100k | 110.62s | 154.39s | 1.396 |
| 500k | 531.51s | 766.17s | 1.442 |
| 1M | 917.09s | 1318.82s | 1.438 |
| 2M | timeout (3600s) | timeout (3600s) | -- |

Two things worth noting against the Xeon numbers: (1) this machine runs
~4x slower than Xeon's clean numbers at every matching size (e.g.
100k: 110.62s vs Xeon's 27.29s), consistent with the documented
contention, and (2) the ratio between the two ops here (~1.40-1.44x) is
noticeably lower than Xeon's (~1.94-1.97x) -- confirms the decision to
calibrate both ops directly on this machine rather than reuse Xeon's
ratio was the right call; reusing it would have produced a
meaningfully wrong extrapolation for `uncorrelated_location_entropy`.

**Extrapolation** (power-law fit on log(time) vs log(size), 3 valid
points each): `random_location_entropy` -> 18880.2s (5.24h),
`uncorrelated_location_entropy` -> 28565.9s (7.93h) at the full
24,876,978 rows.

**Real full-scale runs**: launched sequentially (`--iterations 1`,
timeout = min(10h, max(3h, estimate$\times$2.5))), `random_location_entropy`
first. As of this interim table update, `random_location_entropy`'s
real run has been going for several hours -- longer than its 5.24h
estimate but still healthy (~95% CPU, stable ~12GB RSS), well inside
its 10h timeout, not yet finished. `uncorrelated_location_entropy`'s
real run hasn't started yet.

**Interim table update (user-requested) using the estimates, not real
measurements**: rather than wait for the real runs to land before
touching the table at all, filled `paper_table.tex`/`paper_table_cleaned.tex`'s
Core i7 Measures Coll./GeoLife row using the two extrapolated skmob
times above combined with fastmob's own already-measured times for
these ops (pandas: 50.03s/76.00s, polars: 5.55s/16.06s for
random/uncorrelated respectively) --

| | $n=4$ (old) | $n=6$ (new, estimated) |
|---|---|---|
| Pandas speed-up | 5$\pm$04$\times$ | 128$\pm$192$\times$ |
| Polars speed-up | 18$\pm$18$\times$ (Presorted) / 19$\pm$21$\times$ (Indexed) | 876$\pm$1423$\times$ |

Marked clearly in `paper_table.tex` with a new $^{\dagger\dagger\dagger}$
footnote (distinct from Xeon's $^{\dagger\dagger}$, since here *both*
ops are estimated, not just one) and in `paper_table_cleaned.tex`'s
prose note. **This is a placeholder pending real numbers** -- once
both real full-scale runs finish, replace the estimated skmob times
above with the real `average_seconds` from
`benchmarks/measures/results/py312_intel_core_i7_10700_16c_geolife_full/checkpoints/measures_skmob_{random,uncorrelated}_location_entropy.json`,
recompute the row, and update/remove the $^{\dagger\dagger\dagger}$
footnote accordingly. If only one op finishes for real before the
session ends, use this machine's own measured ratio (~1.40-1.44x,
*not* Xeon's ~1.94-1.97x) to extrapolate the other, matching Xeon's
own fallback pattern but with this machine's real ratio.

### Ryzen GeoLife entropy re-run (2026-08-25/26 overnight) — real n=6, no extrapolation needed

The initial Ryzen full run (documented above, "Ryzen 9950X3D full run") hit
the same `random_location_entropy`/`uncorrelated_location_entropy` problem
Xeon did, but with a 5400s case-timeout (not Xeon's original 900s) -- still
not enough, both ops recorded `status: timeout` at that ceiling on both
`raw` and `sorted` order, leaving Ryzen's Measures Coll./GeoLife row at
n=4, same as Core i7 and the same gap `paper_table.tex`'s `$^{\dagger}$`
footnote already flagged. The user asked for an overnight re-run with a
much larger timeout specifically to close this gap with real numbers.

Driver: `overnight_ryzen_entropy.py` (session scratchpad), launched
detached via `nohup`/`disown` at 21:27 so it would survive independent of
any single tool call, `--case-timeout-seconds 25200` (7h ceiling) and
`--iterations 1` per op (matching the pattern that worked for Xeon's real
`random_location_entropy` measurement). Verified no other fastmob/skmob
benchmark process was running before launch (`ps aux` check), and ran
nothing else CPU-bound alongside it for the whole ~7.5h duration --
directly applying the lesson from the Xeon overnight run above (own
exploratory commands during a trusted timing run caused a spurious
"hang" there).

**Order-invariance check before deciding how many runs to do:** rather
than assume Xeon's "these ops are order-invariant" finding transfers to
this machine, checked it empirically first using data already in hand --
fastmob's own `raw` vs `sorted` times for both ops (present because only
skmob had timed out, fastmob had already completed both orders):
`random_location_entropy` 17.70s (raw) vs 17.15s (sorted) pandas, 2.41s vs
2.48s polars; `uncorrelated_location_entropy` 26.10s vs 26.44s pandas,
6.03s vs 6.07s polars -- all four pairs agree within ~3%. This justified a
two-phase plan: measure `raw` for real first (cheapest path to a safe
n=6), immediately duplicate into the `sorted` checkpoint slot as a
fallback (tagged with a `duplicated_from_order` key, not silently
reused), then spend any remaining night attempting a *real* `sorted`
measurement into a scratch directory, only swapping it in over the
duplicate if it actually completed `status: ok` -- so a late-night timeout
couldn't clobber the already-safe fallback with a worse outcome.

As it happened, budget was generous enough that all four real
measurements completed cleanly, so the duplicate-fallback path was never
actually needed in the final data (all four numbers below are directly
measured):

| Op | Order | skmob avg (s) | Elapsed wall time |
|---|---|---|---|
| `random_location_entropy` | raw | 2314.4849 | 21:27:34 → 22:45:17 (1.30h) |
| `uncorrelated_location_entropy` | raw | 4456.3302 | 22:45:17 → 01:14:30 (2.49h) |
| `random_location_entropy` | sorted | 2367.4826 | 01:14:30 → 02:32:58 (1.31h) |
| `uncorrelated_location_entropy` | sorted | 4493.2427 | 02:32:58 → 05:03:12 (2.51h) |

Total run time ~7.6h. Raw vs. sorted agree within ~2-3% for both ops (real
measurements this time, not just the fastmob-derived proxy above),
confirming the order-invariance assumption held on this machine too.
Notably these numbers are dramatically faster than Xeon's for the same
ops at the same GeoLife scale (Xeon: 6362s / ~12348s-extrapolated vs
Ryzen: ~2314-2367s / ~4456-4493s) -- consistent with Ryzen's higher
single-thread clock speed mattering a lot for skmob's groupby-apply-bound
entropy implementations.

Checkpoints written directly into
`benchmarks/measures/results/py312_amd_ryzen_9_9950x3d_32c_geolife_full/{raw,sorted}/checkpoints/measures_skmob_{random,uncorrelated}_location_entropy{,_sorted}.json`,
all `status: ok`, `iterations_completed: 1`. The `sorted` two are the
*real* measurements (the driver's own log confirms both replaced their
duplicate placeholders after completing `ok`), not the raw-duplicate
fallback -- fully independent measurements on both orders, unlike Xeon's
column where `uncorrelated_location_entropy` is still an extrapolated
value.

**Table impact:** Ryzen column, Measures Coll./GeoLife (both rows):
**n=4 → n=6**. New footnote `$^{\S}$` added (distinct from Xeon's
`$^{\dagger\dagger}$`, since Ryzen's n=6 is fully real, not partly
extrapolated); `$^{\dagger}$`'s "Core i7 and Ryzen" wording narrowed to
Core i7 only, with a cross-reference to `$^{\S}$` for Ryzen and the
"Mem. Reduc. is n=4 on all three machines" clause updated to explicitly
name Ryzen alongside Xeon (mem-reduc n=4 is unchanged -- peak-heap
tracking for these two ops still wasn't attempted at full GeoLife scale
on this machine, timing-only run). Old n=4 → new n=6 pandas/polars
speed-up means: Presorted 3±02×/18±16× → 54±78×/295±434×; Indexed
5±03×/41±34× → 54±76×/311±424× (see `ryzen_results.json` and
`paper_table_functions.md`'s Ryzen/Measures — Collective/GeoLife section
for full per-op detail).

### Core i7 GeoLife entropy: final outcome (2026-08-26, ~21:45) — both real attempts timed out, estimates stand as final

Closing out the "Core i7 GeoLife entropy timeout fix" section above. Both
real single-iteration full-scale runs ran to their full 10h ceiling
without completing:

| Op | Timeout ceiling | Wall time | Result |
|---|---|---|---|
| `random_location_entropy` | 36000s (10h) | 36107.4s | `status: timeout` |
| `uncorrelated_location_entropy` | 36000s (10h) | 36105.5s | `status: timeout` |

Both runs stayed healthy the entire time (~90-95% CPU, RSS climbing
gradually but not pathologically, ~12-12.4GB peak) -- this wasn't a
hang or a crash, the underlying skmob computation simply didn't finish
within 10 hours on this machine. Both ops overran their own
calibration-derived estimates substantially before eventually timing
out (`random_location_entropy`: 5.24h estimate, still running past 9h;
`uncorrelated_location_entropy`: 7.93h estimate, still running past
9h) -- the power-law fit from 100k/500k/1M-row prefixes captured the
right order of magnitude but clearly underestimated true full-scale
cost on this specific machine, plausibly because the persistent
third-party contention (unlike Xeon's transient, avoidable kind) adds a
compounding effect at larger working-set sizes that the smaller
calibration points didn't fully capture (e.g. cache/TLB pressure from
a much larger per-user group table competing with the other user's
processes' own memory footprint, which calibration at 100k-1M rows
wouldn't stress the same way).

**Consequence for the table**: since neither op produced a real value,
there's nothing to replace the calibration estimate with, and no real
value from either op to derive a better ratio-based estimate for the
other (the originally-planned fallback -- "if only one succeeds, use
the machine's own ratio on the real one" -- doesn't apply when both
fail). The calibration-derived power-law estimates
(`random_location_entropy` ≈18880s, `uncorrelated_location_entropy`
≈28566s) stand as the **final** numbers for Core i7's Measures
Coll./GeoLife row, not a placeholder pending more data. Reworded
`paper_table.tex`'s $^{\dagger\dagger\dagger}$ footnote and
`paper_table_functions.md`'s surrounding text accordingly (both
previously said "still running" / "will be updated once available" --
now say both real attempts were tried and timed out, and the estimate
is the number being reported).

**Contrast with Xeon and Ryzen, worth internalizing**: Xeon got one real
measurement (6362s) and one extrapolated; Ryzen got two real
measurements (2314s/4456s, the fastest of the three machines by a wide
margin -- consistent with Ryzen's higher single-thread clock mattering
a lot for skmob's groupby-apply-bound entropy implementations, a
pattern already noted in the Ryzen section above); Core i7 got zero
real measurements despite trying twice with a combined 20 hours of
compute and the most careful calibration methodology of the three. The
determining factor across all three isn't the harness or the
methodology -- it's each machine's actual availability for a clean,
uncontended multi-hour run, and Core i7's persistent third-party
contention (unlike Xeon's/Ryzen's dedicated availability for these
overnight runs) made that unavailable here. If a real Core i7 number is
ever wanted for these two ops, it needs either a window when this
machine's other tenant isn't running their jobs, or a timeout well
beyond 10h -- not a methodology fix.

The `measures_skmob_{random,uncorrelated}_location_entropy{,_sorted}.json`
checkpoints in
`benchmarks/measures/results/py312_intel_core_i7_10700_16c_geolife_full/checkpoints/`
now carry `status: timeout` with the real 10h wall-clock `reason`
field, documenting the attempt for anyone auditing this later -- not
silently reverted to the pre-attempt state.

One cosmetic side effect: `results/py312_intel_core_i7_10700_16c_geolife_full/measures_benchmarks.json`
(the harness's own suite-level rollup, written fresh at the end of every
`run_table_benchmarks.py` invocation) now only reflects the driver's
last single-op call, not the full 22-op suite -- each calibration/real
run invoked the harness with just one `--names`, and every invocation
overwrites this file from scratch. The individual per-op checkpoints
under `checkpoints/` (what this table's own aggregation actually reads)
are untouched and correct; this rollup file is just stale/reduced, not
a data loss, and wasn't fixed since nothing in this repo's aggregation
pipeline reads it.
