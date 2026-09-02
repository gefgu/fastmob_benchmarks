# Remaining benchmark campaign — 1-week plan across 3 hosts

**Deadline: 1 week from today.** Three hosts in scope: **Xeon** (Intel Xeon
Silver 4316, 40c, primary/most-complete host), **Ryzen** (AMD Ryzen 9
9950X3D, 32c), **i7** (Intel Core i7-10700, 16c). This file is the single
source of truth for what's left — read it fully before running anything, and
update the relevant checklist item (`[x]`) as you finish it so the next
session (human or agent) knows what's actually done versus what's merely
present-looking in a `results/` directory.

**Update (post git-pull):** a large i7 campaign (`scripts/run_i7_campaign.sh`
+ `run_i7_campaign2.sh`) landed since this file was first written. i7 went
from "furthest behind, almost nothing" to complete or near-complete on
`motifs`, `mobility_laws`, `social_recast`, `network`, and `privacy` in one
pass — re-read the per-host section below, it changed substantially rather
than incrementally. i7 is no longer strictly "furthest behind" on suite
*count*; its remaining gaps are narrower but in some cases fiddlier
(a stale aggregate table sitting on top of complete checkpoints, for one).

Read `CLAUDE.md` and `MULTI_CPU_BENCHMARKS.md` first. Non-negotiable rules
repeated here because violating them silently invalidates a week of work:

1. **Only one fastmob process, system-wide, ever.** Not "one per suite" —
   one globally, across every suite and every terminal on this host. polars
   multi-threads internally; two concurrent fastmob processes (even from
   different suites) skew both. Comparison-library-only cases (skmob,
   movingpandas, ptrail, MoveTK, etc.) may run concurrently with each other
   once all fastmob work is done — they're the slow side of most
   comparisons and benefit from being backgrounded.
2. **Indexed vs Presorted = two genuinely different on-disk files**, not a
   flag toggled against the same sorted file. "Indexed" = a real shuffled
   file (`*_unsorted_*.csv`), no presorted hint, for **every** library in
   the comparison. "Presorted" = the real sorted file, `presorted=True`
   where fastmob supports it, sorted file for comparison libraries too.
3. **Report average of N runs, not minimum.** GNU `/usr/bin/time -v`,
   averaged (this repo's standard; MoveTK switched to this method
   2026-08-30, replacing hyperfine).
4. **MoveTK (`*/movetk_cpp/`) and any non-`run_table_benchmarks.py` suite is
   easy to silently skip.** It has no `--case-libraries` flag to grep for.
   Check its directory explicitly on every host, every time.
5. A `results/<host>/` directory existing, or even being non-empty, is
   **not** proof a suite is done on that host for that suite's full scope.
   Several directories below look complete at a glance and are not — check
   the "Known traps" subsection for each suite before trusting file counts.

---

## Direct answers to "do we already have X?"

