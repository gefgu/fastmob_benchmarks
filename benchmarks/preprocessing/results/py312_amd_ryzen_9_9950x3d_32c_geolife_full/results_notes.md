# Ryzen 9 9950X3D geolife_full preprocessing extra-ops notes

Covers the 21 fastmob-only preprocessing/trajectory operations added after the
original 4-op (filter/compress/stay_locations/cluster) campaign on this host:
`simplify_{douglas_peucker,top_down_time_ratio,min_distance,min_time_delta,
max_distance}`, `outlier_{hampel,greedy,smart_greedy,zheng}`,
`segment_{angle_change,observation_gap,speed,stop,value_change,temporal}`,
`interpolate_linear`, `smooth_kalman`, `distance_{dtw,frechet,hausdorff,lcss}`.
Driver: `scripts/run_ryzen_preprocessing_extra_ops.sh`.

fastmob's own 42+42 cases (raw+sorted, both backends) all completed `ok` in
well under a second to a few seconds each — no notes needed there. Everything
below is about the movingpandas/PTRAIL comparison side, which is where all
the real findings are: none of these 21 ops has a real skmob analogue (every
`skmob_module_path` in `PREPROCESSING_METRICS` deliberately points at a
nonexistent submodule for this set), so skmob was never in scope here.

## Why `--case-timeout-seconds` is 10800, not the 1800 default

The first attempt used the default 1800s and two ops (`simplify_douglas_
peucker`, `simplify_top_down_time_ratio`) timed out immediately. Checked
this repo's own Xeon column at Brightkite's 4M-row scale (the closest
existing reference) and found `simplify_douglas_peucker` *still times out
there even at a 32000s (~8.9h) budget* — a pre-existing, documented finding,
not something new. The other 11 movingpandas ops range from 32s to 3568s at
4M rows on Xeon, and GeoLife full scale is ~24.9M rows (6.2x more), so a
linear extrapolation alone puts several ops past 1800s and even past a few
hours. Landed on 10800s (3h) as a deliberate, uniform, moderate bound
applied to *every* op — chosen with the user, explicitly accepting that
ops which don't finish in that budget record a real `status=timeout`
checkpoint rather than being retried at an ever-larger timeout. That is
itself a valid, informative result (fastmob finishes these in ~1-4s;
movingpandas can't finish some of them in 3 hours), not a gap.

## Final per-op outcome (raw / sorted)

| op | raw | sorted |
|---|---|---|
| simplify_douglas_peucker | timeout | timeout |
| simplify_top_down_time_ratio | timeout | timeout |
| simplify_min_distance | ok (976.4s) | ok (998.9s) |
| simplify_min_time_delta | ok (219.0s) | ok (221.7s) |
| simplify_max_distance | timeout | timeout |
| outlier_hampel (ptrail) | ok (62.5s) | ok (99.1s) |
| outlier_greedy / smart_greedy / zheng | n/a (no analogue) | n/a |
| segment_angle_change | timeout | timeout |
| segment_observation_gap | ok (524.5s) | ok (528.2s) |
| segment_speed | ok (1892.6s) | ok (1935.4s) |
| segment_stop | timeout | timeout |
| segment_value_change | timeout | **error — see below, not a real timeout** |
| segment_temporal | ok (93.9s) | ok (88.2s) |
| interpolate_linear (ptrail) | ok (314.9s) | ok (337.4s) |
| smooth_kalman | timeout (10800s, retried standalone post-fix) | timeout (10800s) |
| distance_dtw / frechet / hausdorff / lcss | n/a (no analogue) | n/a |

Raw and sorted track each other closely everywhere they both got a clean
run (`ok` times within ~2-8% of each other; every `timeout` case timed out
in both orders too) — no evidence of a genuine raw-vs-sorted performance
difference for movingpandas on any of these ops at this scale.

## `smooth_kalman`: missing `stonesoup` dependency, not a scaling issue

First attempt (raw, mid-campaign) errored immediately:
`AttributeError: module 'movingpandas' has no attribute 'KalmanSmootherCV'`.
Root cause: `movingpandas.__init__` emits (and this venv had been silently
swallowing) `UserWarning: Missing optional dependencies. To use the
trajectory smoother classes please install Stone Soup` — the movingpandas
venv's own setup notes already flagged this as a known, expected gap unless
the smoother classes are needed. They are, for this op. Fixed with
`uv pip install --python movingpandas/.venv/bin/python stonesoup` (mid-
campaign, after phase 3/raw had already fully finished and produced tables
including the erroneous checkpoint). Confirmed fixed: the dependency error
is gone. Both orders now genuinely attempt the computation and both time
out at the full 10800s (sorted during the main driver run, raw via a
standalone retry afterward, since phase 3/raw had already finished by the
time the fix landed) — i.e. `smooth_kalman` behaves like the other
timeout-family ops here (real computation, not fast enough for the budget),
not like the dependency gap that produced the original error.

## `segment_value_change` (sorted): manually killed for host memory safety

Not a real timeout or code error. In raw order this op's RSS climbed to
~47GB and *plateaued* there before timing out cleanly at 10800s — the same
shape every other large-footprint op here showed (`segment_angle_change`
peaked ~31GB, also plateaued). In sorted order it did not plateau: RSS was
still climbing (~640MB/30s, sampled twice) past 61GB with host-available
RAM down to ~16GB and swap down to ~250KB free out of 8GB, i.e. within
roughly 25 minutes of a genuine host OOM if left alone. Killed manually
(`kill -9` on the `/usr/bin/time` wrapper and its child) at that point
rather than risk destabilizing the shared host. The resulting checkpoint's
`reason` field was hand-edited to record this explicitly (see
`sorted/checkpoints/preprocessing_movingpandas_segment_value_change_full.json`)
instead of being left as an unexplained blank `status=error` — the
`average_seconds`/timing fields are genuinely absent (no real measurement),
not a placeholder.

If this op's full-scale sorted number is ever needed for real: rerun it
alone with a lower `--case-timeout-seconds` (say 1800-2400s) specifically to
bound the memory-growth window, or run it in isolation with nothing else on
the host and active `free -h` monitoring, since normal 30-min-cadence
polling was not tight enough to catch the growth before it became urgent.

## Tables: `write_tables` only sees the current invocation's `--operations`/`--case-libraries`

`write_tables()` renders from `payload["results"]`, which is built *only*
from the cases the current invocation's `build_cases(args)` matched — it
does not merge with whatever was on disk before. Two consequences that bit
this campaign and are worth remembering for any future rerun:

1. A narrow invocation (e.g. `--operations smooth_kalman` for the one-off
   post-fix retry) silently produces a table with every *other* row blank
   (`n/a`) and a `preprocessing_benchmarks.json` truncated to just that one
   result — not an error, just easy to miss. `select_largest_size()` also
   only considers `status == "ok"` rows, so a single-timeout-result
   invocation writes *no* table update at all (silently returns early).
   Always regenerate with the *complete* `--operations` list (all 25 ops:
   the original 4 + these 21) to get a correct combined table.
2. `--case-backends pandas polars` filters out comparison-library cases
   too, since their `Case.backend` is `None` -> normalized to `"none"`,
   which isn't in that list. Omit `--case-backends` entirely (or pass
   `pandas polars none`) whenever the invocation is meant to include
   movingpandas/ptrail/skmob rows.

