#!/usr/bin/env bash
# hyperfine sweep for MoveTK's outlier-detection drivers against the same
# 4M-row GeoLife slice the preprocessing table uses (data/geolife_4M.csv,
# prepared by ../../data prep, uid/row_index/lat/lon/timestamp_s schema).
#
# smart_greedy is deliberately excluded: a standalone timed run at just
# 100k rows did not finish in 5+ minutes (matches the same
# same-tail-duplication inefficiency fastmob's own SmartGreedy had before
# being fixed -- see fastmob-core/src/preprocessing/outliers/greedy.rs),
# so a 4M-row hyperfine sweep would not be a reasonable use of the
# available time. greedy/zheng are both fast (~6-7s at 4M, confirmed via a
# direct timed run) and safe to sweep properly.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

REPO_ROOT="../../.."
MOVETK_BUILD="$REPO_ROOT/movetk/build/examples"
DATA="data/geolife_4M.csv"
mkdir -p results/raw

echo "=== outliers baseline (read-only) ==="
hyperfine \
  --warmup 1 --min-runs 5 \
  --export-json "results/raw/movetk_outliers_baseline.json" \
  --command-name "geolife_4M" \
  "timeout 120 $MOVETK_BUILD/outliers_baseline $DATA"

echo "=== outliers_greedy (full) ==="
hyperfine \
  --warmup 1 --min-runs 5 \
  --export-json "results/raw/movetk_outliers_greedy_full.json" \
  --command-name "geolife_4M" \
  "timeout 120 $MOVETK_BUILD/outliers_greedy $DATA 100.0 /tmp/movetk_greedy_out.json"

echo "=== outliers_zheng (full) ==="
hyperfine \
  --warmup 1 --min-runs 5 \
  --export-json "results/raw/movetk_outliers_zheng_full.json" \
  --command-name "geolife_4M" \
  "timeout 120 $MOVETK_BUILD/outliers_zheng $DATA 100.0 1 /tmp/movetk_zheng_out.json"

echo ""
echo "Done. Results in results/raw/*.json"
