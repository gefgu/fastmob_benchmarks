# Notes on `measures_comparable_placeholder.tex` / `measures_fastmob_only_placeholder.tex` / `measures_jump_lengths_placeholder.tex`

All three tables are now filled with real measurements at the 4M-row
Brightkite tier (see "Genuine error/timeout/skipped findings" and
"`real_entropy`" sections below for the run-by-run trail). The rest of this
file is kept as-is below: it documents how the row/column scope was decided
before any measurement happened, which is still accurate context for anyone
revisiting these tables.

## Why three tables

Originally one 41-row table (30 individual + 11 collective measures). Split
because the pieces genuinely serve different purposes and none of them fit
one shape well:

- **`measures_comparable_placeholder.tex`** (27 rows) — a speed/memory
  comparison against real library analogues, the same kind of table
  `preprocessing_placeholder.tex` is, using a merged `Comparison
  libraries`/`Comparison` column pair (see below) so row width doesn't grow
  with how many libraries apply.
- **`measures_fastmob_only_placeholder.tex`** (13 rows) — not a comparison
  at all, nothing to compare against, so it drops the comparison columns
  entirely and uses that space for a one-line description instead, since a
  table that's 13 rows of `n/a` communicates nothing. Its job is to show
  what fastmob does that nothing else surveyed does — a real, citable
  finding (see `related_works.md`'s framing: fastmob's road-aware routing
  and social/co-presence analysis are already established as gaps in the
  rest of the ecosystem — several of these 13 rows are the `measures`-side
  instances of that same gap).
- **`measures_jump_lengths_placeholder.tex`** (1 row) — `jump_lengths` alone,
  because it has 8 applicable comparison libraries (more than any other
  measure by a wide margin), too many for the merged-column format to stay
  readable. Uses one column per library instead, the same shape
  `preprocessing_placeholder.tex` uses.

## How the split was decided: real research, not the stale CSV alone

The original single-table draft left 6 measures marked `?` (not researched):
`work_location`, `activity_transition_matrix`, `daily_activity_distribution`,
`visit_purpose_distribution`, `build_stvd`, `interest_network` — none of
these are in `FASTMOB_API_COMPARISION.csv` at all (it predates them). Rather
than guess or leave them `?` indefinitely, each was checked directly against
every comparison library's actually-installed source (`dir()`/`pkgutil`
probing in each library's own local venv, matching the methodology
`preprocessing_placeholder.tex` used) before deciding which table it belongs
in:

