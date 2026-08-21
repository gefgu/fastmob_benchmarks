#!/bin/bash
# One-off script (not part of the harness): re-runs every case that previously
# hit the 900s --case-timeout-seconds budget, sequentially (to keep timing
# measurements clean, no CPU contention between simultaneous cases), ordered
# fastest-to-slowest by best available evidence, with a larger per-case budget.
#
# Resumed mid-sequence after fastmob's own Rust-kernel rewrite of
# _expand_to_5min_trajectory (see measures_notes.md) landed and a maturin
# rebuild replaced the installed fastmob._core .so -- exploration_profiling
# and intermittance_and_degree_of_return (both already-ok from the OLD
# implementation, and the timed-out intermittance pandas case) need a forced
# --rerun to pick up the new kernel, not just --rerun-statuses timeout.
set -x
cd /mnt/raid5/gustavo/fastmob_benchmarks/benchmarks/measures

TIMEOUT=3600

echo "=== Tier 3 (re-run with new Rust kernel): fastmob exploration_profiling / intermittance_and_degree_of_return (both backends) ==="
python3 run_table_benchmarks.py --names exploration_profiling intermittance_and_degree_of_return \
  --case-libraries fastmob --rerun --case-timeout-seconds $TIMEOUT

echo "=== Tier 4: ptrail number_of_locations ==="
python3 run_table_benchmarks.py --names number_of_locations \
  --case-libraries ptrail --rerun-statuses timeout --case-timeout-seconds $TIMEOUT

echo "=== Tier 5 (re-run with new Rust kernel): fastmob compute_profiles (pandas + polars) ==="
python3 run_table_benchmarks.py --names compute_profiles \
  --case-libraries fastmob --rerun --case-timeout-seconds $TIMEOUT

echo "ALL_TIERS_DONE"
