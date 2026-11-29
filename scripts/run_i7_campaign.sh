#!/usr/bin/env bash
# Sequential driver for the remaining Intel Core i7-10700 (16c, py312) multi-CPU
# campaign suites. Every fastmob invocation in this file runs one at a time, in
# this one process, so fastmob work is never concurrent across suites (see
# CLAUDE.md's "Never run more than one fastmob benchmark process at a time,
# system-wide"). Comparison-library child processes each suite spawns are fine
# to run as part of their own suite's step; nothing here backgrounds a second
# suite while another is still going.
#
# Scope: this host was missing several comparison-library venvs (trackintel,
# transbigdata, movingpandas -- rebuilt from each library's README before this
# script was written) and the YJMob100K parquet fixture entirely. motifs,
# mobility_laws, and social_recast all require FASTMOB_YJMOB_DATA_PATH pointed
# at a local YJMob100K/HuMob Challenge parquet (~572MB, not redistributable,
# not present anywhere on this host) -- they are skipped here, not run. See
# scripts/campaign_logs_i7/README_BLOCKED.md.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
REPO_ROOT="$(pwd)"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
MOVINGPANDAS_PYTHON="$REPO_ROOT/movingpandas/.venv/bin/python"

LOG_DIR="$REPO_ROOT/scripts/campaign_logs_i7"
mkdir -p "$LOG_DIR"

section() {
    echo
    echo "################################################################"
    echo "# $1  ($(date -Is))"
    echo "################################################################"
}

# ---------------------------------------------------------------------------
# 1. trajectory_hierarchy -- trackintel vs fastmob, GeoLife user-count tiers.
# ---------------------------------------------------------------------------
section "1/2 trajectory_hierarchy"
(
    cd benchmarks/trajectory_hierarchy
    FASTMOB_PYTHON="$FASTMOB_PYTHON" bash run_suite.sh
) 2>&1 | tee "$LOG_DIR/1_trajectory_hierarchy_sweep.log"

"$MOVINGPANDAS_PYTHON" benchmarks/trajectory_hierarchy/analyze_results.py \
    2>&1 | tee "$LOG_DIR/1_trajectory_hierarchy_analyze.log"

# ---------------------------------------------------------------------------
# 2. network -- fastmob vs transbigdata (Python) and stplanr/OSRM (R, if the
#    sf/osrm/stplanr R packages finished installing in time) on GeoLife
#    Beijing points + cached road graphs. Output dir is auto-detected from
#    /proc/cpuinfo (py312_intel_core_i7_10700_16c); do not override.
#    If R packages aren't ready, stplanr cases record status=error per the
#    script's own try/except-around-each-case design -- not a crash, and a
#    legitimate result per CLAUDE.md ("treat errors as results"). A later
#    --rerun (same command) will pick up only the missing/error checkpoints
#    once R is ready.
# ---------------------------------------------------------------------------
section "2/2 network"
"$FASTMOB_PYTHON" benchmarks/network/run_table_benchmarks.py \
    2>&1 | tee "$LOG_DIR/2_network.log"

section "Campaign driver finished"
