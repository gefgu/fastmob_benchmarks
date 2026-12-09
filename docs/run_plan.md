# Plan v3 (final): the definitive benchmark run

Status **Wave 1 harness implemented; G0 passed; definitive measurements pending owner acceptance of the estimate.**
The [methodology](../METHODOLOGY.md) and [coverage matrix](coverage_matrix.md) describe the current harness. v2 was audited by an independent Opus pass ("implement after fixes"); section 14
maps every finding to its fix. Facts below marked "observed" were read on this host on 2026-12-03.

## 1. Goal and non-goals

Goal: one complete, resumable, single-host run of every comparable function, fastmob 0.3.4 against every comparison
library, published as CSVs plus `RESULTS.md` (`published/`) with raw checkpoints archived on Zenodo. Wave 1 (core
comparison suites) is published after G1; wave 2 (staged suites and extras) follows with the same machinery.

Non-goals: no new libraries or functions; no hand-written modin/dask/duckdb baselines (fastmob input backends only:
pandas, polars, and a pyarrow probe in wave 2); no cross-host claim (a second host comes later; results are host-keyed and
the export is multi-host ready); no re-run of the `pre-protocol-archive` tag; `radius_of_gyration_30gb` and `stvd_emd`
stay manual.

**Versions are result identity.** A result is keyed by fastmob's environment and by the comparison library's own
environment (section 3). fastmob 0.3.5, or any library upgrade, is measured later as a new row set beside the old one and
never overwrites it. Comparison-library rows are reused across fastmob versions when that library's environment, the
measurement-code hash and the data are unchanged.

## 2. Host preconditions (`campaign.py preflight`)

| Item | Observed 2026-12-03 | Required |
|---|---|---|
| CPU | 40 logical cores (SMT `on`), turbo on (`intel_pstate/no_turbo` = 0) | recorded, not changed |
| Governor | `schedutil` | `performance` on every CPU (sudo `cpupower frequency-set -g performance`); refuse otherwise |
| Other load | 3 `trunk(...) daemon launch` processes at ~100% CPU each (since Sep 2); a vLLM `EngineCore` (~16% CPU, 7 GB RSS) | no foreign process above 5% CPU over a 60 s sample; **these must be stopped by the owner** |
| RAM / disk | 251 GB total, 223 GB available; 20 TB free on `/mnt/raid5` | >= 200 GB available; >= 200 GB free under the results root |
| Interpreters | no `.venvs/` and no `<LIB>_PYTHON` set; envs exist at `<repo>/<lib>/.venv` (Python 3.11.15; sparkmobility 3.12.12) | every library resolves through `benchmarks/_common/env.py::resolve_python` (export `<LIB>_PYTHON`, or recreate `.venvs/` with `scripts/setup_benchmark_env.sh`); as observed, every comparison case would be recorded `skipped: venv python not found` |
| Env pins | `benchmarks/environments/<lib>.txt` (`sparkmobility.frozen.txt` for Spark) | each interpreter's installed `name==version` set matches its pin file |
| Memory counter | | `/proc/self/clear_refs` writable (else every memory value is `unavailable`) |
| Code | `docs/run_plan.md` untracked | measurement-code files clean (doc changes are allowed) |
| Wave 2 only | | Java 11 (Spark), Docker + R (network), built MoveTK, YJMob parquet (else recorded `skipped: input absent`) |

Preflight writes `campaign_state/host_facts.json` (CPU model, cores, governor per CPU, turbo, SMT, kernel, load sample)
and `campaign_state/envs.json` (interpreter path, Python version, `env_id` per library). It re-runs at every unit start;
a change in governor, host or any `env_id` stops the run.

## 3. Identity, currentness and layout

**env_id** (W1) = `<dist>-<version>+<h8>`, where `h8` is the first 8 hex of sha256 over the interpreter's Python
version and its sorted installed `name==version` list (read with `importlib.metadata`, once per run). fastmob rows carry
fastmob's `env_id` (it covers polars, pandas, numpy); comparison rows carry their own library's `env_id` only.

**Measurement-code hash** = sha256 over `benchmarks/_common/**` (including `cpp/bench_protocol.hpp`), every runner and
child script the stage uses (`benchmarks/<suite>/run_table_benchmarks.py`, staged suites' `compute_*.py`/`utils.py`,
MoveTK drivers), and `benchmarks/correctness/`. Docs, tests, export and `campaign.py` are excluded.

**Data lock** (`campaign_state/data.lock`): sha256 of an explicit file list, never a directory walk: every ladder file
(section 4.2, including smoke, probe and correctness rungs), `geolife_{sorted,unsorted}_full.csv`,
`brightkite_users_full.csv` and its campaign-built unsorted counterpart. Wave 2 appends (never edits) Spark parquets, YJMob tiers and
MoveTK inputs. Excluded: `data/.checksums.json` (written by `datasets.sha256_of`), stage caches (moved under the results
root, see below), files no stage reads (e.g. the 30 GB `geolife_full_locid_30gb.csv`, the 4M Brightkite head), and live
Overture fetches: each `network` checkpoint records the fetch UTC time, the sha256 of the query parameters and of the
fetched bytes. Full re-hash at preflight and at each wave start (about 5 GB in wave 1); a (size, mtime_ns, inode) check at
each unit start.

**Checkpoint layout** (replaces `benchmarks/<suite>/results/<slug>/checkpoints/`):

