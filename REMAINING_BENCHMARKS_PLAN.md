# Remaining benchmark campaign — 1-week plan across 3 hosts

**Deadline: 1 week from today.** Three hosts in scope: **Xeon** (Intel Xeon
Silver 4316, 40c, primary/most-complete host), **Ryzen** (AMD Ryzen 9
9950X3D, 32c), **i7** (Intel Core i7-10700, 16c, furthest behind). This file
is the single source of truth for what's left — read it fully before running
anything, and update the relevant checklist item (`[x]`) as you finish it so
the next session (human or agent) knows what's actually done versus what's
merely present-looking in a `results/` directory.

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
| 2 | preprocessing: all CPU × format × library? | **No.** Xeon has all 25 operations at `raw` order; only 4 of those 25 (filter/compress/stay_locations/cluster) also have a `sorted`-order **fastmob** row, and even for those 4, the comparison libraries (skmob, movingpandas) were never rerun at `sorted` order — their checkpoint is `raw`-only. Ryzen and i7 each have **only those same 4 operations**, fastmob-only, both orders — the other 21 operations have never run on Ryzen or i7 at all, for any library. |
| 3 | measures: same coverage? | **No, and murkier than preprocessing.** Xeon has a 37-measure fastmob+skmob run (`_geolife4M`, order unrecorded/mixed) plus a separately-run 16-measure fastmob-only `order=sorted` file mislabeled `_indexed_vs_presorted` (it is **not** both orders — it's Presorted only; the Indexed/raw counterpart for those 16 measures was never run on Xeon). skmob's own Indexed-vs-Presorted split has never been run on Xeon at all. Ryzen and i7 each have a 22-23-measure raw+sorted fastmob-only run whose measure set doesn't match Xeon's 37 one-for-one — needs an explicit reconciliation pass, not a blind "run more." |
| 4 | Daily motif creation (`motifs/`)? | Xeon and Ryzen: **complete** (100k/1M/10M/100M/full × pandas/polars, 10 rows each). **i7: not started at all** — no directory exists. |
| 5 | Mobility laws (`mobility_laws/`)? | Xeon and Ryzen: **complete** (`daily_lognormal`/`truncated_powerlaw`/`visitation_law` × pandas/polars × 5 sizes = 30 rows each). **i7: not started.** |
| 6 | RECAST / social analysis (`social_recast/`)? | **Only Ryzen has ever run this.** Xeon and i7 both have nothing — this is the one place Xeon is behind Ryzen, worth noting since Xeon is otherwise the most complete host. |
| 7 | Network module, 5 scenarios? | The suite actually has **6 operation categories** (Build Road Network Fetch/Extract, Build Road Network CH Prep, Snap Locations to Graph, Compute Network Distances, Route Geometry, OD Desire Lines) × 3 bbox scales = 18 rows — not literally 5; flag if you meant something more specific and we'll reconcile. Xeon and Ryzen: **complete** (18/18 each). **i7: not started**, no directory exists. |
| 8 | Privacy (`privacy/`)? | **Functionally complete on all 3 hosts already.** Xeon has 3 repeat-count variants (`repeat10/30/50`; `repeat30` is the one referenced in `MULTI_CPU_BENCHMARKS.md`'s example command — treat it as canonical, `repeat50` is fastmob-only, no skmob rerun at that depth). Ryzen is complete. i7's data already exists too, but is sitting under the generic legacy name `py312_x86_64` instead of `py312_intel_core_i7_10700_16c` (confirmed via its own `cpu_model` metadata: `Intel(R) Core(TM) i7-10700 CPU @ 2.90GHz`) — this needs a **rename, not a rerun**. |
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
  run as "host unknown" and re-run fresh, labeled, on all 3.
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

- [ ] **`preprocessing`**: the big one. 21 of 25 operations have never run here, for any library. `python3 benchmarks/preprocessing/run_table_benchmarks.py --order both --rerun` — do **not** pass `--case-libraries`/`--case-backends`, that silently drops MovingPandas/PTRAIL comparison rows (they carry `backend=None`). Verify via `comparison_libraries()` in the script which of the 21 missing ops have a real skmob/MovingPandas/PTRAIL analogue before assuming fastmob-only.
- [ ] **`outliers/movetk_cpp`** and **`simplify/movetk_cpp`**: never run here. Build via each directory's `build.sh`, run via `run_benchmarks.py` (already GNU-time-based, just needs a Ryzen pass) into `results/amd_ryzen_9_9950x3d_32c/` (match the Xeon directory-naming convention already used there).
- [ ] **`jump_lengths/movetk_cpp`**: same as Xeon's task above — wait for Xeon to land `run_benchmarks.py` first (or write it once, reuse verbatim on both hosts) rather than duplicating the harness.
- [ ] **`generative_models`**: audit existing 7 files against Xeon's 8 (missing the plain non-large-scale speed/memory pair; has `_location_large_scale` variants Xeon lacks). Fill genuine gaps only, per the messiness note above.
- [ ] **`trajectory_hierarchy`**: run fresh, labeled `results/amd_ryzen_9_9950x3d_32c/`.
- [ ] **`jump_lengths`** (Python suite): run fresh, labeled.

### i7 (Intel Core i7-10700, 16c) — furthest behind, prioritize breadth over depth

Given 1 week and this host having the most missing ground, prioritize
**getting every suite to first-coverage** over polishing any one suite —
partial-but-present beats absent when the deadline hits.

- [ ] **`privacy`**: quick win, no rerun needed — `git mv benchmarks/privacy/results/py312_x86_64 benchmarks/privacy/results/py312_intel_core_i7_10700_16c` and update any hardcoded path references (check `plot_benchmarks.py` invocations/scripts that reference the old name).
- [ ] **`motifs`**: not started. `python3 benchmarks/motifs/run_table_benchmarks.py --rerun`. Verify fastmob's benchmark helper package wins import resolution first (documented gotcha in `MULTI_CPU_BENCHMARKS.md`).
- [ ] **`mobility_laws`**: not started. `python3 benchmarks/mobility_laws/run_table_benchmarks.py --rerun`.
- [ ] **`social_recast`**: not started. `python3 benchmarks/social_recast/run_recast_benchmark.py`.
- [ ] **`network`**: not started, no directory. `python3 benchmarks/network/run_table_benchmarks.py --rerun` — this suite does real OSM fetches/OSRM builds, budget extra wall-clock and check network access from this host first.
- [ ] **`preprocessing`**: same 21-of-25-missing situation as Ryzen, plus the 4 existing ops are fastmob-only (no comparison libraries at all yet, unlike Xeon/Ryzen which at least have skmob on those 4). `--order both --rerun`, same flag caveat as Ryzen's entry.
- [ ] **`measures`**: only has the 22-23-measure raw+sorted fastmob-only set; reconcile against Xeon's fuller 37-measure list and backfill, add skmob comparison at both orders once Xeon's own skmob-order gap (above) is resolved and the pattern is proven.
- [ ] **`outliers/movetk_cpp`**, **`simplify/movetk_cpp`**: never run here, same as Ryzen.
- [ ] **`generative_models`**: consolidate the `recovered/<case>/*.json` tree into a flat directory matching Xeon's layout, then diff against Xeon's 8-file matrix and backfill only genuine gaps.
- [ ] **`trajectory_hierarchy`**: run fresh, labeled `results/intel_core_i7_10700_16c/`.
- [ ] **`jump_lengths`** (Python suite) and **`jump_lengths/movetk_cpp`**: lowest priority on this host given everything else above — pick up only if time remains after the rest of this list.

---

## Last day: regeneration and audit (all hosts' data, run from any one machine once results are synced)

- [ ] `python3 benchmarks/plot_benchmarks.py --suite all --metric both` and `--suite preprocessing --preprocessing-largest-case --metric both`.
- [ ] Re-open every `*_notes.md` companion file touched this week and add a dated entry — per `CLAUDE.md`'s table-note convention, the `.tex`/`.md` tables themselves stay short; anything about what broke, what got rerun, what's still `n/a` goes in the notes file, not the table.
- [ ] Diff each suite's row/operation count across the 3 hosts one more time — the goal isn't just "ran on all 3," it's "the same operations, same libraries, same order semantics on all 3," otherwise the cross-CPU comparison in the plots is comparing different things.
- [ ] Update this file's checkboxes and leave it in place — do not delete after the campaign; it's the record of what was verified and when.