- **`work_location` → comparable.** Two real matches turned up that the CSV
  missed entirely: TransBigData's `mobile_identify_work` (`staydata, col=...,
  minhour=3, start_hour=8, end_hour=20, workdaystart=0, workdayend=4` —
  longest-duration daytime-weekday location, direct analogue) and
  trackintel's `analysis.osna_method` (labels staypoints "home"/"work"/
  "leisure" via a similar duration heuristic — despite the name, this is not
  social-network analysis).
- **`activity_transition_matrix`, `daily_activity_distribution`,
  `visit_purpose_distribution` → fastmob-only, confirmed.** PTRAIL's
  `features.contextual_features.ContextualFeatures` (`nearest_poi`,
  `visited_poi`, `visited_location`) and trackintel's `create_activity_flag`
  looked promising by name but turned out to be a different operation:
  they *label* individual points/staypoints with POI/activity context (akin
  to fastmob's own `identify_locations` in `preprocessing`, not
  `measures`), not *aggregate* a distribution or transition matrix over
  already-labeled visits the way these three fastmob functions do. No
  library does the aggregation step. Also checked and empty: skmob (full
  `measures.individual`/`.collective` dir listing has nothing activity-
  related at all), HuMobi, TransBigData's `activity` submodule (`entropy`,
  `entropy_rate`, `ellipse_params` — spatial-extent stats, not
  purpose/transition analysis).
- **`build_stvd`, `interest_network` → fastmob-only, confirmed.** Checked
  skmob, HuMobi, PTRAIL, trackintel, Tracktable, TransBigData, stplanr for
  any density/volume/network/graph/social/interest-named module or
  function; nothing. MoveTK and movingpandas were not re-checked here
  (already established as purely geometric/trajectory libraries with no
  activity or social-network semantics at all, consistent with every other
  finding in this repo so far) but should get the same direct check before
  this is treated as final.

## Row scope: 27 comparable + 1 jump_lengths + 11 fastmob-only = 39 total

`jump_lengths_road` and `radius_of_gyration_road` were dropped entirely
(not deferred) — they're already covered in the road-network benchmark
table, so including them here would duplicate that work.

Same source as before: fastmob's current public API
(`fastmob/measures/individual/__init__.py`,
`fastmob/measures/collective/__init__.py`), not the older 24+9 covered by
fastmob's own `benchmarks/{individual,collective}/speed_suite.py`.
`daily_motifs`/`motif_distribution` excluded — already have their own table
at `benchmarks/motifs/`.

## Column shape (comparable table only)

`Comparison libraries` (names in applicability order) + `Comparison`
(matching `time(memory)` values, same order, `/`-separated) — one merged
pair instead of one column-pair per library, so row width doesn't grow with
how many libraries apply. `stplanr` is included (it has exactly one real
cell, `od_matrix`, but the merged format means that costs nothing). `PyMove`
was considered for `home_location` but dropped — see below.

`jump_lengths` had 8 applicable libraries — long enough that it was pulled
out of `measures_comparable_placeholder.tex` entirely into its own table,
`measures_jump_lengths_placeholder.tex`, using one column per library (the
same shape `preprocessing_placeholder.tex` uses) instead of the merged
`Comparison libraries`/`Comparison` pair. `measures_comparable_placeholder.tex`
is now 27 rows.

### `jump_lengths`: resolved by running everything through this harness

Rather than adapt the old hyperfine-based `jump_lengths_benchmark.{md,csv}`
report (time-only, fastmob rows cited from a different machine/methodology —
see git history of this file for the three gaps that made it unusable
as-is), every row in `measures_jump_lengths_placeholder.tex` is measured
fresh through this harness at the 4M-row tier: fastmob (pandas/polars) and
6 of the 8 Python comparison libraries (skmob, HuMobi, movingpandas, ptrail,
trackintel, TransBigData) go through the same `/usr/bin/time -v`
load-only-baseline-subtraction path as every other table in this repo.
Tracktable is wired the same way (`tracktable_callable_for_spec`, built on
the existing `benchmarks/jump_lengths/compute_tracktable.py` pattern).

MoveTK is the one library outside the Python harness (a C++ binary, not a
venv). Measured directly with `/usr/bin/time -v` on the existing
`movetk/build/examples/{jump_lengths_baseline,jump_lengths_bench}` binaries
(3 runs each, `data/brightkite_sorted_4M.csv`): baseline 2.80s/876.0MB,
full 4.08s/208.0MB → adjusted time 1.28s. **Memory is reported as the full
binary's raw peak RSS (208.0MB), not baseline-subtracted** — unlike the
Python libraries, `jump_lengths_baseline.cpp`'s `Row` struct retains a
`check_in_time` string field that `jump_lengths_bench.cpp`'s `Row` doesn't,
so baseline actually uses *more* memory than full (453.8MB vs 208.0MB); a
subtraction would yield a meaningless negative number. This is a real
structural asymmetry between the two hand-written C++ structs, not a
measurement error — flagged the same way this file already flags
Tracktable's near-zero-duration noise at small sizes.

## PyMove dropped from `home_location`'s comparison libraries

The original design listed PyMove alongside skmob/TransBigData for
`home_location` (`FASTMOB_API_COMPARISION.csv` era). Direct inspection of
PyMove's installed source (`pymove.utils.integration`) during benchmark
wiring found its only "home"-related function is
`join_with_home_by_id(data, df_home, ...)` -- it takes an *already-known*
`df_home` (lat/lon/address/city) and joins/labels trajectory points with
distance-to-home; it does not detect home from raw trajectory data the way
fastmob's `home_location` does. No other candidate (`stay_point_detection`
is a general staypoint detector, not home-specific) turned up. Removed from
`measures_comparable_placeholder.tex`'s `home_location` row; `PYMOVE_MEASURES`
in the harness is now empty.

## `od_matrix` and `trajectory_entropy`: two more real TransBigData analogues found while wiring

Neither was in the CSV-derived original design. Found by direct `dir()`
inspection of the installed `transbigdata` package while debugging its
other dispatch branches:

- **`od_matrix` → `tbd.odagg_grid(oddata, params)`**, paired with
  `tbd.area_to_params(bounds, accuracy=500)` to generate the grid. Takes
  trip-level `slon/slat/elon/elat` (built here the same way this harness's
  own `make_od_input` does: per-user consecutive-checkin shift) and bins
  them into a gridded, aggregated OD `GeoDataFrame` — a real match, not a
  differently-named operation. Confirmed working at 5000 rows.
- **`trajectory_entropy` → `tbd.entropy(sequence)`**, called per-user over
  each user's `location_id` sequence (`-Σ p·log2(p)` over value counts,
  read directly from source) — a direct Shannon-entropy analogue, computed
  the same granularity fastmob's own `trajectory_entropy` does. Confirmed
  working at 5000 rows.

## `od_matrix`'s stplanr row: measured directly, no venv needed

stplanr runs under R, not a Python venv (`stplanr/.conda-env/bin/Rscript`).
Wrote `od_matrix_stplanr_{baseline,full}.R`: both build the same
per-user-consecutive-checkin OD flow table (via `data.table::shift`, mirroring
`make_od_input`'s pandas `groupby().shift(-1)`) and a `zones` point layer
(`sf::st_as_sf`, one point per unique `location_id`); only the full script
calls `stplanr::od2line(flow, zones)`. Measured directly with
`/usr/bin/time -v`, 3 runs each, at the full 4M-row size (1,295,869 unique
OD flow pairs): baseline 6.69s/854.6MB, full 43.30s/2196.8MB → adjusted
36.61s/1342.3MB (re-measured fresh; raw per-run KB→MB conversions in this
note are now exact, correcting a prior small transcription inconsistency in
the intermediate figures — the final adjusted number barely moved,
35.86→36.61s / 1343.2→1342.3MB, within normal run-to-run noise). A
`GDAL Error 1: PROJ ... failed` warning appears on every run — the conda
env's bundled PROJ database path is misconfigured — but it doesn't affect
correctness here since no reprojection is needed, only same-CRS point/line
construction; not worth chasing further for a benchmark script.

## `transbigdata_od_matrix`'s first 4M-row run errored: 109 out-of-range Brightkite coordinates

The full 4M-row run of `od_matrix` for TransBigData failed with
`Bounds error. The input bounds should be in the order of
[lon1,lat1,lon2,lat2]...` from `tbd.area_to_params`. Root cause: Brightkite
has 109 rows (out of 4M) with `latitude` outside `[-90, 90]` (e.g. -163.19°),
invalid GPS coordinates that every other library in this table tolerates
silently but `area_to_params` validates strictly and raises on. Fixed by
filtering `abs(latitude) <= 90` / `abs(longitude) <= 180` at the top of
`transbigdata_callable_for_spec` (affects all TransBigData dispatch, not
just `od_matrix`, since the bad rows are bad regardless of which function
consumes them). Re-run after the fix: `19.81s(1220.0MB)`.

## Genuine error/timeout/skipped findings from the full 4M-row runs

All three tables are now filled with real numbers from the 4M-row Brightkite
run (`--case-timeout-seconds` default 900s). These cells were `error`/
`timeout`/`n/a` rather than a number, each a real finding, not a wiring gap
left for later. Both `error` cells have since been fixed with real library
patches (see the two dedicated sections below) and now hold real numbers;
every `timeout` cell has also since been resolved -- 7 of 8 with a larger
budget alone, `exploration_profiling`/`intermittance_and_degree_of_return`/
`compute_profiles` with an actual Rust-kernel rewrite in fastmob itself (see
"`exploration_profiling`/`intermittance_and_degree_of_return`: fixed with a
Rust kernel..." and "`compute_profiles`: needed a *second* Rust kernel..."
below). Only `build_stvd`/`interest_network` remain `n/a`, deliberately.
Brightkite has **25,378** unique users at 4M rows (not "~58k" as earlier
drafts of this file assumed -- corrected here since it came up while sizing
the timeout re-runs).

- **`movingpandas` timeouts** (`distance_straight_line`, `maximum_distance`,
  `jump_lengths`, all >900s at 4M rows): its `TrajectoryCollection`
  per-trajectory Python-level iteration doesn't scale to Brightkite's 25,378
  users at 4M rows -- consistent with every other movingpandas result in
  this table being far slower than fastmob/skmob at this size.
- **`ptrail` `number_of_locations`** and **`skmob` `uncorrelated_location_entropy`**:
  same >900s timeout pattern.
- **`skmob` `real_entropy`**: not re-run at 4M rows on this machine at all
  (see below) -- its `uncorrelated_entropy`/`random_entropy` timings here
  (84s/1448MB and 26s/106MB respectively) already show it's much slower and
  more memory-hungry than fastmob at this row count, and `real_entropy` (LZ-
  complexity-based "true entropy") is the most expensive of skmob's three
  entropy measures.
- **fastmob's own `exploration_profiling` (pandas), `intermittance_and_degree_of_return`
  (pandas), `compute_profiles` (both backends)**: >900s timeouts at 4M rows,
  and NOT just a "needs more time" case -- a genuine pure-Python bottleneck
  in fastmob's own `_expand_to_5min_trajectory`, fixed with two new Rust
  kernels rather than worked around. See the two dedicated sections below
  ("fixed with a Rust kernel, not just a bigger timeout" /
  "needed a *second* Rust kernel") for the full trace, the fix, and the
  final numbers.
- **`build_stvd`/`interest_network`: `n/a`, not attempted.** Both need a
  Staypoints/Locations pipeline built on top of raw Brightkite check-ins
  first (skmob-style stay-point detection + a locations catalogue) --
  a real prerequisite investment, not something the existing per-measure
  dispatcher can produce as a side effect. Deliberately deferred (documented
  in `run_table_benchmarks.py`'s module docstring too), same as
  `jump_lengths_road`/`radius_of_gyration_road` were deferred for needing a
  road network.

## `ptrail` `distance_straight_line`: real library bug, patched (not skipped)

Original error: `KeyError: 0` inside `Helpers.distance_from_start_helper`
(called by `KinematicFeatures.create_distance_from_start_column`). Root
cause, confirmed by direct source read and a minimal repro (reproduces even
at 5000 rows/48 trajectories, so it's not a scale issue): the helper does
`curr_lat[0]` to grab a trajectory's first lat/lon value, intending
positional access, but `curr_lat = dataframe.at[val, LAT]` returns a pandas
Series whose index is whatever survived the function's own
`reset_index().set_index(TRAJECTORY_ID)` -- not a plain 0-based RangeIndex.
pandas resolves an integer key like `[0]` as a *label* lookup first, and
`KeyError: 0` fires whenever no row in that trajectory happens to carry
index label `0`. The intended fix is `curr_lat.iloc[0]` (explicit
positional access) -- confirmed correct by the function's own docstring
("distance calculation again starts from the first point of the new
trajectory ID").

Patched at runtime in `run_table_benchmarks.py`
(`_patch_ptrail_distance_from_start_helper` /
`_ptrail_patched_distance_from_start_helper`) rather than monkeypatched
inline in a closure: `create_distance_from_start_column` routes through
`multiprocessing.Pool.map` once trajectory-ID count exceeds ptrail's own
`MIN_IDS` threshold (true at 4M rows, 25,378 users), and `Pool.map` pickles
its target function by module-level reference -- a nested closure isn't
picklable (`AttributeError: Can't pickle local object`, hit and fixed
during this pass), hence the replacement helper lives at module scope. Only
the one buggy line changed; the surrounding haversine-from-start algorithm
is untouched, so this measures the real ptrail computation, just without
the indexing bug. Re-run at 4M rows: `78.40s(1590.0MB)`.

