#!/usr/bin/env bash
# Run benchmark suites one after another through the repo's own runners.
#
# Replaces the old per-host driver scripts (i7 / Ryzen campaigns). Everything host-specific
# is resolved by the runners themselves (results go to benchmarks/<suite>/results/<host slug>/).
#
# Scheduling (METHODOLOGY.md section 6): fastmob work across every suite is ONE global
# sequential queue. This script runs exactly one runner at a time, never backgrounds anything,
# and never starts a concurrent skmob phase, so it is safe for final runs. Do not start other
# benchmarks (or another copy of this script) on the same host while it runs.
#
# Interpreters: fastmob via scripts/fastmob_python.sh ($FASTMOB_PYTHON or the root .venv); each
# runner finds the comparison libraries itself via benchmarks/_common/env.py
# ($<LIB>_PYTHON or .venvs/<lib>). Optional suites skip with a message when their toolchain or
# input is absent (YJMob100K parquet, Java 11, built MoveTK, Docker/R for network).
# Env: SOCIAL_RECAST_ROWS="100000 1000000 10000000" caps social_recast's row ladder.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

CORE_SUITES="preprocessing,measures"
ALL_SUITES="preprocessing,measures,mobility_laws,motifs,generative_models,privacy,evaluation,social_recast,network,next_location,trajectory_hierarchy,sparkmobility,movetk"
SUITES="$CORE_SUITES"
THREADS="default"
DRY_RUN=0

