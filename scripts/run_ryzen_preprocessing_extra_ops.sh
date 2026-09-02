#!/usr/bin/env bash
# Fill in the 21 fastmob-only preprocessing/trajectory operations not yet
# covered on this Ryzen 9 9950X3D host (filter/compress/stay_locations/
# cluster were already done in raw/ and sorted/ -- this script never passes
# those operation names, so their existing checkpoints are untouched).
#
# Raw and sorted are deliberately two separate invocations, each with its
# own --data-path, never a single --order both call: run_table_benchmarks.py
# passes args.data_path unchanged to every case regardless of case.order (see
# concrete_orders()/build_cases()), so a combined call would silently read
# the same on-disk file for "raw" and "sorted" -- exactly the flag-only
# anti-pattern CLAUDE.md's Indexed-vs-Presorted section warns about. The
# existing raw/ and sorted/ checkpoints for filter/compress/stay_locations/
# cluster were produced this same two-invocation way (see their recorded
# data_path metadata), so this keeps the same convention.
#
# fastmob runs to completion (both orders) before any comparison-library
# case starts, per CLAUDE.md's "one fastmob process at a time, system-wide"
# rule -- nothing here backgrounds fastmob and comparison-library work
# concurrently. This only serializes against fastmob work on THIS host;
# it cannot see or coordinate with any fastmob process on another host.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
REPO_ROOT="$(pwd)"

OUT="benchmarks/preprocessing/results/py312_amd_ryzen_9_9950x3d_32c_geolife_full"
LOG_DIR="$REPO_ROOT/scripts/campaign_logs"
mkdir -p "$LOG_DIR"

OPS=(
    simplify_douglas_peucker simplify_top_down_time_ratio simplify_min_distance
    simplify_min_time_delta simplify_max_distance
    outlier_hampel outlier_greedy outlier_smart_greedy outlier_zheng
    segment_angle_change segment_observation_gap segment_speed segment_stop
    segment_value_change segment_temporal
    interpolate_linear smooth_kalman
    distance_dtw distance_frechet distance_hausdorff distance_lcss
)

section() {
    echo
    echo "################################################################"
    echo "# $1  ($(date -Is))"
    echo "################################################################"
}

# ---------------------------------------------------------------------------
# 1. fastmob, raw order -- genuinely unsorted on-disk data, no presorted hint.
# ---------------------------------------------------------------------------
section "1/4 fastmob raw"
python3 benchmarks/preprocessing/run_table_benchmarks.py \
    --order raw --data-path data/geolife_unsorted_full.csv \
    --case-libraries fastmob --case-backends pandas polars \
    --operations "${OPS[@]}" --sizes -1 \
    --output-dir "$OUT/raw" \
    2>&1 | tee "$LOG_DIR/preproc_extra_1_fastmob_raw.log"

# ---------------------------------------------------------------------------
# 2. fastmob, sorted order -- genuinely (user, time)-sorted on-disk data,
#    presorted hint passed where the op's fastmob call supports it.
# ---------------------------------------------------------------------------
section "2/4 fastmob sorted"
python3 benchmarks/preprocessing/run_table_benchmarks.py \
    --order sorted --data-path data/geolife_sorted_full.csv \
    --case-libraries fastmob --case-backends pandas polars \
    --operations "${OPS[@]}" --sizes -1 \
    --output-dir "$OUT/sorted" \
    2>&1 | tee "$LOG_DIR/preproc_extra_2_fastmob_sorted.log"

# ---------------------------------------------------------------------------
# 3. Comparison libraries, raw order. Only movingpandas/ptrail have any real
#    analogue among these 21 ops (see PREPROCESSING_METRICS specs -- none of
#    them declare a real skmob_module_path); build_cases() only emits a case
#    for the libraries an operation's spec actually declares, so passing the
#    full op list here is safe and simply no-ops for ops without an analogue
#    (outlier_greedy/smart_greedy/zheng, all 4 distance_* ops).
#
#    --case-timeout-seconds 10800 (3h), applied uniformly to every op for a
#    fair/consistent comparison: the 1800s default timed out twice on real
#    ops here, and Xeon's own Brightkite-4M-row column already shows
#    simplify_douglas_peucker timing out even at 32000s (~8.9h) -- some of
#    these 12 movingpandas ops are ~5-6h+ at GeoLife's full ~24.9M-row scale
#    by linear extrapolation from their 4M-row Xeon timings, i.e. genuinely
#    won't finish in any moderate budget. Per-op memory stayed flat while
#    running (not the social_recast-style unbounded-growth case), so a
#    bounded wall-clock cap is the right tool -- ops that don't finish
#    record a real status=timeout, which is itself a valid, informative
#    result (fastmob completes these in ~1s; movingpandas can't finish in
#    3 hours), not a gap to keep chasing with an ever-larger timeout.
# ---------------------------------------------------------------------------
section "3/4 comparison libraries raw (movingpandas + ptrail)"
python3 benchmarks/preprocessing/run_table_benchmarks.py \
    --order raw --data-path data/geolife_unsorted_full.csv \
    --case-libraries movingpandas ptrail \
    --operations "${OPS[@]}" --sizes -1 \
    --case-timeout-seconds 10800 \
    --output-dir "$OUT/raw" \
    2>&1 | tee "$LOG_DIR/preproc_extra_3_comparison_raw.log"

# ---------------------------------------------------------------------------
# 4. Comparison libraries, sorted order.
# ---------------------------------------------------------------------------
section "4/4 comparison libraries sorted (movingpandas + ptrail)"
python3 benchmarks/preprocessing/run_table_benchmarks.py \
    --order sorted --data-path data/geolife_sorted_full.csv \
    --case-libraries movingpandas ptrail \
    --operations "${OPS[@]}" --sizes -1 \
    --case-timeout-seconds 10800 \
    --output-dir "$OUT/sorted" \
    2>&1 | tee "$LOG_DIR/preproc_extra_4_comparison_sorted.log"

section "Driver finished"