```
<root>/                                     results/ (campaign)   results_smoke/ (G0 only)
  campaign_state/  ledger.json  data.lock  plan.sha256  host_facts.json  envs.json  backend_probe.json
  runs/<host_slug>/<default|threads1>/<suite>/checkpoints/<library>[-<backend>]/<env_id>/<case>.json
  runs/<host_slug>/<default|threads1>/<suite>/superseded/<utc>/...   (stale checkpoints are moved here, never overwritten)
  stage/<suite>/<input_sha12>/...           Spark subsets and stays, staged-suite predecessor outputs
  probes/  correctness/<host_slug>/<fastmob env_id>/verdicts.json
```

`host_slug` is today's `sysinfo.build_env_slug` without the threads suffix (`py312_<cpu>_40c`); the version never enters
the slug, so the export's host derivation keeps working (W5 makes `suite_and_host` find the slug ancestor in either
layout). `<case>` includes rung and order, so no two cases share a file (fixes measures' size-less name).

**Currentness** (W1, one helper `common_runner.checkpoint_state(old, expected, phase)` used by preprocessing, measures
and sparkmobility, replacing `checkpoint_is_current` in the first two and `is_current_checkpoint` in the third):

- *current*: same path (so same env_id) and equal `code_hash`, `data_file_sha256`, `iterations_requested` (5),
  `threads`, `data_order`, `fresh_input_per_call`, `timeout_seconds`, and `memory_method` in
  `{vmhwm_reset, psutil_tree_peak_over_pre_call}` or memory still pending. SparkMobility's psutil method is accepted (today
  `runner.py:189` accepts only `vmhwm_reset`/`unavailable`, so every Spark row is re-measured on every run).
- *stale*: anything else at the same path; moved to `superseded/` and re-measured, announced in the log and ledger.
- *settled* (speed): current and status `ok`, `timeout`, `skipped` (including monotone-censored, section 4.6), or `error`
  after one retry.
- *settled* (memory): speed status is not `ok` (memory `n/a`), or each memory mode is `ok`, `timeout`, or
  `error`/`unavailable` after one retry. Today `unavailable` counts as current in all three runners and is never retried.

`--accept-drift` lets a unit continue after a code-hash change; the old and new hashes are recorded in the ledger and
each checkpoint keeps the hash it was measured with.

## 4. What is measured

### 4.1 Tiers (frozen in `benchmarks/campaign_plan.json`)

Rule: tier 1 = functions with at least two comparison libraries in the runners' spec tables
(`preprocessing.comparison_libraries`, `measures.comparison_libraries`), plus a short named canonical list. Generated
once by `campaign.py plan --freeze` (refuses if the file exists), committed before any result; its sha is pinned in the
ledger and any later edit makes `campaign.py` refuse. A test checks the tiers partition `PREPROCESSING_METRICS` and
`ALL_METRICS` and that the rule reproduces tier 1.

| Suite | Tier 1 by rule | Canonical additions | Tier 2 |
|---|---|---|---|
| preprocessing (25) | `compress` (skmob, MovingPandas), `stay_locations` (skmob, MovingPandas) | `filter`, `simplify_douglas_peucker`, `segment_stop`, `interpolate_linear` | other 15 operations, plus `distance_{dtw,frechet,hausdorff,lcss}` (fastmob only, no order or size axis) |
| measures (37) | `jump_lengths` (7 libs), `radius_of_gyration` (5), `distance_straight_line` (4), `number_of_locations`, `waiting_times` (3), `home_location`, `work_location`, `maximum_distance`, `random_entropy`, `real_entropy`, `uncorrelated_entropy`, `location_frequency`, `mean_square_displacement`, `visits_per_location`, `od_matrix` (2) | none | other 22 |

Within a tier the plan order is "most comparison libraries first, then name". v2's lists broke its own rule (A1 held
seven single-library operations; B1 missed `work_location`, `mean_square_displacement`, `visits_per_location`, `od_matrix`).

### 4.2 Size ladder: materialised, nested, seeded user samples (W6)

Built before the data lock by `scripts/build_user_ladder.py` (registered in `scripts/data_manifest.json`). One seeded
permutation of user ids per dataset (seed in `campaign_plan.json`); rung *n* = the first *n* users of the permutation, so
rungs are nested. Each rung is written twice under `<campaign root>/ladder/`: `<ds>_<rung>_sorted.csv` (by user, time) and
`<ds>_<rung>_unsorted.csv` (a seeded row shuffle of the same rows), so **Indexed always reads a genuinely unsorted
on-disk file and both orders process identical rows**; the `shuffled_head` path is removed. `<campaign root>/ladder/ladder.json`
records seed, permutation sha256, user-id-set sha256, user count, row count and file sha256 per rung. The full GeoLife rung
reuses the existing pair. The full Brightkite rung reuses `brightkite_users_full.csv` for Presorted and uses a seeded row
shuffle of that entire file for Indexed. The builder writes `brightkite_b51406_unsorted.csv` under the campaign ladder,
registers it in the ladder manifest, and includes it in the data lock. All libraries, both orders and SparkMobility
(parquet per rung, wave 2) read the same logical rows.