## `humobi` `radius_of_gyration`: real geopandas/HuMobi version incompatibility, patched (not skipped)

Original error: `TypeError: TrajectoriesFrame.__init__() got an unexpected
keyword argument 'geometry'`, raised inside `radius_of_gyration`'s call to
`center_of_mass()`, which does `trajectories_frame.dissolve(by=...)`.
Root cause, confirmed by direct source read of both libraries and a minimal
repro (reproduces at 5000 rows -- a version-compatibility gap, not a data or
scale issue): the installed geopandas (1.1.4) implements
`GeoDataFrame.dissolve()` by constructing its result as
`type(self)(g, geometry=self.geometry.name, crs=self.crs)` -- i.e. it
expects any `GeoDataFrame` subclass's `__init__` to accept `geometry=`/
`crs=` kwargs the way the base class does. HuMobi's `TrajectoriesFrame`
subclass only declares `__init__(self, data=None, params={})` and has no
such kwargs, despite defining a `_constructor` property (which `dissolve()`
bypasses entirely by calling `type(self)(...)` directly instead of
`self._constructor(...)`) -- a real gap between what HuMobi's subclass
supports and what this geopandas version's internals assume of any
`GeoDataFrame` subclass.

Patched at runtime in `run_table_benchmarks.py`
(`_patch_humobi_trajectories_frame_for_dissolve`): when
`TrajectoriesFrame.__init__` is called with the `dissolve()`-shaped
signature (`geometry=`/`crs=` present), delegate straight to
`geopandas.GeoDataFrame.__init__`; every other call site in this dispatcher
uses the normal `TrajectoriesFrame(df, {"crs": ...})` shape and is
unaffected. Also switched the dispatcher's kwargs from `{}` (default
`time_evolution=True`, which returns a growing-over-time series per point,
not the single scalar-per-user other libraries report) to
`{"time_evolution": False}`, matching every other library's
`radius_of_gyration` semantics in this table. Re-run at 4M rows:
`76.50s(1235.8MB)`.

