# MoveTK outliers — coverage notes

## Ryzen 9 9950X3D added, 2026-09-01

`results/amd_ryzen_9_9950x3d_32c/` now exists, same 5 cases, all `ok`.
`data/geolife_4M.csv` didn't exist on this host and no prep script for it
was found committed anywhere -- reconstructed via a new
`prepare_data.py` in this directory (first 4M rows of `data/
geolife_sorted_full.csv`, mapped to this driver's `uid,row_index,lat,lon,
timestamp_s` schema; `row_index` is just a 0-based sequential index, not
used in any computation by the C++ drivers). The MoveTK C++ toolchain
itself (`../../../movetk/.conda-env`, `.../build`) also didn't exist on
this host -- bootstrapped via `scripts/setup_movetk_ryzen.sh` (Miniconda,
since GitHub's release-asset CDN was unreachable from this host but
`repo.anaconda.com`/`conda.anaconda.org` were fine).

Results: baseline 1.03s, greedy 2.3s, zheng 2.8s (all close to Xeon's
3.23s/8.16s/7.80s despite Ryzen's higher single-core clocks -- MoveTK's
hand-rolled I/O-bound baseline and greedy/zheng's own algorithmic cost
apparently don't scale down as much as fastmob's own numbers do on this
host). fastmob_pandas_baseline 0.80s, fastmob_polars_baseline 0.20s (vs.
Xeon's 2.41s/0.36s) -- consistent with Ryzen's stronger single-thread
pandas performance and comparable polars performance already seen
elsewhere in this repo's Ryzen column.

## Now also on Core i7-10700, as of 2026-09-01

`results/intel_core_i7_10700_16c/` added. Two real gaps had to be closed
first, neither of which was a rerun of anything that used to work:

1. **No MoveTK toolchain existed on this host at all.** `movetk/.conda-env`
   had to be built from scratch (conda wasn't even installed on this host
   until partway through this session). First attempt failed to link
   anything (`undefined reference to memcpy@GLIBC_2.14` etc.) because
   `~/.condarc` lists both `conda-forge` and `defaults`, and without
   `--override-channels`, the classic solver (no working libmamba here --
   missing `libarchive.so.19`) pulled `gcc_impl_linux-64`/`gxx_impl_linux-64`
   from `defaults` while `libstdc++`/`sysroot_linux-64` came from
   `conda-forge` -- an ABI mismatch. Fixed by adding `--override-channels`
   to `scripts/setup_movetk.sh`'s `conda create` call; rebuilt clean, all 99
   MoveTK unit tests pass.
2. **`data/geolife_4M.csv` was never committed** (gitignored data, evidently
   only ever present locally on whichever host first ran this suite).
   Regenerated from `data/geolife_sorted_full.csv` (first 4M rows,
   `uid,row_index,lat,lon,timestamp_s` per `outliers_baseline.cpp`'s
   hand-rolled parser) -- see `scripts/campaign_logs_i7/` for the one-off
   prep script used.

i7 numbers (same GNU-time/avg-of-3 method): baseline 2.08s, greedy 4.43s,
zheng 4.67s, fastmob-pandas-baseline 1.33s, fastmob-polars-baseline 0.22s.
Every row is faster than Xeon's (baseline 3.23s/greedy 8.16s/zheng 7.80s/
pandas 2.41s/polars 0.36s) despite fewer cores (16c vs 40c) -- consistent
with these being single-threaded, per-core-speed-bound workloads (MoveTK's
drivers and fastmob's plain CSV read are not parallelized), where the i7's
higher per-core clock matters more than Xeon's extra core count.

## Xeon-only, as of 2026-08-30

`results/raw/` is legacy: hyperfine output from the Xeon Silver 4316 host,
unlabeled (no per-CPU directory, and the hyperfine JSONs don't record which
host ran them). Kept for historical reference, not regenerated.

`results/intel_xeon_silver_4316_40c/` is current: produced by
`run_benchmarks.py` (added 2026-08-30, replacing the old hyperfine-based
`run_hyperfine.sh` — GNU `/usr/bin/time -v`, averaged over 3 runs per case,
matching this repo's standard methodology instead of hyperfine's). This is
still Xeon-only — Ryzen and Core i7 have never run this suite. See
`MULTI_CPU_BENCHMARKS.md` and `CLAUDE.md` for the wider pattern (MoveTK is
easy to miss in a multi-CPU audit since it's outside `run_table_benchmarks.py`).

## `smart_greedy` is intentionally excluded

A standalone timed run at just 100k rows didn't finish in 5+ minutes (same
tail-duplication inefficiency fastmob's own SmartGreedy had before it was
fixed — see `fastmob-core/src/preprocessing/outliers/greedy.rs`). `greedy`
and `zheng` are both fast (~7-8s at 4M rows) and are the only two swept.

When this suite is eventually run on Ryzen/Core i7, reuse this same
`greedy`+`zheng`-only scope unless smart_greedy's underlying performance
has since changed enough to be worth re-testing.

## 2026-08-30 Xeon results vs. fastmob (comparable ops only)

GNU-time average of 3 runs, 4M-row GeoLife slice, peak RSS via `/usr/bin/
time -v` (not memray, so not directly comparable to fastmob's memray-based
peak-heap numbers — time only, RSS is a rough magnitude check):

| op | MoveTK (C++) | fastmob-pandas | fastmob-polars |
|---|---|---|---|
| baseline (CSV read/parse only, no algorithm) | 3.23s | 2.41s | 0.36s |
| greedy | 8.16s | 1.41s\* | 1.12s\* |
| zheng | 7.80s | 1.36s\* | 1.12s\* |

\*greedy/zheng fastmob numbers are from `../../preprocessing/results/
py313_intel_xeon_silver_4316_40c/checkpoints/` (different, larger fastmob
GeoLife file with extra columns — `location id`, parsed datetime — not the
MoveTK driver's plain 5-column CSV) and time the algorithm only, on
already-loaded data; they are not directly additive with the baseline row
above (different input files, different measurement boundary). They're
included for the "is fastmob faster at the actual operation" comparison,
not to be summed with the baseline row.

`fastmob_pandas_baseline`/`fastmob_polars_baseline` are the fair
apples-to-apples counterpart to MoveTK's own baseline: `pd.read_csv`/
`pl.read_csv` on the **exact same** `data/geolife_4M.csv` MoveTK's drivers
read, nothing else (no Positionfixes construction, no datetime parsing —
MoveTK's baseline doesn't do the equivalent of those either). At that
narrow scope, polars parses the file ~9x faster than MoveTK's hand-rolled
C++ CSV parser (0.36s vs 3.23s); pandas is roughly on par with MoveTK
(2.41s vs 3.23s). The algorithmic gap (fastmob ~6-7x faster than MoveTK on
greedy/zheng themselves) is separate from, and larger than, this pure I/O
difference.
