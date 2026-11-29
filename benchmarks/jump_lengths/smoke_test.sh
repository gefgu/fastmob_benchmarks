#!/usr/bin/env bash
# RETIRED with run_hyperfine.sh (METHODOLOGY.md): jump_lengths is measured by benchmarks/measures
# (`--names jump_lengths`) and benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py. This sanity pass only
# checks that the legacy compute_*.py scripts still run once at 1k rows.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

REPO_ROOT="../.."
DATA="$REPO_ROOT/data/brightkite_sorted_1k.csv"

declare -A VENVS=(
  [humobi]="$REPO_ROOT/humobi/.venv/bin/python"
  [movingpandas]="$REPO_ROOT/movingpandas/.venv/bin/python"
  [ptrail]="$REPO_ROOT/ptrail/.venv/bin/python"
  [scikitmobility]="$REPO_ROOT/scikitmobility/.venv/bin/python"
  [trackintel]="$REPO_ROOT/trackintel/.venv/bin/python"
  [tracktable]="$REPO_ROOT/tracktable/.venv/bin/python"
  [transbigdata]="$REPO_ROOT/transbigdata/.venv/bin/python"
)

PASS=0
FAIL=0

for lib in "${!VENVS[@]}"; do
  py="${VENVS[$lib]}"

  if out=$("$py" baseline_pandas.py --data "$DATA" 2>&1); then
    echo "PASS  ${lib}_baseline"
    PASS=$((PASS + 1))
  else
    echo "FAIL  ${lib}_baseline: $(echo "$out" | tail -1)"
    FAIL=$((FAIL + 1))
  fi

  start=$(date +%s.%N)
  if out=$("$py" "compute_${lib}.py" --data "$DATA" 2>&1); then
    end=$(date +%s.%N)
    elapsed=$(echo "$end - $start" | bc)
    echo "PASS  ${lib}_compute (${elapsed}s)"
    PASS=$((PASS + 1))
  else
    echo "FAIL  ${lib}_compute: $(echo "$out" | tail -1)"
    FAIL=$((FAIL + 1))
  fi
done

# MoveTK
MOVETK_BASELINE="$REPO_ROOT/movetk/build/examples/jump_lengths_baseline"
MOVETK_BENCH="$REPO_ROOT/movetk/build/examples/jump_lengths_bench"

if out=$("$MOVETK_BASELINE" "$DATA" 2>&1); then
  echo "PASS  movetk_baseline"
  PASS=$((PASS + 1))
else
  echo "FAIL  movetk_baseline: $out"
  FAIL=$((FAIL + 1))
fi

if out=$("$MOVETK_BENCH" "$DATA" 2>&1); then
  echo "PASS  movetk_compute"
  PASS=$((PASS + 1))
else
  echo "FAIL  movetk_compute: $out"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "Summary: $PASS passed, $FAIL failed"
[ "$FAIL" -eq 0 ]