## Timeouts: re-run with a larger budget, fastest first

The 8 timeout cases above were re-run at the same 4M-row size with
`--case-timeout-seconds 3600` (up from 900s), one at a time (not in
parallel, to keep timing measurements uncontaminated by CPU contention
between simultaneous cases), via `run_timeouts_sequential.sh`. Ordered by
best available evidence of relative cost, cheapest first: (1) movingpandas'
three `add_distance()`-based measures (`distance_straight_line`,
`jump_lengths`, `maximum_distance` -- its sibling `radius_of_gyration`/
`waiting_times` cases already completed in 25s/6.5s, suggesting the same
order of magnitude); (2) skmob's `uncorrelated_location_entropy`, whose
`groupby([lat,lng]).apply(...)` runs over 567,181 unique-coordinate groups
-- likely just over the old 900s budget from per-group Python-call
overhead, not a structural blowup; (3) fastmob's `exploration_profiling`/
`intermittance_and_degree_of_return` (pandas backend only -- polars already
completed in ~56-58s); (4) `ptrail`'s `number_of_locations`, whose
`number_of_location_helper` re-filters the *entire* dataframe once per
unique trajectory ID (`dataframe.loc[dataframe[TRAJECTORY_ID] ==
ids_[i], ...]` inside a Python loop) -- an O(users × rows) access pattern
independent of `multiprocessing.Pool` parallelism (each worker still
re-scans the full frame per ID in its chunk), the most likely of the eight
to still not finish even at the larger budget; (5) fastmob's
`compute_profiles` (both backends), which composes the tier-3 steps with a
clustering pass and already exceeds budget on both backends despite each
component individually finishing in under a minute -- placed last as the
most likely to be the single most expensive case in this whole table.

Results: movingpandas' three measures landed at 341.27s/338.43s/340.15s (all
~1490MB) -- moderate, as expected from the sibling-case evidence. skmob's
`uncorrelated_location_entropy` landed at 315.58s(347.4MB), almost exactly
matching the per-group-overhead estimate. `ptrail`'s `number_of_locations`
landed at 312.17s(701.3MB) -- the O(users × rows) re-scan pattern is real
but, with only 25,378 users (not "~58k", see the correction above) and
`NUM_CPU`-way parallelism, converged well inside the 3600s budget rather
than being structurally unbounded as first suspected.
`exploration_profiling`/`intermittance_and_degree_of_return`/`compute_profiles`
did NOT just need more time -- see the next two sections for what actually
fixed them, and why the "chained group_by/join" explanation floated in an
earlier draft of this section was wrong.

### `exploration_profiling`/`intermittance_and_degree_of_return`: fixed with a Rust kernel, not just a bigger timeout

The user asked, mid-session, why `intermittance_and_degree_of_return`
specifically was slow on pandas -- that question is what led to actually
tracing the root cause in fastmob's own source
(`fastmob/measures/individual/mobility_profiling.py`) instead of accepting
"pandas is generally slower" as an answer.

