#!/usr/bin/env bash
# Full next_location sweep: HuMobi vs. fastmob (pandas + polars), at order=2
# (HuMobi's own predictors.wrapper.markov_wrapper default state_size), across
# two dataset families:
#   - Brightkite, tiered by user count (see prepare_data.py): n500..full,
#     topping out at Brightkite's entire ~4.75M-row dataset.
#   - YJMob100K, tiered by row count (see prepare_yjmob_data.py) to reach the
#     same 100k/1M/10M/100M/full row-count ladder ../social_recast
#     and ../mobility_laws already use at that scale -- Brightkite alone can't
#     reach 100M rows.
# Plus a secondary order=1/2/3 sweep at the Brightkite n8000 tier to show
# order-scaling on both sides. See README.md for the full methodology.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 1

FASTMOB_PYTHON="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
REPO_ROOT="$(cd ../.. && pwd)"

if ! python3 "$REPO_ROOT/benchmarks/_common/campaign_lock.py" --check; then
    exec python3 "$REPO_ROOT/benchmarks/_common/campaign_lock.py" -- bash "$REPO_ROOT/benchmarks/next_location/run_suite.sh" "$@"
fi
HUMOBI_PYTHON="${HUMOBI_PYTHON:-$REPO_ROOT/.venvs/humobi/bin/python}"
DATA_DIR="${FASTMOB_BENCH_DATA:-$REPO_ROOT/data}"

HUMOBI_TIMEOUT=1800
FASTMOB_TIMEOUT=600
# YJMob's 100M/full tiers are multi-GB CSVs -- generous timeouts for
# read_csv/read_csv I/O alone, on top of compute.
HUMOBI_TIMEOUT_LARGE=3600
FASTMOB_TIMEOUT_LARGE=1800

run() {
    echo "=== $* ==="
    timeout "${1}" "${@:2}"
    status=$?
    if [ "$status" -ne 0 ]; then
        echo "!!! command exited with status $status (continuing sweep)"
    fi
    echo
}

# Primary sweep 1/2: order=2, all 5 Brightkite user-count tiers.
for tier in n500 n2000 n2757_1M n8000 n20000 full; do
    run "$HUMOBI_TIMEOUT" "$HUMOBI_PYTHON" compute_humobi.py \
        --data "$DATA_DIR/brightkite_users_${tier}.csv" --label "$tier" --order 2 --iterations 3
    for backend in pandas polars; do
        run "$FASTMOB_TIMEOUT" "$FASTMOB_PYTHON" compute_fastmob.py \
            --data "$DATA_DIR/brightkite_users_${tier}.csv" --label "$tier" --order 2 --backend "$backend" --iterations 3
    done
done

# Primary sweep 2/2: order=2, all 5 YJMob100K row-count tiers (100k..100M..full).
for tier in yjmob100k yjmob1M yjmob10M yjmob100M yjmobfull; do
    run "$HUMOBI_TIMEOUT_LARGE" "$HUMOBI_PYTHON" compute_humobi.py \
        --data "$DATA_DIR/brightkite_users_${tier}.csv" --label "$tier" --order 2 --iterations 3
    for backend in pandas polars; do
        run "$FASTMOB_TIMEOUT_LARGE" "$FASTMOB_PYTHON" compute_fastmob.py \
            --data "$DATA_DIR/brightkite_users_${tier}.csv" --label "$tier" --order 2 --backend "$backend" --iterations 3
    done
done

# Secondary sweep: order 1/2/3 at the Brightkite n8000 tier only (order=2 already covered above).
for order in 1 3; do
    run "$HUMOBI_TIMEOUT" "$HUMOBI_PYTHON" compute_humobi.py \
        --data "$DATA_DIR/brightkite_users_n8000.csv" --label n8000 --order "$order" --iterations 3
    for backend in pandas polars; do
        run "$FASTMOB_TIMEOUT" "$FASTMOB_PYTHON" compute_fastmob.py \
            --data "$DATA_DIR/brightkite_users_n8000.csv" --label n8000 --order "$order" --backend "$backend" --iterations 3
    done
done

echo "Sweep complete. Run analyze_results.py to generate results/{csv,md,tex}."