| Dataset | Users / rows (observed) | Measured rungs (users) | Auxiliary rungs |
|---|---|---|---|
| GeoLife | 182 / 24,876,978; median 35,181.5 points per user; 24 users under 1k, 64 under 10k | g5, g20, g60, g182 = full | `gsmoke` (permutation order, users < 20k points, until >= 50k rows); `gprobe1M` (users <= 200k points, until >= 1M rows); `gcheck10k` (users <= 3k points, until >= 10k rows) |
| Brightkite | 51,406 / 4,747,281 (`brightkite_users_full.csv`); median 11 check-ins per user | same user fractions as GeoLife: b1412, b5649, b16947, b51406 = full | `bsmoke` (>= 50k rows), `bprobe1M` (>= 1M rows), `bcheck10k` (>= 10k rows) |

Row counts per rung are whatever the seed yields; they are recorded and reported, never tuned. measures moves from the
4M-row head (`brightkite_sorted_4M.csv`, 25,378 users) to this ladder.

### 4.3 Order axis (W14)

- Indexed (`raw`) = the rung's unsorted file, no flag, every library. Presorted (`sorted`) = the rung's sorted file plus
  the flag for every fastmob function whose pinned signature accepts one. Observed in fastmob 0.3.4 by signature
  introspection: `is_sorted` in `preprocessing.filter`, `segment`, `simplify`; `presorted` in
  `preprocessing.trajectory_to_od`, `trajectory_to_trips`; no measures function accepts either. Keyed by the fastmob
  **function**, not the operation name, so `outlier_*` (which call `filter`) and every `segment_*`/`simplify_*` get it;
  today `PRESORTED_KWARG_NAME` maps only `filter`. The checkpoint records `presorted_kwarg` (name or null).
- **Adjacent pairs.** Indexed and Presorted of one case (same operation, library, backend, rung, threads, phase) run back
  to back. Which runs first = bit 0 of sha256(`plan seed` + case key without order); recorded as `pair_first` and
  `pair_position`. Runner changes: preprocessing `build_cases` (today fastmob emits raw-pandas, raw-polars, sorted-pandas,
  sorted-polars; comparison libraries are already raw/sorted adjacent); measures gains `--order both` (today one order
  per invocation, and `run_campaign.sh` calls it twice); sparkmobility `build_cases` loops order outermost and stages
  stays per (library, order), so both orders are staged before the pair.
- **No order axis:** `distance_*` (one fixed pair: the two most active users in the first 1M rows of the sorted file,
  3,000 points each; size and order are ignored by `load_distance_pair`), labelled `order = none`, `size = fixed_pair`,
  run once per backend; MoveTK; `network`; staged suites (sorted input only, labelled `sorted_only`).
- Known limitation kept: measures whose input kind is `visits`/`collective`/`od` are built by a harness step that sorts,
  muting the order effect (METHODOLOGY section 11).

### 4.4 Backends and threads

- fastmob: pandas and polars, each reported and headlined separately; pyarrow only if the wave-2 probe (W8) accepts it.
  Same rule for any library with several modes (MoveTK whole-process vs operation, Spark core counts).
- Thread variables for `--threads 1`: `POLARS_MAX_THREADS`, `RAYON_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS`,
  `OPENBLAS_NUM_THREADS`, plus `NUMEXPR_NUM_THREADS`, `NUMBA_NUM_THREADS`; one definition in `common_runner` (today
  duplicated in `runner.py`, `preprocessing:869`, `measures:885`). Spark: `--threads 1` implies `--spark-cores 1`
  (today `--spark-cores` stays at 40).
