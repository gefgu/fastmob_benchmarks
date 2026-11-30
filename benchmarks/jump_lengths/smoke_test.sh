#!/usr/bin/env bash
# RETIRED with run_hyperfine.sh (METHODOLOGY.md): jump_lengths is measured by benchmarks/measures
# (`--names jump_lengths`) and benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py. This sanity pass only
# checks that the compute_*.py scripts still run once at 1k rows.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1

REPO_ROOT="$(cd ../.. && pwd)"
DATA="${FASTMOB_BENCH_DATA:-$REPO_ROOT/data}/brightkite_sorted_1k.csv"

# Interpreters: $<LIB>_PYTHON (e.g. SKMOB_PYTHON) overrides .venvs/<lib>/bin/python (scripts/setup_benchmark_env.sh).
# compute_<lib>.py names differ from the env names for scikit-mobility (compute_scikitmobility.py <- skmob).
declare -A ENV_FOR=(
  [humobi]=humobi
  [movingpandas]=movingpandas
  [ptrail]=ptrail
  [scikitmobility]=skmob
  [trackintel]=trackintel
  [tracktable]=tracktable
  [transbigdata]=transbigdata
)

PASS=0
FAIL=0

for lib in "${!ENV_FOR[@]}"; do
  env_name="${ENV_FOR[$lib]}"
  override="${env_name^^}_PYTHON"
  py="${!override:-$REPO_ROOT/.venvs/$env_name/bin/python}"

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
