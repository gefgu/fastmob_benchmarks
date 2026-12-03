#!/usr/bin/env bash
# Full trajectory_hierarchy sweep: trackintel vs. fastmob (pandas + polars), all 4 GeoLife
# user-count tiers. See README.md for the full methodology.
#
# Tier-capping policy for trackintel, decided from real pre-sweep timed trials (not a guess --
# see README.md's "Timing method" note and the trial log this was derived from):
#   - n5  (1.46M rows): ~36.5s per full-pipeline run  -> iterations=3 is cheap (~2.5 min total)
#   - n20 (5.00M rows): ~127s per full-pipeline run    -> iterations=3 still reasonable (~8.5 min)
#   - n60 (11.6M rows) / full (24.9M rows): scaling from n5->n20 is roughly linear in row
#     count, projecting to ~5-11 min per single run at these tiers. iterations=3 (4 total runs
#     incl. warmup) would run 20-45 min *per tier* -- capped to iterations=1 (2 runs incl.
#     warmup) here to keep total sweep time bounded, keeping the total sweep time bounded.
#
# fastmob is dramatically faster at every tier tested (the full 24.9M-row tier took ~59s for
# a single pandas-backend run, vs. trackintel's ~127s for a *20-user, 5M-row* tier) so it always
# runs the full iterations=3 at every tier/backend -- total fastmob time is well under 10 min.
#
# generate_tours is independently try/except-wrapped in both compute_*.py scripts, so a
# per-stage failure (see README's trackintel generate_tours AssertionError finding) does not
# abort the whole sweep -- it's recorded as status="error" for that stage/tier and the sweep
# continues.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
REPO_ROOT="$(cd ../.. && pwd)"

if ! python3 "$REPO_ROOT/benchmarks/_common/campaign_lock.py" --check; then
    exec python3 "$REPO_ROOT/benchmarks/_common/campaign_lock.py" -- bash "$REPO_ROOT/benchmarks/trajectory_hierarchy/run_suite.sh" "$@"
fi
TRACKINTEL_PYTHON="${TRACKINTEL_PYTHON:-$REPO_ROOT/.venvs/trackintel/bin/python}"
DATA_DIR="${FASTMOB_BENCH_DATA:-$REPO_ROOT/data}"
# RESULTS_ROOT picks the output directory (default: this suite's results/raw/). Passed straight through to
# compute_trackintel.py/compute_fastmob.py's own --output-dir.
RESULTS_ROOT="${RESULTS_ROOT:-results}"
OUTPUT_DIR="$RESULTS_ROOT/raw"
mkdir -p "$OUTPUT_DIR"

TRACKINTEL_TIMEOUT=1800
FASTMOB_TIMEOUT=300

run() {
    echo "=== $* ==="
    timeout "${1}" "${@:2}"
    status=$?
    if [ "$status" -ne 0 ]; then
        echo "!!! command exited with status $status (continuing sweep)"
    fi
    echo
}

for tier in n5 n20; do
    run "$TRACKINTEL_TIMEOUT" "$TRACKINTEL_PYTHON" compute_trackintel.py \
        --data "$DATA_DIR/geolife_sorted_${tier}.csv" --label "$tier" --iterations 3 --output-dir "$OUTPUT_DIR"
done
for tier in n60 full; do
    run "$TRACKINTEL_TIMEOUT" "$TRACKINTEL_PYTHON" compute_trackintel.py \
        --data "$DATA_DIR/geolife_sorted_${tier}.csv" --label "$tier" --iterations 1 --output-dir "$OUTPUT_DIR"
done

for tier in n5 n20 n60 full; do
    for backend in pandas polars; do
        run "$FASTMOB_TIMEOUT" "$FASTMOB_PYTHON" compute_fastmob.py \
            --data "$DATA_DIR/geolife_sorted_${tier}.csv" --label "$tier" --backend "$backend" --iterations 3 --output-dir "$OUTPUT_DIR"
    done
done

echo "Sweep complete. Run analyze_results.py to generate results/{csv,md}."