- The threads pass runs only fastmob (both backends) and libraries shown multi-threaded: `(user + sys) / elapsed >= 1.5`
  at any completed rung of the default pass, parsed from the `/usr/bin/time -v` output the timing child already produces
  (only max RSS is parsed today). The derived set is written to the ledger. Single-threaded libraries' default rows are
  reused as their threads=1 rows and flagged `threads1_reused`. A threads=1 row whose own ratio exceeds 1.2 is flagged
  `not_single_threaded` (e.g. PTRAIL's `multiprocessing.Pool` above 4M rows is not governed by thread variables).

### 4.5 Timing, statistics and memory

- N = 5 timed iterations, fixed everywhere including G0 (adaptive N is dropped); one untimed warm-up; fresh input copy per
  call. Stored: all samples, mean (reported), stdev, min, max, and a bootstrap 95% CI of the mean (10,000 resamples, fixed
  seed) labelled **within-process**; it is reported, never used for pass/fail.
- Memory, two modes, each in its own fresh child (W3): **cold** = load, `gc`, `malloc_trim`, reset VmHWM, one call, no
  warm-up; **steady** = warm-up on a copy, second copy, `gc`, `malloc_trim`, reset, one call. Both memory children set
  `_RJEM_MALLOC_CONF=dirty_decay_ms:0,muzzy_decay_ms:0` (steady per owner decision; cold too, so the two modes differ only
  by the warm-up). It affects polars only: the polars runtime `.so` carries jemalloc symbols, fastmob's `_core.so` has
  none (observed). Timing children run the allocator as shipped. Spark keeps `psutil_tree_peak_over_pre_call` for both
  modes; `network` has cold only (one call yields time and memory).

### 4.6 Timeouts, monotone skip, censoring

- One limit, **1800 s per child process** (speed child: load + warm-up + 5 calls; each memory child; each unmeasured
  staging child), every suite and library. Changes: measures 900 -> 1800; sparkmobility case 10800 and stage 21600 ->
  1800; trajectory_hierarchy fastmob 300 -> 1800; next_location fastmob 600 and YJMob 3600 -> 1800; social_recast
  7200 -> 1800; `process_bench` default 600 -> 1800.
- **Monotone skip.** After a timeout at rung *s* for (suite, operation, library, backend, env_id, order, threads, phase or
  memory mode), every larger rung is written `status: skipped`, `reason: censored by timeout at <s>`,
  `censored_by_rung: <s>`, without running. This scheduling rule uses nested rungs. Errors (including OOM) do not censor.
- **Timeout diagnostics.** The timing child prints a heartbeat after load and after every call (W4). On timeout the
  parent stores the completed call times and the timeout status. An observed timeout or a monotone skip carries no
  numerical speedup bound.

## 5. Precedence (single order, outermost first)

1. **wave** (1, then 2)
2. **threads** (default, then 1)
3. **phase** (speed, then memory)
4. **dataset** (GeoLife, then Brightkite)
5. **tier** (1, then 2)
6. **rung** (small to large; required by monotone skip)
7. **operation** (plan order: most comparison libraries first)
8. **library, backend** (plan order)
9. **order pair** (seeded first member, then the other)
10. **memory mode** (cold, then steady; memory phase only)

A *stage* fixes levels 4-5 (and the suite); a *unit* = stage x threads x phase, named `A1/d/speed`, `A1/t1/mem`. The ledger
tracks units.

## 6. Stages and units

Wave 1 (W1-W6, W9-W14):

| Stage | Suite | Order axis | Data | Functions | Libraries |
|---|---|---|---|---|---|
| G0 | all wave-1 suites | as below | smoke + probe1M rungs, `results_smoke/` | all | all |
| V0 | correctness (W9) | both (order invariance checked) | gcheck10k, bcheck10k | tier 1 | fastmob both backends + every comparator |
| A1 | preprocessing | paired | g5, g20, g60, full | tier 1 (6) | fastmob pandas/polars, skmob, MovingPandas, PTRAIL as wired |
| A2 | preprocessing | paired; `distance_*` none | same; `distance_*` fixed pair | tier 2 (15 + 4 distance) | same |
| B1 | measures | paired | b1412, b5649, b16947, full | tier 1 (15) | fastmob + skmob, HuMobi, MovingPandas, PTRAIL, trackintel, Tracktable, TransBigData as wired |
| B2 | measures | paired | same | tier 2 (22) | same |

Wave-1 unit order: `A1/d/speed, A2/d/speed, B1/d/speed, B2/d/speed, A1/d/mem ... B2/d/mem, A1/t1/speed ... B2/t1/speed,
A1/t1/mem ... B2/t1/mem` (t1 units contain only fastmob and the multi-threaded set). The first G1 review follows `A1/d/speed`; the first G2
review follows `A2/d/speed`. Both reviews must pass again before publication.

Wave 2 (W7, W8, W6-Spark, extras), same precedence, own G0 in `results_smoke/` first:

| Stage | Suite | Order axis | Data | Libraries |
|---|---|---|---|---|
| C1 | sparkmobility (12 computations) | paired | GeoLife ladder (parquet per rung) | fastmob, SparkMobility |
| C2 | trajectory_hierarchy (ported, W7) | none (`sorted_only`) | GeoLife ladder | fastmob, trackintel |
| C3 | next_location (ported, W7) | none (`sorted_only`) | Brightkite ladder; YJMob tiers if present, else `skipped: input absent` checkpoints | fastmob, HuMobi |
| C4 | MoveTK (`outliers`, `simplify`, `preprocessing`, `jump_lengths` `movetk_cpp/`) | none | driver inputs | MoveTK vs fastmob rows |
| C5 | network | none (cold single call, no memory phase) | GeoLife + Overture (live) | fastmob, TransBigData; stplanr/OSRM if built |
| C6 | evaluation, privacy, generative_models | privacy: both orders inside its engine; others none | synthetic | fastmob, skmob, HuMobi |
| C7 | mobility_laws, motifs, social_recast | none | YJMob (skipped if absent) | fastmob only, not headlined |
| C8 | pyarrow backend rows for A1/B1 | paired | as A1/B1 | only if W8 accepts |

## 7. Resume semantics

1. **Case checkpoint**: one atomic JSON per case at the versioned path (section 3), states current / stale / settled as
   defined there.
2. **Phases (W2)**: `--phase speed|memory|all`. A speed child writes `phases_done: ["speed"]`,
   `memory_status: {"cold": "pending", "steady": "pending"}`. The memory phase runs only memory children for settled-speed
   `ok` cases and merges into the same file, never touching timing fields. `unavailable` or `error` in a memory mode is
   retried once by the next memory unit (`memory_attempts`), then settled.
3. **Monotone skip** is decided at case planning from current checkpoints (section 4.6).
4. **Staged inputs**: Spark subsets and stays, and staged-suite predecessor outputs, live in
   `<root>/stage/<suite>/<input_sha12>/`; keyed by the input file's sha, so smoke never feeds the real run and a changed
   input never reuses a cache. Today Spark uses `data/.sparkmobility_stage` keyed by order and size only.
5. **Ledger** (`campaign_state/ledger.json`): plan sha, data-lock sha, code hash, accepted drift, host facts, env_ids,
   derived multi-threaded set, G0 estimate, gate results, per unit `pending|running|done|partial|failed` with counts and
   timestamps. A unit is `done` when every expected case (from the runner's `--list-cases`) is settled, computed from
   checkpoints, never from the ledger. `campaign.py run` resumes at the first unit not done; a crash loses at most the
   case in flight.
6. **Lock**: host-wide `fcntl.flock` on `$FASTMOB_BENCH_LOCK` (default `${XDG_RUNTIME_DIR:-/tmp}/fastmob_bench.lock`),
   released by the kernel when the holder dies (no stale-pid logic). The holder writes pid + nonce and exports
   `FASTMOB_BENCH_LOCK_TOKEN`; `campaign.py`, `run_campaign.sh`, `sparkmobility/run_all.sh` (replacing its `pgrep`), staged
   `run_suite.sh`, MoveTK `run_benchmarks.py` and every runner `main()` proceed only with a matching token or by taking the
   lock themselves. `--child-mode` invocations (runners re-invoke themselves) are exempt. Smoke and real runs share it.
7. **Smoke isolation (W12)**: G0 writes only to `results_smoke/` (stage caches included); `campaign.py run` and
   `export_results.py` refuse that root.

## 8. Correctness (V0, W9)

`benchmarks/correctness/` runs each tier-1 function once per library in that library's interpreter on `gcheck10k` /
`bcheck10k`, both orders and both fastmob backends, writes a normalised output (per-user values or matched events), and
compares outside any timer. Verdicts go to `<root>/correctness/<host>/<fastmob env_id>/verdicts.json`, keyed by
(function, library, library env_id); they are re-run on any version change (minutes). Also checked: fastmob pandas vs
polars, and fastmob Indexed vs Presorted, must agree within the same tolerance. A pair that fails is flagged, kept in the
CSV (`correctness = fail`) and excluded from the headline.

Tolerances: integers, ids, labels exact; user sets exact; haversine distances rel 1e-3 (covers Earth radii 6371.0 /
6371.0088 / 6372.8) and abs 1e-6 km; entropies, frequencies, ratios rel 1e-6, abs 1e-9; time deltas 1 ms; event outputs
(filter, compress, stays, segments, simplify, interpolate) row count within 1% and >= 99% of fastmob rows matched (same
user, |dt| <= 1 s, distance <= 1 m). Units are converted by the comparator, never inside a timed call.

Parameter-equivalence table, read from the runner code as wired today. E = equivalent as wired (V0 confirms); P =
parameter or column mismatch, fix the wiring before V0; R = library returns a per-point result, so the minimal reduction
(group sum/max) moves **inside** the timed callable and the row is labelled "library + reduction"; N = not the same
computation, flagged and excluded unless re-wired.

| Function | Library: wiring today | Verdict |
|---|---|---|
| compress | skmob `compress` defaults (spatial_radius_km 0.2 = fastmob default) / MovingPandas `MinDistanceGeneralizer(tolerance=200)` (drops points, does not merge) | E / N |
| stay_locations | skmob `stay_locations` defaults (fastmob 20 min, 0.2 km) / MovingPandas `get_stop_points(max_diameter=200, 20 min)`: 200 m diameter vs 0.2 km radius | E / P (diameter 400) then V0 decides |
| filter | skmob `filter` (max_speed_kmh 500 = fastmob default) | E |
| simplify_douglas_peucker | MovingPandas `DouglasPeuckerGeneralizer(tolerance=0.0005)` in degrees vs fastmob `epsilon_km=0.05` | N (metric differs) |
| segment_stop | MovingPandas `StopSplitter(max_diameter=400, 20 min)` vs fastmob `stop_radius_km=0.2, 20 min` | E |
| interpolate_linear | PTRAIL `interpolate_position(sampling_rate=3600, linear)` vs fastmob `sampling_rate_s=3600` | E (row-semantics checked) |
| distance_straight_line | skmob / MovingPandas `add_distance` / PTRAIL distance-from-start column / Tracktable `end_to_end_distance` | E / R (sum) / N / N |
| jump_lengths | skmob / HuMobi (planar degrees) / MovingPandas `add_distance` / PTRAIL distance column / trackintel `calculate_distance_matrix` on staypoints / Tracktable per-jump / TransBigData `getdistance` (metres) | E / N / E / E / N / E / E (units) |
| radius_of_gyration | skmob / HuMobi (`time_evolution=False`, planar degrees) / MovingPandas: **harness-written** function in degrees / trackintel on staypoints / Tracktable | E / N / N / N / E (units) |
| maximum_distance | skmob / MovingPandas `add_distance` | E / R (max) |
| number_of_locations | skmob (lat, lng) / HuMobi on `location_id` labels / PTRAIL | E / P / E |
| waiting_times | skmob / HuMobi / MovingPandas `add_timedelta` | E / E (units) / E |
| random_, real_, uncorrelated_entropy | skmob / HuMobi on `location_id` labels (log base to verify) | E / P |
| location_frequency | skmob / HuMobi `visitation_frequency` | E / P (normalisation) |
| home_location | skmob (22-7 h = fastmob defaults) / TransBigData `mobile_identify_home` (stay-duration grid method) | E / N |
| work_location | trackintel `osna_method` on staypoints / TransBigData `mobile_identify_work` | N / N |
| mean_square_displacement | skmob / HuMobi `mean_square_displacement` (per-user time evolution) | E / N |
| visits_per_location | skmob / HuMobi: **wired to `dist_travelling_distance`** | E / N (wrong function) |
| od_matrix | HuMobi `flows` (cell totals) / TransBigData `odagg_grid` (500 m grid) | N / N |

## 9. Work items (tests in `benchmarks/tests/`, synthetic data, stubs; no test launches a measurement)

| Id | Change (files) | Test (never runs a benchmark) | Effort | Depends |
|---|---|---|---|---|
| W1 | env_id and code hash (`_common/metadata.py`); `checkpoint_state`, versioned `checkpoint_path`, `superseded/` move, Spark psutil method accepted (`_common/runner.py`); adopt in `preprocessing`, `measures`, `sparkmobility` `run_table_benchmarks.py` | dict/tmp-dir fixtures: fastmob version change -> new path, comparison path unchanged; code-hash change -> stale and moved; Spark checkpoint current; iterations != 5 stale | 2 d | - |
| W2 | `--phase`, `phases_done`, per-mode `memory_status`, one memory retry, in the three runners' `measure_case`/`run_suite` | `run_timed_child` monkeypatched to canned dicts: speed then memory leaves timing fields identical; `unavailable` retried once then settled | 2 d | W1 |
| W3 | cold/steady memory children (`_common/measure.py`, `runner.child_payload`, the three runners' memory branches, e.g. `preprocessing:822-828`); `_RJEM_MALLOC_CONF` in memory children only | stub call counter with `measure_peak_rss` monkeypatched: cold calls once, steady twice; env contains both decay settings for memory children, absent for timing | 1.5 d | W2 |
| W4 | bootstrap CI (`summarize_times`); heartbeat lines in `time_calls` and their parsing; `time -v` user/sys/elapsed parsing and `cpu_ratio`; 1800 s defaults; `monotone_skip` helper | fixed-seed CI value; canned stdout -> completed call times; canned stderr -> ratio; fixture with a timeout at g20 -> g60/full skipped | 2 d | W1 |
| W5 | export (`_common/results_export.py`, `scripts/export_results.py`): version/env/code-hash/CI/cpu-ratio/correctness/censor columns; layout parsing; pairing per (fastmob env, backend) x (library env, mode), no min-over-backends (today `comparisons()` takes fastmob's fastest backend); exact vs censored headline; threads1-reuse flags; multi-host; refuse `results_smoke/` | fixtures: two fastmob versions share one comparison row; timeout is listed without a ratio outside the geomean; both backends headlined; smoke root refused | 3 d | W1, W4, W9 schema |
| W6 | `scripts/build_user_ladder.py` + manifest entries + `_common/datasets.py` ladder resolution; preprocessing/measures `--rungs`, rung in checkpoint names, `data_file` = file actually read (today preprocessing records the unsorted file's sha for shuffled heads of the sorted file, `:957/:1001`); +1 d wave 2: Spark parquet per rung and `input_paths` from the ladder (today Indexed sub-full Spark input is the head of the unsorted file, a different user set) | builder on `tests/synthetic.py` data: nested user sets, identical rows across orders, reproducible from seed, `ladder.json` fields; runner resolves rung -> file and sha | 3 d (+1) | - |
| W7 | wave 2: `trajectory_hierarchy`, `next_location` get `run_table_benchmarks.py` on `common_runner`: one child per stage; predecessor output from an unmeasured `--child-mode stage` child written to `<root>/stage/...` (each library consumes its own predecessor; sha recorded); N = 5, 1800 s, `--threads`, phases (per-stage memory becomes valid), ladder rungs, `skipped: input absent` for missing YJMob tiers (today `run_suite.sh` logs a non-zero exit and the tier silently disappears from `analyze_results.py`); `run_suite.sh` becomes a wrapper | stub stage functions on synthetic data: resume after kill, missing input recorded | 5 d | W1-W4, W6 |
| W8 | wave 2: `scripts/probe_backends.py` calls each tier-1 fastmob function with a pyarrow table on synthetic data; accepted -> `--backend pyarrow` | stub function that rejects -> `n/a` recorded | 0.5 d | - |
| W9 | `benchmarks/correctness/` (runner, comparator, tolerance table, verdicts) and the P/R wiring fixes of section 8 | comparator on synthetic frames: planted wrong value, unit conversion, tolerance edges, user-set mismatch | 5-8 d | W6, W14 |
| W10 | preflight facts (`_common/metadata.py`: governor per CPU, turbo, SMT); single `THREAD_LIMIT_ENV` with `NUMEXPR`/`NUMBA`; Spark cores 1 under threads 1; interpreter and pin checks; `clear_refs` check | stubbed sysfs tree; env dict; Spark argv | 1 d | - |
| W11 | `scripts/campaign.py`: `plan --freeze`, `ladder`, `lock-data`, `preflight`, `status`, `run [--unit] [--until]`, `probe` (G2), `estimate` (G0), `--accept-drift`; ledger; lock + token; `--list-cases` on every runner; `run_campaign.sh` and runner entry points honour the lock | fake runner script writing checkpoints: kill after 3 cases, rerun runs only the rest; lock refusal; child-mode exempt; plan-sha mismatch refused | 5 d | W1, W2, W4, W6, W10, W12, W14 |
| W12 | `results_smoke/` root including stage caches; export and `run` refuse it | export ignores smoke root | 0.5 d | W1 |
| W13 | METHODOLOGY (section 11 list), `coverage_matrix.md`, README: what each runner supports | doc-vs-code check (flags, defaults, timeouts) | 1 d | all |
| W14 | order axis: pair-adjacent `build_cases` in the three runners with seeded first member; measures `--order both` and a single call in `run_campaign.sh`; presorted flag by fastmob function; `distance_*` once per backend with `order = none` | case list adjacency and seed determinism; flag injected for every function whose (stubbed) signature accepts it; distance cases carry no order or size | 2 d | W6 |

Effort: wave 1 = 28-31 days, wave 2 = 6.5 days, about 35-38 days in total (the audit's estimates plus W14).
**Critical path** to the first measured unit: W6 -> W14 -> W9 -> V0 (10-13 days), in parallel with
W1 -> W2 -> W4 -> W11 -> G0 (11 days); W3, W5, W10, W12, W13 fit beside them (W5 is needed only at G1).

## 10. Gates

- **G0 smoke** (`results_smoke/`): every wave-1 unit at `gsmoke`/`bsmoke` and at `gprobe1M`/`bprobe1M`, N = 5, both
  memory modes, both thread settings, plus one forced kill-and-resume. Passes when every unit reaches `done` with only
  explained skips. **Estimate**: per (operation, library, backend, order) fit t = a n^b from the smoke and 1M points,
  b clipped to >= 1; predict each rung from its recorded row count; a child predicted above 1800 s counts 1800 s and
  censors larger rungs. Report the estimate, a pessimistic estimate (b = 3), and the hard bound
  (cases x children x 1800 s minus monotone skips). Written to the ledger; the owner accepts it before V0.

G0 passed 2026-12-06 23:08 UTC. Estimates below are seconds from the isolated smoke and 1M-row probes; pessimistic uses b = 3. The hard bound is the driver calculation. These are projections, not measured campaign durations.

| Unit | Estimate (s) | Pessimistic (s) | Hard bound (s) |
|---|---:|---:|---:|
| A1/d/mem | 110210 | 255989 | 576000 |
| A1/d/speed | 63438 | 135555 | 288000 |
| A1/t1/mem | 111044 | 270291 | 576000 |
| A1/t1/speed | 63852 | 143259 | 288000 |
| A2/d/mem | 212953 | 530562 | 1238400 |
| A2/d/speed | 112901 | 269641 | 619200 |
| A2/t1/mem | 215980 | 566077 | 1238400 |
| A2/t1/speed | 115207 | 272468 | 619200 |
| B1/d/mem | 68570 | 314729 | 2073600 |
| B1/d/speed | 73316 | 184005 | 1036800 |
| B1/t1/mem | 68644 | 319342 | 2073600 |
| B1/t1/speed | 73413 | 188400 | 1036800 |
| B2/d/mem | 17998 | 127253 | 1641600 |
| B2/d/speed | 29331 | 90945 | 820800 |
| B2/t1/mem | 18939 | 145566 | 1641600 |
| B2/t1/speed | 31214 | 103605 | 820800 |

- **V0 correctness**: verdicts for every tier-1 pair; P and R fixes landed before V0 freezes; failing pairs are flagged
  and excluded from the headline; fastmob backend and order-invariance checks must pass (a failure stops the campaign).
- **G2 stability** (after `A2/d/speed`, repeated before publication): three probe cases fixed in `campaign_plan.json`
  (each with mean >= 1 s, mixing fastmob pandas, fastmob polars and one comparison library), each re-run in 3 fresh
  speed children written to `probes/`. Pass: every repeat mean within +/-5% of the checkpoint mean. Failure stops the run
  until the host cause is found; the affected unit is re-run.
  Owner-approved amendment (2026-12-09): the two originally fixed fastmob probes measured below one second and could
  not be repeated under this gate. Replace them with raw g182 compression for pandas and polars, selected after observing
  the A1 results; retain the scikit-mobility probe. Preserve the original failed gate and record the amendment in the
  ledger. All three amended probes must pass three fresh repeats before continuing.
  Owner waiver: after the amended G2 failed, the owner explicitly directed skipping the initial G2 gate and continuing;
  its failure remains recorded and must be disclosed with results. The final G2 and other gates still apply.
- **G1 review**: inspect the first export after `A1/d/speed` for correctness exclusions and output disagreements. After
  the last wave-1 unit, export to a staging directory and check correctness exclusions, digest
  disagreements, Presorted slower than Indexed by more than 20% on a flagged fastmob function, `not_single_threaded`
  flags, censoring counts. Passing G1 publishes wave 1.

## 11. METHODOLOGY.md updates (W13)

- Section 1: case key adds rung, env_id, code hash; one host-wide lock.
- Section 2: user ladder replaces the head ladder; Indexed is always an on-disk unsorted file (`shuffled_head` removed;
  today preprocessing writes `data_order = unsorted_file_or_shuffled_head`, not the values the text lists); flag list per
  fastmob function for 0.3.4; `distance_*` has no order or size axis; data lock.
- Section 3: N = 5 fixed; within-process bootstrap CI; 1800 s per child; heartbeats; monotone skip; timeout diagnostics;
  seeded pair alternation.
- Section 4: cold and steady modes; jemalloc decay settings and that they affect polars only; memory retry; psutil
  method accepted for Spark.
- Section 5: `NUMEXPR`/`NUMBA`; threads pass limited to fastmob and multi-threaded libraries, reuse flag, Spark one core,
  PTRAIL multiprocessing caveat.
- Section 6: `campaign.py`, lock, unit order (section 5 of this plan).
- Section 7: value-level V0 with tolerance and parameter tables; exclusion rule.
- Section 8 and 13: env_id, code hash, plan sha, data lock, currentness definition, versioned layout.
- Section 9: staged pipelines run one child per stage and record memory (wave 2).
- Section 10: headline rules of section 12 (removes "fastmob (its faster backend)" and "fastest completed library").
- Section 11: drop the shuffled-head limitation; add per-rung row-count variability and censoring caveats.
- Implementation-status table and `coverage_matrix.md` (orders, rungs, timeouts per suite).

## 12. Reporting and headline

- Compared unit: (suite, operation, rung, order, threads, host, code hash) x fastmob (env_id, backend) x library (env_id,
  mode). Never best-of across backends or modes.
- **Exact headline**, per (fastmob backend, library) pair, separately per order and per threads: for each operation, the
  largest rung where both are `ok` and V0 passed; win count, geometric-mean speedup, range.
- **Censored list**: show the smallest affected rung where one side is `ok` and the other timed out or was
  monotone-skipped. Include the affected side, status and originating timeout rung where applicable. Compute numerical
  ratios and geomeans from exact pairs only.
- Memory: cold and steady ratios reported separately, same pairing rules.
- Flags shown: `threads1_reused`, `not_single_threaded`, `correctness = fail`, comparison row reused from another fastmob
  version.

## 13. Risks

| Risk | Mitigation |
|---|---|
| Host load (observed daemons, vLLM) or governor | preflight refuses; re-checked per unit |
| Many tier-1 pairs are N | reported as such; re-wiring after V0 changes the code hash, so wiring is frozen at V0 |
| Measurement-code change after publication breaks 0.3.4 vs 0.3.5 comparability | freeze measurement code after G0; a later change requires re-running the older fastmob version for comparisons |
| Comparison libraries censored at large rungs | that is the result; censored list makes it explicit |
| Spark staging at full GeoLife over 1800 s | dependent cases recorded `timeout` with reason "prerequisite stage" |
| Rung row counts set by the seed | recorded; rungs nested; seed frozen before the ladder is built |
| OOM at a rung does not censor larger rungs | bounded by 1800 s per child; accepted cost |
| Overture drift (network) | fetch date and bytes sha per checkpoint |
| Crash or power loss | atomic checkpoints, ledger recomputed from them |
| fastmob release mid-run | env_id change stops the run |

## 14. Audit findings and resolution

| Finding | Resolution | Note |
|---|---|---|
| W9 lacks tier-1 tolerances/parameter table | section 8 tables, W9 | confirmed; the table also exposes N pairings |
| jemalloc needs dirty and muzzy decay 0; affects polars only; test must not measure | section 4.5, W3 test uses stubs | confirmed (`_core.so` 0 jemalloc symbols, polars runtime 39) |
| Spark checkpoints always stale | W1 `checkpoint_state` accepts psutil | confirmed `runner.py:189` |
| `unavailable` memory counts as current in all three runners | W1/W2 in each runner | confirmed |
| Adjacent pairs not implementable as written | W14 per runner, section 4.3 | confirmed; preprocessing comparison libraries were already adjacent |
| `--threads 1` keeps `--spark-cores 40` | W10 | confirmed |
| Entry-point lock must exempt child mode; `run_all.sh` uses `pgrep` | section 7.6, W11 | confirmed |
| Spark caches shared in `default_stage_dir()` | stage dir under root keyed by input sha, W12 | confirmed; also found Indexed sub-full Spark input is a different user set (W6) |
| Indexed below full records the unsorted file's sha | ladder files, W6 | true for preprocessing; measures already records the sorted file and `shuffled_head` |
| `PRESORTED_KWARG_NAME` maps only `filter` | flag by function, W14 | confirmed; also misses `outlier_*` |
| Version overwrite; version in slug breaks export | section 3 layout, W1, W5 | confirmed (`GROUP_KEY` includes host from slug) |
| Comparison rows reused across fastmob versions | section 3 | adopted with code-hash and data conditions |
| GeoLife user-count skew breaks point-count samples | user-count ladder, section 4.2 | confirmed 182 users, 24 < 1k, 64 < 10k; measured median is 35,181.5, not 35,052 |
| `distance_*` ignore size and order | labelled, run once per backend | confirmed |
| Overture live; data lock over everything | explicit file list, Overture fetch record | confirmed (data/ is 55 GB incl. a 30 GB file) |
| next_location YJMob tiers vanish | `skipped: input absent`, W7 | files present on this host; vanish on hosts without them |
| Staged-suite predecessor input unspecified | W7 stage child + stage dir | |
| Threads precedence contradiction | section 5 single order | |
| Headline vs censoring contradiction | section 12 exact vs censored | |
| Effort estimates | section 9 | adopted; W14 added |
| Missing monotone-timeout rule | section 4.6 | |
| G0 extrapolation unreliable | 1M probe per library and hard bound, section 10 | |
| (new) v2 tier lists contradict the tier rule | section 4.1 | |
| (new) export picks fastmob's fastest backend | W5 | violates owner decision 5 |
| (new) comparison interpreters not resolvable on this host | section 2 | |
| (new) timeouts differ per suite (900 to 21600 s) | section 4.6, W4, W7 | |
| (new) measures checkpoint name lacks size | section 3, W6 | |
| (new) thread variables defined three times | W10 | |
| (new) trajectory_hierarchy uses 3 or 1 iterations | W7 | |

## 15. After the run

`reproduce.sh export` writes `published/` (CSVs, `RESULTS.md`, charts). Checkpoints (including `superseded/`), logs,
ledger, data lock, ladder manifest, host facts and verdicts are archived as one tarball attached to the Zenodo release,
named with the commit and fastmob env_id. Results are quoted only for the host that produced them.
