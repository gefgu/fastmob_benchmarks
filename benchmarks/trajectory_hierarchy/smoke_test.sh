#!/usr/bin/env bash
# Quick sanity pass at the smallest tier (n5, 5 users / ~1.46M rows) before spending the
# full sweep's time budget. Confirms both libraries complete all 6 stages without error.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
DATA="$(cd ../.. && pwd)/data/geolife_sorted_n5.csv"

echo "=== trackintel (n5, 1 iteration) ==="
timeout 300 ../../trackintel/.venv/bin/python compute_trackintel.py \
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
