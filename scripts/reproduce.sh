#!/usr/bin/env bash
# One entry point for the paper pipeline. See METHODOLOGY.md.
#
#   bash scripts/reproduce.sh setup            # fastmob env + frozen comparison environments
#   bash scripts/reproduce.sh tables [suites]  # preprocessing, measures (default) -- ONE global queue
#   bash scripts/reproduce.sh figures          # paper figures from the checkpoints
#   bash scripts/reproduce.sh test             # unit tests (no benchmark runs)
#
# Final paper runs: nothing else running, performance governor (METHODOLOGY.md section 6). The `tables` step runs
# every case sequentially in this one process, fastmob and comparison libraries alike.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
cmd="${1:-help}"; shift || true

case "$cmd" in
  setup)
    bash scripts/setup_env.sh
    echo "Comparison environments: bash scripts/setup_benchmark_env.sh <skmob|movingpandas|ptrail|transbigdata|pymove>"
    echo "Exact package sets: benchmarks/environments/locks/<library>.txt"
    ;;
  tables)
    suites=("$@"); [ ${#suites[@]} -eq 0 ] && suites=(preprocessing measures)
    gov="$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || echo unknown)"
    [ "$gov" = "performance" ] || echo "WARNING: CPU governor is '$gov', not 'performance' (results are recorded with it)." >&2
    PY="$(bash scripts/fastmob_python.sh)"
    for suite in "${suites[@]}"; do
      case "$suite" in
        preprocessing) "$PY" benchmarks/preprocessing/run_table_benchmarks.py --order both ;;
        measures)
          "$PY" benchmarks/measures/run_table_benchmarks.py --order raw
          "$PY" benchmarks/measures/run_table_benchmarks.py --order sorted ;;
        *) echo "suite '$suite' has not been ported to the protocol yet (docs/coverage_matrix.md)"; exit 2 ;;
      esac
    done
    ;;
  figures)
    python3 benchmarks/plot_benchmarks.py --suite all --metric both "$@"
    ;;
  test)
    PY="$(bash scripts/fastmob_python.sh)"
    "$PY" -m pytest -q -m "not slow" benchmarks/tests
    ;;
  *)
    sed -n '2,12p' "$0"; exit 0 ;;
esac