| # | Question | Answer |
|---|---|---|
| 1 | trackintel/fastmob hierarchy (`trajectory_hierarchy/`), indexed/presorted, 3 hosts? | **No on both counts.** The suite has run exactly once, on one unlabeled host (no `cpu_model` recorded — see below), and the code has **no indexed/presorted concept at all** — it only tiers by user count (`n5/n20/n60/full`). Not run on Ryzen or i7. Adding order support here is a code change, not just a rerun — see §1 below. |
| 2 | preprocessing: all CPU × format × library? | **No, though i7 is closer than it looks, and Ryzen is now done.** Xeon has all 25 operations at `raw` order; only 4 of those 25 (filter/compress/stay_locations/cluster) also have a `sorted`-order **fastmob** row, and even for those 4, the comparison libraries (skmob, movingpandas) were never rerun at `sorted` order — their checkpoint is `raw`-only. **Ryzen now has all 25 operations, fastmob both backends/both orders, plus MovingPandas/PTRAIL comparison rows for the 21 newly-added ops** (done 2026-09-01, `results/py312_amd_ryzen_9_9950x3d_32c_geolife_full/` — see its `results_notes.md` for the several MovingPandas ops that genuinely time out at 10800s rather than finishing). **i7's checkpoints now actually cover all 25 operations, both orders, both scales (4M/full), plus skmob comparison for the 4 order-sensitive ops** — but the aggregate `preprocessing_benchmarks.json` and generated table are **stale**: they only reflect 21 of the 25 ops and show `n/a` for filter/compress/stay_locations/cluster despite complete checkpoints existing on disk for them. This needs a table **regeneration**, not a benchmark **rerun** — see the i7 checklist below. |
| 3 | measures: same coverage? | **No, and murkier than preprocessing.** Xeon has a 37-measure fastmob+skmob run (`_geolife4M`, order unrecorded/mixed) plus a separately-run 16-measure fastmob-only `order=sorted` file mislabeled `_indexed_vs_presorted` (it is **not** both orders — it's Presorted only; the Indexed/raw counterpart for those 16 measures was never run on Xeon). skmob's own Indexed-vs-Presorted split has never been run on Xeon at all. Ryzen and i7 each still have a 22-23-measure raw+sorted fastmob-only run whose measure set doesn't match Xeon's 37 one-for-one; i7 additionally gained one new single-iteration full-scale `skmob`-only spot-check row (mirrors Xeon's own tiny `_geolife_full` file) but the core reconciliation gap is unchanged — needs an explicit reconciliation pass, not a blind "run more." |
| 4 | Daily motif creation (`motifs/`)? | **Complete on all 3 hosts now.** Xeon, Ryzen, and (as of the latest pull) i7 all have the full 100k/1M/10M/100M/full × pandas/polars ladder, 10 rows each. |
| 5 | Mobility laws (`mobility_laws/`)? | **Complete on all 3 hosts now.** i7 joined Xeon/Ryzen with the full `daily_lognormal`/`truncated_powerlaw`/`visitation_law` × pandas/polars × 5 sizes = 30 rows. |
| 6 | RECAST / social analysis (`social_recast/`)? | **Now on Ryzen and i7.** Xeon still has nothing — this is now the one place Xeon is behind. i7's run deliberately **caps at 3 sizes (100k/1M/10M), skipping the 100M tier** — RECAST's per-day event-graph construction has unbounded (not fixed-peak) memory growth, and Ryzen already OOM'd at 100M with 89GB RAM; i7 has more RAM but not immunity, and it's a shared machine, so the tier was skipped on purpose (see `benchmarks/social_recast/results/py312_intel_core_i7_10700_16c/results_notes.md`). Don't read "i7 has fewer rows than Ryzen" as an oversight — check whether Ryzen's own 100M row is actually reliable given the same OOM risk before treating Ryzen as the complete one. |
| 7 | Network module, 5 scenarios? | The suite actually has **6 operation categories** (Build Road Network Fetch/Extract, Build Road Network CH Prep, Snap Locations to Graph, Compute Network Distances, Route Geometry, OD Desire Lines) × 3 bbox scales = 18 rows — not literally 5; flag if you meant something more specific and we'll reconcile. **Complete on all 3 hosts now** (18/18 each) — i7's run also included stplanr and transbigdata (their R/Python environments finished installing in time). The i7 run additionally uncovered and fixed a real bug in `run_table_benchmarks.py`: `/usr/bin/time -v <Rscript>` orphaned child R processes on timeout, which could wedge the OSRM server for every subsequent case — fixed via process-group kill + per-case OSRM restart. Xeon and Ryzen's existing network data predates this fix but isn't invalidated by it (it's a hang-avoidance fix, not a correctness fix); worth knowing if either host re-runs network's stplanr cases. |
| 8 | Privacy (`privacy/`)? | **Complete on all 3 hosts, fully labeled now.** The i7 data that used to sit under the legacy name `py312_x86_64` has already been renamed to `py312_intel_core_i7_10700_16c` — nothing left to do here. |
| 9 | Model generation (`generative_models/`, incl. `next_location/`)? Indexed/presorted N/A here, agreed. | **The messiest suite — do not trust file counts.** Xeon has 8 files (standard + large-scale, fastmob+skmob, speed+memory) but no regenerated `tables/model_generation_table.json` from this current run (only a stale `py310`-era one exists). Ryzen has a different, non-overlapping set of 7 files (large-scale + location-variant + a stray `next_location_memory_fastmob_1M.json`, missing the plain non-large-scale pair Xeon has). i7 has **no top-level files at all** but a `recovered/<case-name>/*.json` tree with what looks like a fuller set (including `*_location_large_scale` variants) from an apparently-interrupted run that was salvaged case-by-case and never consolidated. `next_location/results/raw/` (folded into this suite per `MULTI_CPU_BENCHMARKS.md`) is a single flat, unlabeled, single-host directory — never CPU-labeled, never rerun on a second host. |

---

## Known traps — verify before assuming "done"

- **`generative_models`**: before rerunning anything, first *audit* what
  each host's existing files actually cover (grep each JSON's `metadata`
  for model name / scale / location-variant flag) and diff against the
  full intended matrix in `run_table_benchmarks.py`. Don't rerun blindly —
  you may just need to consolidate i7's `recovered/` tree and backfill the
  handful of genuinely-missing cells per host.
- **`measures`**: the file named `..._indexed_vs_presorted` on Xeon is
  Presorted-only (`order: sorted` in its own metadata) — the name is
  aspirational, not descriptive. Don't reuse it as "both orders done."
- **`network`**: "5 scenarios" doesn't match anything in the code (6
  operation categories × 3 scales = 18 rows, no literal "scenario" term
  anywhere in the suite). If a different scenario count was intended
  elsewhere, flag it back rather than guessing.
- **`trajectory_hierarchy`**: results have no `cpu_model` in metadata, so
  we don't actually know which host produced the existing `n5/n20/n60/full`
  run. Don't assume it's Xeon just because Xeon is the primary host —
  confirm from shell history/logs if possible, otherwise treat the existing
  run as "host unknown" and re-run fresh, labeled, on all 3. **Update:** the
  i7 campaign script (`run_i7_campaign.sh`) was supposed to run this suite
  first, but the `results/raw/*.json` files still carry `2026-07-28`
  timestamps — predating the campaign entirely — and no new files landed
  in the pull. Either that step of the i7 script didn't actually execute,
  or it did and something (a skip-if-checkpoint-exists path, an early
  exit under `set -uo pipefail` without `-e`) left the old data in place
  silently. The new `trajectory_hierarchy_benchmark.md`/`.csv`/`.pdf`/`.png`
  files in the pull are `analyze_results.py` output regenerated **from that
  same old, still-unlabeled data** — their presence is not evidence the
  suite actually ran on i7. Confirm with whoever ran the i7 campaign before
  either trusting this as done or re-running it.
- **`preprocessing` on i7 specifically**: checkpoints on disk are far ahead
  of the aggregate JSON/table — see question 2 above. Don't `--rerun`
  anything here; regenerate from existing checkpoints first and see what's
  *actually* still missing before launching new fastmob work.
- **`jump_lengths`** (the Python 8-library suite, not MoveTK): same
  unlabeled-single-host-`results/raw/` situation as `trajectory_hierarchy`.
- **`jump_lengths/movetk_cpp`**: only `build.sh` and `.cpp` sources exist —
  no `run_benchmarks.py`, never built, never run, on any host. This is a
  bigger gap than `outliers/movetk_cpp` and `simplify/movetk_cpp` (which
  are at least Xeon-complete); budget real time for this one if it's in
  scope for the paper.

---

## Per-host work queue

Ordered by priority within each host. Use `--tables-from` to regenerate
tables without rerunning cases you've already confirmed are good. Serialize
fastmob across *all* concurrent work on a host per rule #1 above — if two
hosts are working in parallel that's fine (different machines), but never
two fastmob processes on the *same* host.

### Xeon (Intel Xeon Silver 4316, 40c) — closing its own gaps

Xeon is the most complete host; its remaining work is filling in cracks
other hosts don't have yet, not fresh suites.

- [ ] **`social_recast`**: has never run here. `python3 benchmarks/social_recast/run_recast_benchmark.py`, default 100k/1M/10M/100M ladder, output to `results/py313_intel_xeon_silver_4316_40c/`.
- [ ] **`measures`**: run the missing `order=raw` (Indexed) counterpart for the same 16 measures the `_indexed_vs_presorted` directory covers at `order=sorted`, fastmob pandas+polars, on `data/brightkite_unsorted_4M.csv`. Then run skmob's own Indexed-vs-Presorted pair (currently skmob has never been split by order here) — check `run_table_benchmarks.py --help` for the `--order` flag and confirm skmob is included, not filtered out (see the `--case-backends` gotcha in `CLAUDE.md`).
- [ ] **`preprocessing`**: for the 4 order-sensitive operations (filter/compress/stay_locations/cluster), rerun skmob and movingpandas at `sorted` order (currently only `raw`) so the Indexed/Presorted comparison is fair across every library, not just fastmob.
- [ ] **`generative_models`**: regenerate `tables/model_generation_table.json` from the current `py313_...` result files (the only existing table dir is the stale `py310` one). Audit for genuinely missing cells before assuming the 8 existing files are the full matrix.
- [ ] **`jump_lengths/movetk_cpp`**: write `run_benchmarks.py` (mirror `outliers/movetk_cpp/run_benchmarks.py`'s GNU-time/avg-of-3 pattern) against `jump_lengths_baseline.cpp`/`jump_lengths_bench.cpp`, build via `build.sh`, run baseline + full, add the fastmob-pandas/fastmob-polars baseline counterpart per the pattern in `outliers/movetk_cpp/results_notes.md`.
- [ ] **`trajectory_hierarchy`**: rerun fresh and labeled (`results/py313_intel_xeon_silver_4316_40c/`) so provenance is no longer "unknown host," even if this duplicates the existing untagged run.
- [ ] **`jump_lengths`** (Python suite): rerun labeled into `results/py313_intel_xeon_silver_4316_40c/` instead of the flat unlabeled `results/raw/`.

### Ryzen (AMD Ryzen 9 9950X3D, 32c) — mid-sized catch-up

`motifs`, `mobility_laws`, `network` already complete here — skip them.
`social_recast` already complete here too (only host with it) — skip.

- [x] **`preprocessing`**: done (2026-09-01). All 21 previously-missing operations now have fastmob (both backends, both orders) plus the applicable MovingPandas/PTRAIL comparison rows in `results/py312_amd_ryzen_9_9950x3d_32c_geolife_full/`. Several MovingPandas ops (`simplify_douglas_peucker`, `simplify_top_down_time_ratio`, `simplify_max_distance`, `segment_angle_change`, `segment_stop`, `smooth_kalman`) genuinely time out at a deliberate uniform 10800s budget rather than finishing — a real, documented result, not a gap. See `results_notes.md` in that directory for the full per-op outcome table and the `write_tables()` scoping gotchas hit while regenerating the combined table.
- [x] **`outliers/movetk_cpp`** and **`simplify/movetk_cpp`**: done (2026-09-01), `results/amd_ryzen_9_9950x3d_32c/`, all cases `ok`. Neither suite's `data/geolife_4M.csv` (nor the MoveTK C++ toolchain itself, `movetk/.conda-env`+`movetk/build`) existed on this host or had a committed prep script — bootstrapped a local conda env (Miniconda via `repo.anaconda.com`; GitHub's release-asset CDN is unreachable from this host) and wrote new `prepare_data.py` scripts in each directory reconstructing the exact schema each suite's C++ drivers expect. See each directory's `results_notes.md`.
- [x] **`jump_lengths/movetk_cpp`**: done (2026-09-01) — but not via a new `run_benchmarks.py` as originally suggested here. Turned out `jump_lengths`'s own `run_hyperfine.sh`/`analyze_results.py` already has MoveTK fully integrated (hyperfine + baseline-subtraction, same as its other 7 libraries) — a new GNU-time script would've been redundant and incompatible with that pipeline. Built the binaries via `movetk_cpp/build.sh` and ran the (now-guarded, skips gracefully if binaries are missing) MoveTK section of `run_hyperfine.sh` standalone. See `jump_lengths/results/py312_amd_ryzen_9_9950x3d_32c/results_notes.md`.
- [x] **`generative_models`**: audited (2026-09-01) — the "missing plain speed/memory pair" turned out not to be a real per-host gap at all (that pair is always sourced from a fixed legacy directory, never generated per-host, for any CPU). The real gap was `next_location_memory_{fastmob,humobi}_{1M,10M,100M}.json` (missing `memray` in humobi's venv, one stale pre-data checkpoint) — fixed, table regenerated clean. See `generative_models/results/py312_amd_ryzen_9_9950x3d_32c/results_notes.md`.
- [x] **`trajectory_hierarchy`**: done (2026-09-01), `results/py312_amd_ryzen_9_9950x3d_32c/`. Needed a stale fastmob nightly-branch extension rebuild (`maturin develop --release`) first. trackintel's known `generate_tours` AssertionError reproduced at n20/n60/full as expected (not a new bug).
- [x] **`jump_lengths`** (Python suite): done (2026-09-01), `results/py312_amd_ryzen_9_9950x3d_32c/`. Needed `hyperfine` built from source (no sudo on this host), a new `tracktable` venv, and `prepare_data.py` run for the 4 missing size tiers. One case (`ptrail_all_full`) was accidentally run concurrently with MoveTK's `cmake --build` and had to be rerun clean — see results_notes.md.

### i7 (Intel Core i7-10700, 16c) — mostly caught up, finish what's left

A big campaign (`scripts/run_i7_campaign.sh` + `run_i7_campaign2.sh`) already
landed `motifs`, `mobility_laws`, `social_recast`, `network`, and `privacy`
in one pass. Don't re-run any of these five — they're done (see the answers
table above for the one caveat on `social_recast`'s capped size ladder).

- [x] **`privacy`** — done, already correctly labeled `py312_intel_core_i7_10700_16c`.
- [x] **`motifs`** — done, full 10-row ladder.
- [x] **`mobility_laws`** — done, full 30-row matrix.
- [x] **`social_recast`** — done at 100k/1M/10M (100M deliberately skipped, see notes above/`results_notes.md`).
- [x] **`network`** — done, full 18/18 rows including stplanr + transbigdata.
- [ ] **`preprocessing`**: **not a rerun task.** Checkpoints already cover all 25 operations × both orders × both scales, plus skmob comparison for filter/compress/stay_locations/cluster. Regenerate the aggregate JSON/table from the existing checkpoint directory (re-run `run_table_benchmarks.py` **without** `--rerun` so it picks up and merges existing checkpoints rather than recomputing, or use `--tables-from` once a fresh aggregate JSON exists) and confirm the resulting table shows real numbers, not `n/a`, for all 25 ops. Only launch new fastmob work here if the regenerated table reveals a checkpoint is genuinely missing/corrupt.
- [ ] **`trajectory_hierarchy`**: status unclear — see "Known traps" above. First confirm with whoever ran the i7 campaign whether this suite's step actually executed on i7 hardware (the `results/raw/` timestamps say no). If it didn't, run `run_suite.sh` fresh; either way, this suite writes to the same unlabeled `results/raw/` regardless of host, so consider patching it to accept an output directory before running again, or you'll clobber whatever host's numbers are in there now.
- [ ] **`measures`**: still needs the Xeon-vs-i7 measure-set reconciliation described in question 3 above; not resolved by this campaign.
- [ ] **`outliers/movetk_cpp`**, **`simplify/movetk_cpp`**: never run here, unaffected by this campaign.
- [ ] **`generative_models`**: still needs the `recovered/<case>/*.json` consolidation described above, unaffected by this campaign.
- [ ] **`jump_lengths`** (Python suite) and **`jump_lengths/movetk_cpp`**: still open, unaffected by this campaign — lowest priority on this host given how much else above is already closed out.

---

## Last day: regeneration and audit (all hosts' data, run from any one machine once results are synced)

- [ ] `python3 benchmarks/plot_benchmarks.py --suite all --metric both` and `--suite preprocessing --preprocessing-largest-case --metric both`.
- [ ] Re-open every `*_notes.md` companion file touched this week and add a dated entry — per `CLAUDE.md`'s table-note convention, the `.tex`/`.md` tables themselves stay short; anything about what broke, what got rerun, what's still `n/a` goes in the notes file, not the table.
- [ ] Diff each suite's row/operation count across the 3 hosts one more time — the goal isn't just "ran on all 3," it's "the same operations, same libraries, same order semantics on all 3," otherwise the cross-CPU comparison in the plots is comparing different things.
- [ ] Update this file's checkboxes and leave it in place — do not delete after the campaign; it's the record of what was verified and when.
