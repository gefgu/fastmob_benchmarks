#!/usr/bin/env bash
# Sequential driver for the remaining Ryzen 9 9950X3D (py312) multi-CPU campaign
# suites. Every fastmob invocation in this file runs one at a time, in this one
# process, so fastmob work is never concurrent across suites (see CLAUDE.md's
# "Never run more than one fastmob benchmark process at a time, system-wide").
# skmob/humobi/trackintel/transbigdata child processes each suite spawns are
# fine to run as part of their own suite's step; nothing here backgrounds a
# second suite while another is still going.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
REPO_ROOT="$(pwd)"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
export FASTMOB_YJMOB_DATA_PATH="$REPO_ROOT/data/raw/yjmob_wgs84_simple.parquet"

LOG_DIR="$REPO_ROOT/scripts/campaign_logs"
mkdir -p "$LOG_DIR"

section() {
    echo
    echo "################################################################"
    echo "# $1  ($(date -Is))"
    echo "################################################################"
}

# ---------------------------------------------------------------------------
# 1. privacy -- smallest dataset in the repo.
# ---------------------------------------------------------------------------
section "1/7 privacy -- already complete"
# A full, correctly-scaled (--repeat-dataset 30, matching every other CPU's
# privacy column) run for this exact host already exists, committed under
# results/py312_unknown_cpu/ -- mislabeled by a platform.processor() bug in
# host_output_dir(), not a different machine. git-mv'd to the correct
# py312_amd_ryzen_9_9950x3d_32c name; nothing to run here.
#
# (The first attempt at this step used the script's own --repeat-dataset
# default of 1000, 33x larger than the repeat=30 every other CPU column
# uses -- skmob's KL2 attacks scale badly and that run was still grinding
# through a single attack after 56 minutes. Killed; if privacy ever needs
# a real rerun, pass --repeat-dataset 30 explicitly.)
echo "skipped: reusing existing py312_amd_ryzen_9_9950x3d_32c results (see script comment)" | tee "$LOG_DIR/1_privacy.log"

# ---------------------------------------------------------------------------
# 2. next_location -- HuMobi vs fastmob, Brightkite + YJMob ladders.
# ---------------------------------------------------------------------------
section "2/7 next_location -- preparing YJMob-tiered data"
"$FASTMOB_PYTHON" benchmarks/next_location/prepare_yjmob_data.py 2>&1 | tee "$LOG_DIR/2_next_location_yjmob_prep.log"

section "2/7 next_location"
(
    cd benchmarks/next_location
    FASTMOB_PYTHON="$FASTMOB_PYTHON" bash run_suite.sh
) 2>&1 | tee "$LOG_DIR/2_next_location_sweep.log"

"$REPO_ROOT/movingpandas/.venv/bin/python" benchmarks/next_location/analyze_results.py \
    2>&1 | tee "$LOG_DIR/2_next_location_analyze.log"

# ---------------------------------------------------------------------------
# 3. trajectory_hierarchy -- trackintel vs fastmob, GeoLife user-count tiers.
# ---------------------------------------------------------------------------
section "3/7 trajectory_hierarchy"
(
    cd benchmarks/trajectory_hierarchy
    FASTMOB_PYTHON="$FASTMOB_PYTHON" bash run_suite.sh
) 2>&1 | tee "$LOG_DIR/3_trajectory_hierarchy_sweep.log"

"$REPO_ROOT/movingpandas/.venv/bin/python" benchmarks/trajectory_hierarchy/analyze_results.py \
    2>&1 | tee "$LOG_DIR/3_trajectory_hierarchy_analyze.log"

# ---------------------------------------------------------------------------
# 4. social_recast -- fastmob-only, YJMob row-count ladder.
#    --rows deliberately excludes the script's default 100M tier: it OOMs
#    this 89GB host (RECAST's per-day event-graph construction scales badly
#    with density -- reproduced with ~15GB/20s unbounded growth; see
#    benchmarks/social_recast/results/py312_amd_ryzen_9_9950x3d_32c/
#    results_notes.md). A plain run with no --rows override silently loses
#    ALL results (100k/1M/10M included) because the script only writes its
#    output JSON once, at the very end, after every case finishes.
# ---------------------------------------------------------------------------
section "4/7 social_recast"
"$FASTMOB_PYTHON" benchmarks/social_recast/run_recast_benchmark.py \
    --rows 100000 1000000 10000000 \
    --results-dir benchmarks/social_recast/results/py312_amd_ryzen_9_9950x3d_32c \
    2>&1 | tee "$LOG_DIR/4_social_recast.log"

# ---------------------------------------------------------------------------
# 5. mobility_laws -- fastmob-only, YJMob ladder incl. full scale.
# ---------------------------------------------------------------------------
section "5/7 mobility_laws"
"$FASTMOB_PYTHON" benchmarks/mobility_laws/run_table_benchmarks.py \
    2>&1 | tee "$LOG_DIR/5_mobility_laws.log"

# ---------------------------------------------------------------------------
# 6. motifs -- fastmob-only, YJMob ladder incl. full scale + Memray.
#    --output-dir passed explicitly: this suite's own default-output-dir
#    logic resolves into the sibling fastmob/ repo's benchmarks/ folder on
#    this host (the known package-name-collision issue called out in
#    MULTI_CPU_BENCHMARKS.md), so the default must not be relied on.
# ---------------------------------------------------------------------------
section "6/7 motifs"
"$FASTMOB_PYTHON" benchmarks/motifs/run_table_benchmarks.py \
    --output-dir benchmarks/motifs/results/py312_amd_ryzen_9_9950x3d_32c \
    2>&1 | tee "$LOG_DIR/6_motifs.log"

# ---------------------------------------------------------------------------
# 7. network -- fastmob + transbigdata now; osrm_build/stplanr cases will
#    record status=error (Docker permission + no conda/R yet) instead of
#    crashing the sweep, and can be filled in later with the same --rerun
#    invocation once Docker/conda are set up (existing ok checkpoints are
#    reused, only missing/error ones need attention).
# ---------------------------------------------------------------------------
section "7/7 network"
"$FASTMOB_PYTHON" benchmarks/network/run_table_benchmarks.py \
    2>&1 | tee "$LOG_DIR/7_network.log"

section "Campaign driver finished"
