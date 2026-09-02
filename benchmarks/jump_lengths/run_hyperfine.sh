#!/usr/bin/env bash
# The real hyperfine sweep: baseline + full compute, across all 5 sizes,
# for each of the 8 libraries. One hyperfine invocation per (library, tier,
# baseline|full) -- separating baseline from full into distinct invocations
# avoids hyperfine's --command-name ambiguity when multiple base commands
# are combined with --parameter-list (it requires the name count to match
# the total expanded-benchmark count exactly, which multi-command +
# multi-parameter combos make awkward).
#
# Tuning tiers (see benchmarks/jump_lengths/README.md for the reasoning):
#   - Default: --warmup 1 --min-runs 10
#   - HuMobi (transitive TensorFlow import dominates every run): --warmup 1 --min-runs 5
#   - Tracktable at 1M/4M only (unvectorized per-row Python loop, confirmed
#     ~20s/~79s per run via a pre-sweep timed trial): --warmup 0 --min-runs 3,
#     wrapped in `timeout 300` as a safety net.
#   - MovingPandas at 1M/4M only (its geodesic add_distance() path is not
#     vectorized -- discovered live, ~109s/~432s per run via a pre-sweep
#     timed trial): --runs 2 (hyperfine's minimum), wrapped in `timeout 900`.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

REPO_ROOT="../.."
# RESULTS_ROOT lets a per-host run avoid clobbering the committed
# host-unknown results/raw/ (see results_notes.md) -- e.g.
# RESULTS_ROOT=results/py312_amd_ryzen_9_9950x3d_32c ./run_hyperfine.sh
RESULTS_ROOT="${RESULTS_ROOT:-results}"
mkdir -p "$RESULTS_ROOT/raw"

D1K="$REPO_ROOT/data/brightkite_sorted_1k.csv"
D10K="$REPO_ROOT/data/brightkite_sorted_10k.csv"
D100K="$REPO_ROOT/data/brightkite_sorted_100k.csv"
D1M="$REPO_ROOT/data/brightkite_sorted_1M.csv"
D4M="$REPO_ROOT/data/brightkite_sorted_4M.csv"
ALL_SIZES="$D1K,$D10K,$D100K,$D1M,$D4M"
SMALL_SIZES="$D1K,$D10K,$D100K"
LARGE_SIZES="$D1M,$D4M"

run_python_lib() {
  local lib="$1" min_runs="$2" warmup="$3" sizes="$4" out_suffix="$5"
  local venv="$REPO_ROOT/${lib}/.venv/bin/python"
  echo "=== ${lib} (${out_suffix}) baseline ==="
  hyperfine \
    --warmup "$warmup" --min-runs "$min_runs" \
    --parameter-list data_file "$sizes" \
    --export-json "$RESULTS_ROOT/raw/${lib}_${out_suffix}_baseline.json" \
    --command-name "{data_file}" \
    "timeout 300 $venv baseline_pandas.py --data {data_file}"

  echo "=== ${lib} (${out_suffix}) full ==="
  hyperfine \
    --warmup "$warmup" --min-runs "$min_runs" \
    --parameter-list data_file "$sizes" \
    --export-json "$RESULTS_ROOT/raw/${lib}_${out_suffix}_full.json" \
    --command-name "{data_file}" \
    "timeout 300 $venv compute_${lib}.py --data {data_file}"
}

# Default tier: all 5 sizes, warmup 1, min-runs 10
for lib in scikitmobility ptrail transbigdata trackintel; do
  run_python_lib "$lib" 10 1 "$ALL_SIZES" "all"
done

# Import-overhead-bound tier: HuMobi, all 5 sizes, fewer runs
run_python_lib "humobi" 5 1 "$ALL_SIZES" "all"

# Tracktable: default tier for small sizes, reduced tier for 1M/4M
run_python_lib "tracktable" 10 1 "$SMALL_SIZES" "small"
run_python_lib "tracktable" 3 0 "$LARGE_SIZES" "large"

# MovingPandas: default tier for small sizes; baseline stays default tier
# for all 5 (it's cheap -- just a pandas read), but full/compute needs a
# much longer per-run timeout and far fewer runs at 1M/4M.
run_python_lib "movingpandas" 10 1 "$SMALL_SIZES" "small"

echo "=== movingpandas (all) baseline (large sizes too -- cheap) ==="
MP_VENV="$REPO_ROOT/movingpandas/.venv/bin/python"
hyperfine \
  --warmup 1 --min-runs 10 \
  --parameter-list data_file "$LARGE_SIZES" \
  --export-json "$RESULTS_ROOT/raw/movingpandas_large_baseline.json" \
  --command-name "{data_file}" \
  "timeout 300 $MP_VENV baseline_pandas.py --data {data_file}"

echo "=== movingpandas (large) full ==="
hyperfine \
  --runs 2 \
  --parameter-list data_file "$LARGE_SIZES" \
  --export-json "$RESULTS_ROOT/raw/movingpandas_large_full.json" \
  --command-name "{data_file}" \
  "timeout 900 $MP_VENV compute_movingpandas.py --data {data_file}"

# MoveTK: compiled binaries, default tier, all 5 sizes. Skipped gracefully
# if the binaries aren't built yet (e.g. movetk/movetk_cpp's toolchain is
# still bootstrapping on this host) -- run this section standalone later via
# scripts/run_jump_lengths_movetk_only.sh once they exist, rather than
# re-paying the whole Python-library sweep's time cost a second time.
MOVETK_BASELINE="$REPO_ROOT/movetk/build/examples/jump_lengths_baseline"
MOVETK_BENCH="$REPO_ROOT/movetk/build/examples/jump_lengths_bench"
if [ -x "$MOVETK_BASELINE" ] && [ -x "$MOVETK_BENCH" ]; then
  echo "=== movetk (all) baseline ==="
  hyperfine \
    --warmup 1 --min-runs 10 \
    --parameter-list data_file "$ALL_SIZES" \
    --export-json "$RESULTS_ROOT/raw/movetk_all_baseline.json" \
    --command-name "{data_file}" \
    "timeout 300 $MOVETK_BASELINE {data_file}"

  echo "=== movetk (all) full ==="
  hyperfine \
    --warmup 1 --min-runs 10 \
    --parameter-list data_file "$ALL_SIZES" \
    --export-json "$RESULTS_ROOT/raw/movetk_all_full.json" \
    --command-name "{data_file}" \
    "timeout 300 $MOVETK_BENCH {data_file}"
else
  echo "=== movetk: binaries not built yet, skipping (see movetk_cpp/build.sh) ==="
fi

echo ""
echo "Done. Results in $RESULTS_ROOT/raw/*.json"
