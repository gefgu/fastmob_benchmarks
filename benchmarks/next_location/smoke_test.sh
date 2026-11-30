#!/usr/bin/env bash
# Quick sanity pass at the smallest tier (n500, 500 users / ~257k rows) before
# spending the full sweep's time budget. Confirms both libraries complete both
# stages (fit, predict) without error at order=2.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
REPO_ROOT="$(cd ../.. && pwd)"
HUMOBI_PYTHON="${HUMOBI_PYTHON:-$REPO_ROOT/.venvs/humobi/bin/python}"
DATA="${FASTMOB_BENCH_DATA:-$REPO_ROOT/data}/brightkite_users_n500.csv"

echo "=== humobi (n500, 1 iteration) ==="
timeout 300 "$HUMOBI_PYTHON" compute_humobi.py --data "$DATA" --label smoke --order 2 --iterations 1

echo
echo "=== fastmob pandas (n500, 1 iteration) ==="
timeout 120 "$FASTMOB_PYTHON" compute_fastmob.py --data "$DATA" --label smoke --order 2 --backend pandas --iterations 1

echo
echo "=== fastmob polars (n500, 1 iteration) ==="
timeout 120 "$FASTMOB_PYTHON" compute_fastmob.py --data "$DATA" --label smoke --order 2 --backend polars --iterations 1

echo
echo "Smoke test passed. Cleaning up smoke-test result files..."
rm -f results/raw/humobi_order2_smoke.json results/raw/fastmob_pandas_order2_smoke.json results/raw/fastmob_polars_order2_smoke.json