The final, correct regeneration command (reused everything, no new
computation) for each order:

```bash
python3 benchmarks/preprocessing/run_table_benchmarks.py \
    --order {raw,sorted} --data-path data/geolife_{unsorted,sorted}_full.csv \
    --case-libraries fastmob skmob movingpandas ptrail \
    --operations filter compress stay_locations cluster \
        simplify_douglas_peucker simplify_top_down_time_ratio simplify_min_distance \
        simplify_min_time_delta simplify_max_distance \
        outlier_hampel outlier_greedy outlier_smart_greedy outlier_zheng \
        segment_angle_change segment_observation_gap segment_speed segment_stop \
        segment_value_change segment_temporal \
        interpolate_linear smooth_kalman \
        distance_dtw distance_frechet distance_hausdorff distance_lcss \
    --sizes -1 \
    --output-dir benchmarks/preprocessing/results/py312_amd_ryzen_9_9950x3d_32c_geolife_full/{raw,sorted}
```

Including `skmob` here (alongside `movingpandas`/`ptrail`) matters:
`compress`/`stay_locations` declare *both* skmob and movingpandas as valid
comparisons (`comparison_libraries()` returns `['skmob', 'movingpandas']`
for them), and `best_comparison()` prefers whichever is listed first with a
real `ok`/`timeout` status -- skmob already had real checkpoints from the
original 4-op campaign, so including `movingpandas` in `--case-libraries`
for a from-scratch run would otherwise attempt a fresh, expensive,
full-scale movingpandas computation for those two ops purely to populate a
column `best_comparison()` was always going to ignore in favor of skmob.
Two placeholder `status: "skipped"` checkpoints
(`preprocessing_movingpandas_{compress,stay_locations}_full.json`, present
in both `raw/checkpoints/` and `sorted/checkpoints/`) exist specifically to
short-circuit that and are intentional, not stray files.

`raw/tables/` and `sorted/tables/` are otherwise regenerated automatically
by `run_table_benchmarks.py` — never hand-edited directly.
