#!/usr/bin/env bash
# Quick sanity pass at the smallest tier (n5, 5 users / ~1.46M rows) before spending the
# full sweep's time budget. Confirms both libraries complete all 6 stages without error.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
REPO_ROOT="$(cd ../.. && pwd)"
DATA="${FASTMOB_BENCH_DATA:-$REPO_ROOT/data}/geolife_sorted_n5.csv"
TRACKINTEL_PYTHON="${TRACKINTEL_PYTHON:-$REPO_ROOT/.venvs/trackintel/bin/python}"

echo "=== trackintel (n5, 1 iteration) ==="
timeout 300 "$TRACKINTEL_PYTHON" compute_trackintel.py \
    --data "$DATA" --label smoke --iterations 1

echo
echo "=== fastmob pandas (n5, 1 iteration) ==="
timeout 120 "$FASTMOB_PYTHON" compute_fastmob.py \
    --data "$DATA" --label smoke --backend pandas --iterations 1

echo
echo "=== fastmob polars (n5, 1 iteration) ==="
timeout 120 "$FASTMOB_PYTHON" compute_fastmob.py \
    --data "$DATA" --label smoke --backend polars --iterations 1

echo
echo "Smoke test passed. Cleaning up smoke-test result files..."
rm -f results/raw/trackintel_smoke.json results/raw/fastmob_pandas_smoke.json results/raw/fastmob_polars_smoke.json