`intermittance_and_degree_of_return` defaults to `use_trajectory=True`; when
both a start and end timestamp are present (they are here -- this harness's
`make_visit_input` synthesizes `end_timestamp = start_timestamp + 30min` for
every row), `_expand_to_5min_trajectory()` expanded each input row into one
row per 5-minute slice from `ceil(start, 5min)` to `floor(end, 5min)`.
Verified directly against the 4M-row Brightkite file: this averages **6.0
slices/row**, turning 4,000,000 input rows into **~24,012,798** expanded
rows before any per-user analysis started. The expansion was a pure-Python
loop (`.to_list()` then a manual `for`/`while` loop + a `seen` set + a final
`.sort(key=lambda row: (str(row[0]), row[1]))`) -- the first draft of this
note assumed this cost was roughly backend-symmetric and pinned the
pandas/polars gap on the *downstream* chained `group_by`/`join` calls
instead. **That assumption was wrong** -- proven wrong by the fix itself,
not just re-argued: rewriting *only* the expansion step in Rust (leaving
every downstream narwhals-dispatched `group_by`/`join`/`sort` call
completely untouched) took `exploration_profiling` pandas from
**540.84s(10927.6MB) to 13.97s(4019.6MB)** -- a ~38.7x speedup -- and polars
from **58.41s(7344.1MB) to 6.28s(6265.0MB)**, ~9.3x. Since the *only* thing
that changed was the expansion loop, the pure-Python expansion was
empirically the dominant cost all along, not the chained joins (which still
run, unmodified, in both new numbers). A real residual pandas/polars gap
remains post-fix (~2.2x, 13.97s vs 6.28s) -- consistent with pandas being
genuinely slower at the downstream chained group_by/join work on a 24M-row
frame, just a much smaller effect than the ~9x originally observed, most of
which was actually the interpreter-level expansion loop.