usage() {
    cat <<USAGE
Usage: scripts/run_campaign.sh [--suites LIST|all] [--threads default|1] [--dry-run] [--help]

  --suites LIST   comma-separated, run in the order given (default: $CORE_SUITES)
                  known: $ALL_SUITES
                  'all' = every known suite in that order
  --threads T     'default' or '1' (single-thread results directory, *_threads1);
                  passed to every table/recast runner and sparkmobility. NOT passed to the
                  MoveTK runners (single-threaded C++, no such flag) nor to next_location /
                  trajectory_hierarchy (their run_suite.sh has no thread switch)
  --dry-run       print the commands that would run, execute nothing
  --help          show this message

Indexed vs Presorted (METHODOLOGY): preprocessing runs '--order both'; measures runs twice
('--order raw', then '--order sorted'); privacy handles both orders internally. The other
runners have no order switch, so the campaign passes none. The order is printed per step.
next_location and trajectory_hierarchy run their own run_suite.sh (read their README first;
they need the humobi / trackintel environments and print their own skips).

Needs: scripts/fetch_data.sh (data), scripts/setup_env.sh (fastmob venv), and for comparison
libraries scripts/setup_benchmark_env.sh. mobility_laws, motifs and social_recast need the
YJMob100K parquet (see benchmarks/_common/datasets.py yjmob_path()); sparkmobility needs
benchmarks/environments/sparkmobility.README.md; movetk needs scripts/setup_movetk.sh and the
benchmarks/*/movetk_cpp/build.sh builds; network needs Docker + R + OSM extracts
(benchmarks/network/README.md). Logs go to logs/campaign_<timestamp>/ (git-ignored).
USAGE
}

while [ $# -gt 0 ]; do
    case "$1" in
        --suites) SUITES="${2:?--suites needs a value}"; shift 2 ;;
        --threads) THREADS="${2:?--threads needs a value}"; shift 2 ;;
        --dry-run) DRY_RUN=1; shift ;;
        -h|--help) usage; exit 0 ;;
        *) echo "unknown option: $1" >&2; usage >&2; exit 2 ;;
    esac
done

case "$THREADS" in
    default|1) ;;
    *) echo "--threads must be 'default' or '1'" >&2; exit 2 ;;
esac
if [ "$SUITES" = "all" ]; then
    SUITES="$ALL_SUITES"
fi

if [ "$DRY_RUN" -eq 1 ]; then
    PY="${FASTMOB_PYTHON:-$ROOT/.venv/bin/python}"
else
    PY="$(bash "$ROOT/scripts/fastmob_python.sh")"
fi

LOG_DIR="$ROOT/logs/campaign_$(date +%Y%m%d_%H%M%S)"
FAILED=()
SKIPPED=()

run_step() {
    local name="$1"
    shift
    echo
    echo "################################################################"
    echo "# $name  ($(date -Is))"
    echo "# $*"
    echo "################################################################"
    if [ "$DRY_RUN" -eq 1 ]; then
        echo "+ $*"
        return 0
    fi
    mkdir -p "$LOG_DIR"
    if ! "$@" 2>&1 | tee -a "$LOG_DIR/$name.log"; then
        echo "FAILED: $name (see $LOG_DIR/$name.log)" >&2
        FAILED+=("$name")
    fi
}

skip_step() {
    echo
    echo "# SKIP $1: $2"
    SKIPPED+=("$1")
}

yjmob_file() {
    PYTHONPATH="$ROOT" "$PY" -c 'from benchmarks._common import datasets; print(datasets.yjmob_path())' 2>/dev/null \
        || echo "${FASTMOB_YJMOB_DATA_PATH:-$ROOT/data/raw/yjmob_wgs84_simple.parquet}"
}

need_yjmob() {
    local suite="$1" path
    path="$(yjmob_file)"
    if [ ! -f "$path" ] && [ "$DRY_RUN" -eq 0 ]; then
        skip_step "$suite" "YJMob100K parquet not found at $path (set FASTMOB_YJMOB_DATA_PATH)"
        return 1
    fi
    export FASTMOB_YJMOB_DATA_PATH="$path"
    return 0
}

run_table_suite() {
    local suite="$1"
    shift
    run_step "$suite" "$PY" "benchmarks/$suite/run_table_benchmarks.py" --threads "$THREADS" "$@"
}

# Every listed file must exist (skipped in --dry-run so the commands still print).
require_files() {
    local suite="$1"
    shift
    local missing=()
    for f in "$@"; do
        [ -e "$f" ] || missing+=("$f")
    done
    if [ "${#missing[@]}" -gt 0 ] && [ "$DRY_RUN" -eq 0 ]; then
        skip_step "$suite" "missing: ${missing[*]}"
        return 1
    fi
    return 0
}

network_ready() {
    local missing=() osm_dir="$ROOT/benchmarks/network/cache/osm"
    command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1 || missing+=("Docker (daemon reachable)")
    [ -x "$ROOT/stplanr/.conda-env/bin/Rscript" ] || missing+=("Rscript at stplanr/.conda-env/bin/Rscript")
    for tier in 1km2 25km2 225km2; do
        [ -f "$osm_dir/bbox_$tier.osm.pbf" ] || missing+=("cache/osm/bbox_$tier.osm.pbf")
    done
    if [ "${#missing[@]}" -gt 0 ] && [ "$DRY_RUN" -eq 0 ]; then
        skip_step network "optional extras absent: ${missing[*]} (see benchmarks/network/README.md; run it directly to get the fastmob/transbigdata rows)"
        return 1
    fi
    return 0
}

IFS=',' read -r -a SUITE_LIST <<<"$SUITES"
for suite in "${SUITE_LIST[@]}"; do
    case "$suite" in
        preprocessing)
            echo "# order: both (Indexed + Presorted)"
            run_table_suite preprocessing --order both
            ;;
        measures)
            echo "# order: raw (Indexed), then sorted (Presorted)"
            run_step measures_raw "$PY" benchmarks/measures/run_table_benchmarks.py --threads "$THREADS" --order raw
            run_step measures_sorted "$PY" benchmarks/measures/run_table_benchmarks.py --threads "$THREADS" --order sorted
            ;;
        generative_models|privacy)
            run_table_suite "$suite"
            ;;
        mobility_laws|motifs)
            if need_yjmob "$suite"; then
                run_table_suite "$suite"
            fi
            ;;
        evaluation)
            run_table_suite evaluation
            ;;
        social_recast)
            if need_yjmob "$suite"; then
                # The default row ladder includes a 100M tier whose per-day event-graph construction grew
                # without bound and OOM'd an 89 GB host; cap it with e.g. SOCIAL_RECAST_ROWS="100000 1000000 10000000".
                ROW_ARGS=()
                if [ -n "${SOCIAL_RECAST_ROWS:-}" ]; then
                    read -r -a ROWS <<<"$SOCIAL_RECAST_ROWS"
                    ROW_ARGS=(--rows "${ROWS[@]}")
                fi
                run_step social_recast "$PY" benchmarks/social_recast/run_recast_benchmark.py \
                    --data-path "$FASTMOB_YJMOB_DATA_PATH" --threads "$THREADS" "${ROW_ARGS[@]}"
            fi
            ;;
        network)
            if network_ready; then
                run_table_suite network
            fi
            ;;
        next_location|trajectory_hierarchy)
            run_step "$suite" env FASTMOB_PYTHON="$PY" bash "benchmarks/$suite/run_suite.sh"
            ;;
        sparkmobility)
            D="${FASTMOB_BENCH_DATA:-$ROOT/data}"
            if require_files sparkmobility "$D/geolife_sparkmobility_sorted.parquet" "$D/geolife_sparkmobility_unsorted.parquet"; then
                run_step sparkmobility bash benchmarks/sparkmobility/run_all.sh --threads "$THREADS"
            else
                echo "# hint: run scripts/fetch_data.sh --full, then benchmarks/sparkmobility/prepare_geolife.py"
            fi
            ;;
        movetk)
            for sub in outliers simplify preprocessing jump_lengths; do
                case "$sub" in
                    outliers) drivers=(outliers_greedy outliers_smart_greedy outliers_zheng outliers_baseline) ;;
                    simplify) drivers=(simplify_chan_chin simplify_imai_iri simplify_douglas_peucker simplify_baseline) ;;
                    preprocessing) drivers=(distance_baseline distance_frechet distance_hausdorff) ;;
                    *) drivers=(jump_lengths_baseline jump_lengths_bench) ;;
                esac
                bins=()
                for d in "${drivers[@]}"; do bins+=("$ROOT/movetk/build/examples/$d"); done
                if require_files "movetk_$sub" "${bins[@]}"; then
                    run_step "movetk_$sub" "$PY" "benchmarks/$sub/movetk_cpp/run_benchmarks.py"
                else
                    echo "# hint: scripts/setup_movetk.sh, then benchmarks/$sub/movetk_cpp/build.sh"
                fi
            done
            ;;
        *)
            echo "unknown suite: $suite (known: $ALL_SUITES)" >&2
            exit 2
            ;;
    esac
done

echo
if [ "$DRY_RUN" -eq 1 ]; then
    echo "Dry run: nothing was executed."
    exit 0
fi
echo "Campaign finished. Skipped: ${SKIPPED[*]:-none}. Failed: ${FAILED[*]:-none}."
if [ "${#FAILED[@]}" -gt 0 ]; then
    exit 1
fi
