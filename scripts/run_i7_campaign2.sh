#!/usr/bin/env bash
# Continuation of the i7-10700 campaign: motifs, mobility_laws, social_recast
# (steps 2-4 of the ordered list). Launched only after preprocessing's
# gap-fill (step 1) fully finished, so no fastmob process from a different
# suite overlaps with these -- see CLAUDE.md's fastmob-serialization rule.
# Each of these three suites is itself fastmob-only, so they still run
# strictly one at a time within this one script/process.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
REPO_ROOT="$(pwd)"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
# Actual on-disk location -- NOT data/raw/yjmob_wgs84_simple.parquet, the path
# every README/script comment in this repo assumes. See
# scripts/campaign_logs_i7/README_BLOCKED.md's 2026-08-29 update.
export FASTMOB_YJMOB_DATA_PATH="$REPO_ROOT/data/yjmob_wgs84_simple.parquet"

LOG_DIR="$REPO_ROOT/scripts/campaign_logs_i7"
mkdir -p "$LOG_DIR"

section() {
    echo
    echo "################################################################"
    echo "# $1  ($(date -Is))"
    echo "################################################################"
}

# ---------------------------------------------------------------------------
# 2. motifs -- fastmob-only, YJMob ladder incl. full scale + Memray.
#    --output-dir passed explicitly: this suite's own default-output-dir
#    logic resolves into the sibling fastmob/ repo's benchmarks/ folder on
#    this host (package-name-collision issue noted in MULTI_CPU_BENCHMARKS.md
#    and in the Ryzen campaign script), so the default must not be relied on.
# ---------------------------------------------------------------------------
section "2/4 motifs"
"$FASTMOB_PYTHON" benchmarks/motifs/run_table_benchmarks.py --rerun \
    --output-dir benchmarks/motifs/results/py312_intel_core_i7_10700_16c \
    2>&1 | tee "$LOG_DIR/4_motifs.log"

# ---------------------------------------------------------------------------
# 3. mobility_laws -- fastmob-only, YJMob ladder incl. full scale.
# ---------------------------------------------------------------------------
section "3/4 mobility_laws"
"$FASTMOB_PYTHON" benchmarks/mobility_laws/run_table_benchmarks.py --rerun \
    2>&1 | tee "$LOG_DIR/5_mobility_laws.log"

# ---------------------------------------------------------------------------
# 4. social_recast -- fastmob-only, YJMob row-count ladder.
#    --rows deliberately excludes the script's default 100M tier: Ryzen (89GB
#    RAM) OOM'd there from RECAST's per-day event-graph construction, which
#    the Ryzen results_notes.md describes as *unbounded* growth (~15GB/20s),
#    not a fixed peak. This i7 host has more total/available RAM (125GB/97GB
#    free) but "unbounded growth" means more RAM buys more runway before the
#    same crash, not safety, and this is a shared multi-user machine where an
#    OOM can take down other people's processes too -- capped the same way,
#    with a matching results_notes.md instead of a silently dropped tier.
# ---------------------------------------------------------------------------
section "4/4 social_recast"
mkdir -p benchmarks/social_recast/results/py312_intel_core_i7_10700_16c
# Unlike motifs/mobility_laws, this script does NOT read FASTMOB_YJMOB_DATA_PATH
# -- it only has --data-path (default data/raw/yjmob_wgs84_simple.parquet, which
# doesn't exist on this host). Must be passed explicitly.
"$FASTMOB_PYTHON" benchmarks/social_recast/run_recast_benchmark.py \
    --data-path "$FASTMOB_YJMOB_DATA_PATH" \
    --rows 100000 1000000 10000000 \
    --results-dir benchmarks/social_recast/results/py312_intel_core_i7_10700_16c \
    2>&1 | tee "$LOG_DIR/6_social_recast.log"

section "Campaign driver 2 finished"