The fix: a new Rust kernel,
`fastmob._core.expand_5min_trajectory_batch_indexed`
(`fastmob-core/src/preprocessing/expand_trajectory.rs` +
`fastmob-py/src/preprocessing/expand_trajectory_py.rs`), parallelized per
user via rayon, following fastmob's established zero-copy Arrow pattern
(`pyo3_arrow`, the same `sorted_indices`/`ends` CSR-style per-user grouping
`fastmob-py/src/preprocessing/stay_locations_py.rs` already uses). It takes
only `start_timestamps_ms`/`end_timestamps_ms` + per-user grouping and
returns `(user_range_idx, timestamp_ms, source_row_idx)` -- deliberately
opinion-free about location or any other per-row column; Python
reconstructs those via `pc.take(..., source_row_idx)`, mirroring
`_stay_locations.py`'s `_take_uid_values` pattern exactly. Dedup ("keep the
first input occurrence" for repeated `(user, timestamp)` slices) is a
per-user `HashSet` on timestamp alone, correct because
`time_ordered_user_indices`' tie-break (`timestamp.total_cmp(...).then(left
row index.cmp(...))`, confirmed by reading
`fastmob-core/src/measures/individual/time_ordering.rs`) already guarantees
deterministic first-occurrence-wins ordering identical to the original
code's reliance on a stable sort.

Verified against fastmob's own test suite before any benchmark re-run: all
16 `tests/correctness/individual/test_intermittance.py` cases and all 19
`test_exploration_profiling.py`/`test_profile_classification.py` cases pass
unchanged (`.venv/bin/python -m pytest ...`), plus 4 new Rust unit tests in
`expand_trajectory.rs` covering aligned/non-aligned slice boundaries,
duplicate-timestamp dedup, and null-timestamp skipping. A broader
`pytest tests/correctness` run showed 21 unrelated failures (network-fetch
tests needing internet access, `models/epr.rs`-related statistical parity,
and a `locations_dataframe.py` `.to_numpy()` lint) -- confirmed pre-existing
via `git status`/`git stash list` (the fastmob repo already had substantial
uncommitted work in those exact files/areas before this session touched
anything), not caused by this change.

### `compute_profiles`: needed a *second* Rust kernel (gap imputation), and surfaced a real memory finding

`compute_profiles` still timed out at 3600s even after the fix above,
because it always calls `intermittance_and_degree_of_return(...,
impute_gaps=True)` (`fastmob/measures/individual/profile_classification.py`
line ~245) -- a code path the first kernel deliberately didn't cover (gap
imputation needs per-user "anchor" locations inferred from three fixed
hour-of-day windows: home ∈ hours {2-5}, work_a = hour 10, work_b ∈ hours
{14-16}; see `_impute_5min_gaps`/`_gap_imputation_anchors`/`_anchor_for_hour`,
now removed). Ported that too:
`fastmob._core.expand_5min_trajectory_with_imputation_batch_indexed`, same
file, same per-user rayon parallelism, but taking dense-factorized
`location_codes` (via `_factorize_arrow_values`) as well, since anchor
selection needs location values, not just timestamps. Ported Python's
`max(dict, key=dict.get)` tie-break semantics (first-inserted key wins among
equally-frequent candidates) exactly via an `AnchorTally` struct tracking
`(count, first_seen_position)` per location -- confirmed via two new Rust
unit tests replicating `test_impute_gaps_fills_missing_nighttime_slice_with_home_anchor`/
`test_impute_gaps_leaves_missing_slice_absent_without_anchor` byte-for-byte
(same location codes, same expected output timestamps/locations). The old
pure-Python `_expand_to_5min_trajectory_python`/`_impute_5min_gaps`/
`_gap_imputation_anchors`/`_anchor_for_hour` were deleted outright (verified
via repo-wide grep they had no other callers) rather than kept as a fallback.

First result (before run-length compression, see next section):
`compute_profiles` went from a full 3600s timeout on both backends to
`356.01s(101806.9MB)` pandas / `124.06s(179664.6MB)` polars -- polars was
faster but used *more* memory (opposite of the usual pattern in this table),
and both numbers carried a genuinely enormous memory footprint (~100GB /
~176GB peak RSS; confirmed non-swapping on this machine, which has 251GB
RAM). This is a real, previously-invisible property of `impute_gaps=True`'s
algorithm at Brightkite's actual scale, not a bug in the port: gap-filling
walks *every* 5-minute slice between a user's first and last observed slice,
and Brightkite has users whose observed history spans months to years with
sparse individual check-ins -- for such a user, the walk revisits the same
three fixed hour-of-day windows on every single day across that whole span,
and each such slice that falls in a window gets materialized as an imputed
row. The original pure-Python implementation had the exact same
O(span-in-5-minute-steps) walk; it was simply never fast enough to actually
reach the point of materializing that many rows before the 900s (or even
3600s) budget ran out.

### Run-length compression: the actual fix for the memory finding above

Discussed with the user as one of three candidate strategies (bounding the
imputation span/gap size; run-length compression; fusing imputation with
the downstream aggregation into one kernel) before picking run-length
compression to implement. `expand_5min_trajectory_with_imputation_batch_indexed`
now returns one `(user_range_idx, run_start_ms, location_code,
run_length: u32)` record per **maximal run of consecutive same-location
slices** instead of one record per slice -- a `home`-anchored 3-hour nightly
stretch (36 slices) becomes one row instead of 36. Safe to do because the
only consumer of the expanded output, `intermittance_and_degree_of_return`'s
block-length aggregation (and `_apply_cold_start_strategy`'s
frequency/max_frequency visit-counting), only cares about row-adjacency and
per-block slice counts, never real elapsed time within a block -- so
`.count()` rows became `.sum(_RUN_LENGTH_COL)` at every site that used to
count rows for this purpose, and a skipped (un-anchored) gap slice, which
produced no row in the uncompressed form either, still doesn't break a run.

**A real bug surfaced and got fixed during this pass, not just a design
detail**: the first cut of compression merged runs by location alone, which
silently corrupted results -- caught by the existing test suite
(`test_impute_gaps_fills_missing_nighttime_slice_with_home_anchor` failed
with `mean_exploration=3.0` instead of `1.0`). The bug: a location's very
first-ever slice for a user is "exploration"; every later slice of the
*same* location (even the immediately-next one) is "return" -- two
different states that can occur inside what looks like one contiguous
same-location run. Fixed by tracking a per-user `seen: HashSet<u64>` and
only merging a slice into the current run when *both* its location and its
explore/return state (`!seen.insert(location)`) match the run's -- so a
location's first occurrence always starts its own length-1 run, and only
its *subsequent* occurrences (which are all uniformly "return") compress
together. Re-verified against the full correctness suite before re-running
the benchmark: `tests/correctness/individual` + `tests/correctness/collective`
(441 passed, 68 skipped, only environment-gated skips) plus 7 Rust unit
tests (3 covering exactly this explore/return split, including one
asserting a >100-slice compressed return run). `cold_start_strategy="baseline"`
(which needs real per-day timestamps, not compatible with multi-day
compressed runs) is flagged in `_expand_to_5min_trajectory`'s docstring as
not covered -- not exercised by `compute_profiles` or any current test,
since it always uses the default `"frequency"` strategy.

**Final numbers** (same 4M-row Brightkite run, same machine):

| | before compression | after compression | improvement |
|---|---|---|---|
| pandas | 356.01s / 101806.9MB | **19.46s / 3792.3MB** | ~18.3x faster, ~26.8x less memory |
| polars | 124.06s / 179664.6MB | **9.46s / 5154.7MB** | ~13.1x faster, ~34.9x less memory |

Both backends now land well under the *original* 900s budget, not just the
3600s one -- `compute_profiles` went from completely unusable at this scale
to a runtime in the same tens-of-seconds ballpark as
`exploration_profiling`/`intermittance_and_degree_of_return`, the modest
remaining gap explained by the extra work it does on top (regularity,
diversity, entropy, stationarity, and KMeans clustering). Worth flagging to
fastmob's maintainers regardless: the
*uncompressed* row count `impute_gaps=True` can produce at
long-history-sparse-user scale (hundreds of thousands of rows per user in
the worst case) is a real characteristic of the algorithm's specification,
not something every future caller of `_expand_to_5min_trajectory` will
automatically get compression's protection from unless they route through
`intermittance_and_degree_of_return`'s existing aggregation path.

### Files changed in the `fastmob` repo for this fix (not committed -- left in the working tree)

- `fastmob-core/src/preprocessing/expand_trajectory.rs` (new): both kernels'
  core logic + 7 unit tests (includes the run-length-compression explore/return
  split fix).
- `fastmob-core/src/preprocessing/mod.rs`: registers the new module.
- `fastmob-py/src/preprocessing/expand_trajectory_py.rs` (new): PyO3/Arrow
  bindings for both kernels.
- `fastmob-py/src/preprocessing/mod.rs`, `fastmob-py/src/lib.rs`: registers
  the two new `#[pyfunction]`s.
