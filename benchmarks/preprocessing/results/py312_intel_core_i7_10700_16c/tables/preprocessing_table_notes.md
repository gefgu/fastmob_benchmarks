# preprocessing Core i7-10700 notes

## Regeneration + gap-fill completed 2026-09-01

`REMAINING_BENCHMARKS_PLAN.md` originally diagnosed this as "just a stale
aggregate on top of complete checkpoints" (only 4 of 25 ops had made it into
`preprocessing_benchmarks.json`/the table despite fastmob checkpoints
existing for all 25). That was correct but incomplete: regenerating from
the full unrestricted case matrix (no `--operations`/`--case-libraries`
filter) revealed **movingpandas and ptrail had zero checkpoints on this
host for any operation at all**, including the original 4 — a genuinely
missing-data problem, not just an aggregation one. `comparison_libraries()`
says 14 of the 21 gap-fill ops have a real movingpandas/ptrail analogue.

Built the missing `ptrail/.venv` (same `uv venv` pattern as
trackintel/transbigdata/movingpandas earlier this campaign) and ran the
full matrix (`--sizes 4000000 -1 --order both`, no `--operations`/
`--case-libraries` filter, no `--rerun`) — 240 cases total. All
previously-existing fastmob/skmob checkpoints were correctly reused (zero
new fastmob computation — safe per CLAUDE.md's fastmob-serialization
rule), only the missing movingpandas/ptrail cases computed fresh.

## movingpandas is frequently too slow to finish within the 30-minute budget

Of the movingpandas cases that had to run fresh, the majority hit the
script's default 1800s (30 min) `--case-timeout-seconds` and are recorded
as `status: timeout` (not `error` -- the harness's own convention, and this
repo's "report the real result, don't silently drop it" rule). At 4M rows:
`compress` (347s) and `segment_observation_gap` (188s) succeeded;
`stay_locations`, `simplify_douglas_peucker`, `simplify_top_down_time_ratio`,
`simplify_max_distance`, `segment_angle_change`, `segment_speed`,
`segment_stop`, `segment_value_change` all timed out. At full scale
(24.9M rows) the pattern is worse: only `segment_temporal` (184s) succeeded
among the ops that hadn't already timed out at 4M; every other attempted
op timed out, including `compress` and `segment_observation_gap` which had
succeeded at 4M. This is a genuine movingpandas scaling limitation at this
row count, not a harness bug -- the timeout cells in `preprocessing_table.tex`
(literal `timeout` text, not a blank or fabricated number) are the honest
result for this comparison.

`ptrail` was much more reliable: `outlier_hampel` and `interpolate_linear`
both succeeded at 4M (49.8s, 20.7s) and `outlier_hampel` succeeded at full
scale too (218.9s); only `interpolate_linear_full` timed out.

## One real bug found and fixed: movingpandas `KalmanSmootherCV` needs `stonesoup`

`preprocessing_movingpandas_smooth_kalman_4M` failed with
`AttributeError: module 'movingpandas' has no attribute 'KalmanSmootherCV'`
-- not a timeout, a missing optional dependency. movingpandas's own README
documents this: the trajectory-smoother classes need the optional Stone
Soup package (`pip install stonesoup`), which wasn't installed when this
venv was built earlier in the campaign. Installed
(`uv pip install --python movingpandas/.venv/bin/python stonesoup`),
confirmed `KalmanSmootherCV` becomes available, and backfilled the
`smooth_kalman_4M` case (the already-failed checkpoint doesn't get retried
automatically by a `--rerun`-less pass, since a checkpoint -- even an error
one -- counts as "already has a result"). `smooth_kalman_full` ran during
the main sweep *after* this fix and correctly got a real `timeout` result
instead of the same `AttributeError`.

## Footgun found while backfilling: a narrow single-case rerun silently wipes the aggregate

After fixing `stonesoup`, the backfill was first run narrowly (`--operations
smooth_kalman --case-libraries movingpandas --sizes 4000000 --order raw`,
matching the one broken case) rather than the full unrestricted command.
This is a real trap in `run_suite()`: `results`/`payload` are built *only*
from `build_cases(args)` for **this invocation's own filters** (each
individual case still correctly reuses its checkpoint if one exists, but
the aggregate list itself is not reconstructed from the full checkpoint
directory) -- so a narrow rerun's `preprocessing_benchmarks.json` gets
overwritten down to just the 1-3 cases that invocation touched, silently
discarding the other 237+ entries from disk (the checkpoint *files*
survive fine; only the aggregate JSON built from *this run's in-memory
`results` list* is affected). Worse, `write_tables()`'s `size =
select_largest_size(rows)` only considers `status == "ok"` rows *within
that same narrow result list* -- the backfilled case was a `timeout`, so
`select_largest_size` found no completed size, returned `None`, and
`write_tables()` silently no-op'd (no error, no warning, table directory
mtime just... didn't change). The command's own printed "Wrote
preprocessing_benchmarks.json" / "Wrote tables under .../tables" lines are
technically true but misleading here -- the JSON *was* written, just
truncated to 1 entry, and "wrote tables" was printed even on the run where
the table write never actually happened (that print statement doesn't
check whether `write_tables` did anything).

**Fix applied**: reran the full unrestricted command (no `--operations`/
`--case-libraries`/case filter) once more after the backfill -- all 240
cases correctly reused from checkpoints (near-instant, no recomputation),
aggregate JSON back to all 240 entries, table correctly shows `timeout` for
`smooth_kalman` now. **Lesson for next time**: never trust a narrow
single-case backfill's own "Wrote ..." output as sufficient -- always
follow it with one full unrestricted regen pass before considering a
backfill actually landed in the aggregate/table.

## What's genuinely `n/a` in the table, and why (not a gap)

`outlier_greedy`/`outlier_smart_greedy`/`outlier_zheng` and all four
`distance_*` operations show `n/a` for the comparison column -- these have
no real skmob/movingpandas/ptrail analogue at all
(`comparison_libraries()` returns an empty list for them), same as on every
other host. Not something to chase.

The one pre-existing `error` unrelated to this session's work:
`preprocessing_skmob_cluster_full` -- present before this campaign began,
not investigated this pass (out of scope for the gap-fill; flagged
separately in `REMAINING_BENCHMARKS_PLAN.md`).