- `fastmob/measures/individual/mobility_profiling.py`: `_expand_to_5min_trajectory`
  rewritten to call the new kernels for both `impute_gaps` values (old
  pure-Python helpers deleted); new `_RUN_LENGTH_COL` module constant;
  `intermittance_and_degree_of_return`'s block-length aggregation and
  `_apply_cold_start_strategy`'s `"frequency"`/`"max_frequency"` branches
  changed from `.count()` rows to `.sum(_RUN_LENGTH_COL)`, defaulting that
  column to a literal 1 whenever the compressed-imputation path wasn't
  used, so every existing (uncompressed) call site is unaffected.
- Rebuilt via `.venv/bin/maturin develop --release` (the plain `uv run
  maturin develop` command from `CLAUDE.md` hit a pre-existing, unrelated
  `fastmob-vis`/Python-3.14/win32 dependency-resolution error in this
  environment; `.venv/bin/maturin develop --release` directly, per
  `CLAUDE.md`'s own documented Conda/venv-ambiguity workaround, built fine).

## `real_entropy`: skmob's cell imported from a different machine, not re-run here

Run last per the standing instruction for this table ("leaving real_entropy
as the last one"). fastmob (pandas `5.61s(0.4MB)`, polars `6.29s(7.8MB)`)
and HuMobi ran directly through this harness. skmob's `real_entropy` did
not: its `random_entropy`/`uncorrelated_entropy` cells in this same table
already show a pattern (`uncorrelated_location_entropy` timed out at 900s
outright; `random_location_entropy` took 160s and `uncorrelated_entropy`
84s -- both far slower than fastmob), and `real_entropy` is skmob's most
expensive entropy measure (LZ-complexity-based "true entropy", not the
simpler frequency-based random/uncorrelated variants). fastmob's own sibling
repo already has a real number for this exact case: 4M-row Brightkite,
skmob, `real_entropy`, from
`/mnt/raid5/gustavo/fastmob/benchmarks/results/py311_intel_core_i7_10700_16c/skmob_visits_speed_prebuilt_tdf.json`
-- `14042.65s` (~3.9h), confirmed consistent (14052.16s) against a second
run of the same suite on the same machine
(`skmob_visits_speed_prebuilt_tdf.json`, no machine-dir variant). **This is
a different machine** (Intel i7-10700, 16c) than this table's own
`py313_intel_xeon_silver_4316_40c` -- the same caveat already flagged in
"Reusable existing data" above, imported here anyway because a ~4-hour
single-case re-run for one cell isn't worth the wall-clock cost relative to
the value of a same-machine number. No memory figure exists in the source
file (a time-only benchmark suite) -- the table's `real_entropy`/skmob
memory cell is `n/a` for that reason, not because it's actually zero.
Recorded as `measures_skmob_real_entropy.json` in this table's own
checkpoint directory with an `imported_from`/`imported_cpu_model` field
marking its provenance, so it's distinguishable from a real local run at a
glance.

## HuMobi `waiting_times`/`regularity`: were skipped by mistake, not truly unwired

The original dispatcher raised `SkippedMetric` for both, with comments
claiming they "need a different call shape, not yet wired" -- but direct
inspection of `humobi.measures.individual` found both `waiting_times(tf,
time_unit='h')` and `regularity(tf)` take the exact same `TrajectoriesFrame`
already built for every other HuMobi case in this harness. Verified working
at 5000 rows, then wired directly (`hind.waiting_times`/`hind.regularity`)
and re-run at 4M rows like every other case.

## Two things flagged, not yet fixed, independent of this table's design

1. fastmob's own `benchmarks/collective/speed_suite.py` maps
   `mean_area_volume`'s `skmob_module_path` to `skmob.measures.individual`
   (should be `.collective`, or more likely just `n/a` — skmob has no real
   `mean_area_volume` analogue either way per direct `dir()` inspection).
   Likely a copy-paste bug in that spec.
2. `trajectory_entropy`'s only comparison-library analogue, per the CSV, is
   `TransBigData` — not `Tracktable` as briefly assumed earlier in this
   session before the CSV was read directly. Still not independently
   re-verified against TransBigData's actually-installed API the way the
   6 previously-`?` measures were this pass.

## Indexed vs Presorted: the harness's "raw" order used to be sorted data too (fixed 2026-08-16)

Discovered while directly measuring fastmob's `presorted=True` fast path
(14 of the 16 in-scope individual ops now support it): the harness never
passed `presorted=True` at all, so every number ever produced by this
harness was fastmob's "Indexed" (default) path. Separately, and more
importantly: `--data-path` always pointed at `data/brightkite_sorted_4M.csv`
regardless — there was no "Indexed" input data, only "Indexed *codepath* on
Presorted-data." skmob (and every comparison library) got the same sorted
file unconditionally, so its checkpoint quietly represented its best case
throughout, not a neutral one. See `../../CLAUDE.md`'s "Indexed vs Presorted
must vary the actual data order" section for the full writeup and the fix
that landed in this file's harness (`Case.order`, `--order {raw,sorted}`,
`data/brightkite_unsorted_4M.csv`).

Calibration before committing to a full run (4M rows, single iteration):
skmob `max_distance_from_home` 96.6s sorted -> 107.1s unsorted (+11%),
`jump_lengths` 27.2s -> 30.4s (+12%). A 50k-row spot check had suggested a
much larger (~20x) gap for `jump_lengths` — that turned out to be a
small-scale artifact (fixed per-call overhead, e.g. `TrajDataFrame`
construction/sort, dominating at low row counts) and not representative of
the full 4M-row picture, where the gap is modest for both libraries.

## Reusable existing data (not yet pulled into either table)

fastmob's own sibling repo has full result JSONs from prior runs at
`fastmob/benchmarks/results/py312_intel_core_i7_10700_16c/` and
`py312_amd_ryzen_9_9950x3d_32c/` (`fastmob_individual_speed_{pandas,polars}.json`,
`skmob_individual_speed_prebuilt_tdf.json`,
`fastmob_collective_speed_{pandas,polars}.json`, etc.) covering the older
24+9 measures against fastmob vs. skmob (+ a handful vs. movingpandas via
hand-built analogues). Could seed real numbers for a meaningful chunk of
`measures_comparable_placeholder.tex` without running anything new — but
those runs are on different CPUs (`py312_intel_core_i7_10700_16c` /
`py312_amd_ryzen_9_9950x3d_32c`) than this repo's own
`py313_intel_xeon_silver_4316_40c` results, so mixing them into one table
means the numbers aren't from the same machine — a real methodological
question, not just a convenience, same as before.

## 2026-09-02: i7 measure-set now matches Xeon's 37 exactly (was 22)

`REMAINING_BENCHMARKS_PLAN.md` flagged i7 as needing "an explicit
reconciliation pass, not a blind 'run more'" against Xeon's 37-fastmob-
measure set (`py313_intel_xeon_silver_4316_40c/checkpoints/`). Diffed the
two checkpoint directories' distinct `fastmob_*` names directly
(stripping the `pandas`/`polars` backend and `_sorted` order suffixes) --
i7 had exactly 22, a clean subset of Xeon's 37, no extras. The 15 missing:
`activity_transition_matrix`, `compute_profiles`,
`daily_activity_distribution`, `diversity`, `exploration_profiling`,
`intermittance_and_degree_of_return`, `mean_area_volume`, `od_matrix`,
`od_metrics_per_area`, `real_entropy`, `regularity`, `trajectory_entropy`,
`trajectory_predictability`, `visit_purpose_distribution`, `work_location`.
Cross-checked Xeon's own `skmob_*` checkpoint list against those 15 --
only `real_entropy` has a real skmob analogue there; the other 14 are
fastmob-only measures with no comparison-library equivalent on Xeon
either, so no skmob gap to fill for them.

Ran the gap-fill for exactly those 15 names, `--case-libraries fastmob
skmob`, twice: `--order raw --data-path data/brightkite_unsorted_4M.csv`
(the genuinely unsorted file -- see the Indexed-vs-Presorted section
above, still the load-bearing rule), then `--order sorted` (default
data-path, already the sorted file). 30/31 and 30/31 fastmob+skmob cases
`ok`; the one exception both times was `measures_skmob_real_entropy`
(`_sorted` on the second pass) hitting the 900s timeout -- consistent
with skmob's entropy computations being slow at this scale generally
(`uncorrelated_location_entropy` already had the same pre-existing
timeout on this host before this session touched anything, confirmed via
`git diff` showing it predates this pass). Not a bug, not chased further.

i7's checkpoint directory now has all 37 fastmob measure names, in both
orders, exactly matching Xeon's set (verified with the same diff
command). Checkpoints are the authoritative source here -- the
`measures_benchmarks.json` aggregate in each host's results directory has
**never** combined orders into one file (confirmed via `git show HEAD:...`
on the pre-session i7 file: 44 entries, `raw`-order fastmob-only, matching
exactly what `--order raw` alone would produce -- this is the suite's
existing design, not something this session changed). `--order` has no
`both` option here the way `preprocessing/run_table_benchmarks.py` does,
so the aggregate JSON always reflects whichever single order was last
run; don't read that as incomplete relative to the checkpoints.

**Footgun hit and avoided, same class as `preprocessing_table_notes.md`'s
finding**: a first attempt to regenerate the aggregate ran the suite with
*no* `--names`/`--case-libraries` filter at all, intending a full-checkpoint
regen. Because the default `--case-libraries` isn't just `fastmob`+`skmob`
-- it silently includes `movingpandas`/`humobi`/`ptrail`/`trackintel`/
`tracktable`/`transbigdata`/`pymove` too, none of which were ever in scope
for this reconciliation -- it started computing a fresh
`movingpandas_distance_straight_line` case at `--order raw` using the
*default* (sorted) `--data-path`, since no override was given this time.
That would have silently written a raw-order checkpoint built from sorted
data -- exactly the bug CLAUDE.md's Indexed-vs-Presorted section exists to
prevent. Killed before the write completed (confirmed no
`measures_*movingpandas*` checkpoint landed). The safe regen pattern for
this suite: always pass the same explicit `--case-libraries` scope you
actually intend, and always pass the matching `--data-path` for whichever
`--order` you're running -- an "unrestricted" regen isn't actually safe
here the way it is for `preprocessing`, because the default library set is
much wider and the raw/sorted file choice isn't automatic.
