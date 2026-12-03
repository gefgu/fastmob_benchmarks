#!/usr/bin/env bash
# One entry point for reproducing the benchmarks. See METHODOLOGY.md.
#
#   scripts/reproduce.sh setup [--all]            create the fastmob venv (+ skmob env, or every comparison env)
#   scripts/reproduce.sh data [--quick|--full]    download and derive the datasets (scripts/fetch_data.sh)
#   scripts/reproduce.sh quick [--synthetic] [--out DIR]
#                                                 minutes-long end-to-end smoke run (NOT paper results)
#   scripts/reproduce.sh tables [suites...]       full campaign, hours (scripts/run_campaign.sh)
#   scripts/reproduce.sh figures                  plots from existing results (benchmarks/plot_benchmarks.py)
#   scripts/reproduce.sh test                     unit tests (no benchmark runs)
#   scripts/reproduce.sh help | <command> --help
#
# Works from any directory; every path is resolved from the repository root.
set -euo pipefail

CALLER_PWD="$PWD"  # relative --out paths are resolved against the caller's directory, not the repo root
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

die() { echo "ERROR: $*" >&2; exit 2; }

usage_main() {
    cat <<'EOF'
Usage: scripts/reproduce.sh <command> [options]

Commands:
  setup [--all]                  Create .venv (locked, with test deps) and the skmob comparison env
                                 (--all: every comparison library with a pinned environment).
  data [--quick|--full]          Download + verify + derive datasets into data/ (default --quick:
                                 Brightkite only; --full adds GeoLife, ~25M rows, several GB of RAM).
  quick [--synthetic] [--out DIR]
                                 End-to-end smoke run in minutes: preprocessing (Indexed + Presorted),
                                 measures (raw + sorted), then tables and figures under DIR
                                 (default results/quick/). Uses data/brightkite_sorted_1M.csv, or
                                 deterministic synthetic data with --synthetic (no download needed).
                                 The numbers are a smoke run, not paper results.
  tables [suites...]             FULL campaign through scripts/run_campaign.sh. This is the multi-hour
                                 path (needs `data --full` and `setup --all`); default suites:
                                 preprocessing measures.
  export [DIR...] [--out DIR]    Flatten checkpoints into CSVs + RESULTS.md + SVG charts (default: every
                                 benchmarks/*/results -> published/). Reads result JSON only.
  figures                        Plot existing results: plot_benchmarks.py --suite all --metric both.
  test                           pytest -m "not slow" benchmarks tests.
  help                           This message. `<command> --help` shows per-command help.
EOF
}

usage_setup() {
    cat <<'EOF'
Usage: scripts/reproduce.sh setup [--all]

Runs scripts/setup_env.sh --test (creates .venv from uv.lock with the test group), then
scripts/setup_benchmark_env.sh --quick (only the skmob comparison environment, .venvs/skmob),
or with --all every comparison library that has a pinned environment (slow, large).
EOF
}

usage_data() {
    cat <<'EOF'
Usage: scripts/reproduce.sh data [--quick|--full] [extra fetch_data.sh options]

Forwards to scripts/fetch_data.sh (see its --help): downloads the official sources, verifies their
sha256 and derives the benchmark inputs into data/ (or $FASTMOB_BENCH_DATA).
  --quick  Brightkite only (default, ~60 MB download).
  --full   Brightkite + GeoLife + user tiers (~313 MB download, several GB of RAM while building).
EOF
}

usage_quick() {
    cat <<'EOF'
Usage: scripts/reproduce.sh quick [--synthetic] [--out DIR]

End-to-end smoke path, run sequentially through the fastmob interpreter
(scripts/fastmob_python.sh: $FASTMOB_PYTHON or .venv):
  1. preprocessing: filter, compress, stay_locations; --order both (Indexed + Presorted), 3 iterations
  2. measures: a few individual and collective measures, --order raw, then --order sorted
  3. benchmarks/plot_benchmarks.py on the produced results
Comparison libraries (skmob, movingpandas, ptrail) are included for every .venvs/<lib> that exists
(or $<LIB>_PYTHON); fastmob alone otherwise.

  --synthetic  Generate deterministic synthetic data (tests/synthetic.py) in a temp dir and use it
               as $FASTMOB_BENCH_DATA. Needs no download; this is what CI runs.
  --out DIR    Output directory (default: results/quick/ under the repo root).

Without --synthetic the real data/brightkite_sorted_1M.csv (and, for the Indexed order, a seeded
shuffle of its head) is used; create it with `scripts/reproduce.sh data --quick`.
Output: DIR/{preprocessing,measures}/ (JSON, checkpoints, tables/*.tex|*.csv) and DIR/figures/*.pdf.
These numbers are a smoke run, not paper results.
EOF
}

usage_tables() {
    cat <<'EOF'
Usage: scripts/reproduce.sh tables [suites...]

FULL, multi-hour path: runs scripts/run_campaign.sh --suites <comma list> (default: preprocessing
measures), writing to benchmarks/<suite>/results/<host slug>/. Needs `data --full` and
`setup --all`; run with nothing else on the machine and the CPU governor on 'performance'
(METHODOLOGY.md section 6). For a minutes-long check use `quick` instead.
Suites: see `scripts/run_campaign.sh --help`.
EOF
}

usage_figures() {
    cat <<'EOF'
Usage: scripts/reproduce.sh figures [plot_benchmarks.py options]

Runs benchmarks/plot_benchmarks.py --suite all --metric both over the results found under
benchmarks/<suite>/results/. Suites without results are skipped with a message (no crash).
For the quick run, figures are already written to results/quick/figures/.
EOF
}

usage_test() {
    cat <<'EOF'
Usage: scripts/reproduce.sh test [pytest options]

pytest -q -m "not slow" benchmarks tests through the fastmob interpreter. Runs no benchmarks.
EOF
}

wants_help() { for a in "$@"; do case "$a" in -h|--help) return 0 ;; esac; done; return 1; }

cmd_setup() {
    local all=0
    while [ $# -gt 0 ]; do
        case "$1" in
            --all) all=1 ;;
            -h|--help) usage_setup; return 0 ;;
            *) usage_setup >&2; die "setup: unknown argument: $1" ;;
        esac
        shift
    done
    bash scripts/setup_env.sh --test
    if [ "$all" -eq 1 ]; then
        bash scripts/setup_benchmark_env.sh --all
    else
        bash scripts/setup_benchmark_env.sh --quick
    fi
}

cmd_data() {
    wants_help "$@" && { usage_data; return 0; }
    local args=("$@")
    [ ${#args[@]} -eq 0 ] && args=(--quick)
    bash scripts/fetch_data.sh "${args[@]}"
}

# Library env present? ($<LIB>_PYTHON wins, as in benchmarks/_common/env.py; else .venvs/<lib>)
have_lib_env() {
    local lib="$1" var
    var="$(printf '%s' "$lib" | tr '[:lower:]' '[:upper:]')_PYTHON"
    if [ -n "${!var:-}" ] && [ -x "${!var}" ]; then return 0; fi
    [ -x "$ROOT/.venvs/$lib/bin/python" ]
}

cmd_quick() {
    local synthetic=0 out="$ROOT/results/quick"
    while [ $# -gt 0 ]; do
        case "$1" in
            --synthetic) synthetic=1 ;;
            --out) [ $# -ge 2 ] || die "--out needs a value"; out="$2"; shift ;;
            --out=*) out="${1#*=}" ;;
            -h|--help) usage_quick; return 0 ;;
            *) usage_quick >&2; die "quick: unknown argument: $1" ;;
        esac
        shift
    done
    case "$out" in /*) ;; *) out="$CALLER_PWD/$out" ;; esac
    mkdir -p "$(dirname "$out")" || die "cannot create the parent of --out: $out"
    out="$(cd "$(dirname "$out")" && pwd)/$(basename "$out")"
    case "$ROOT/" in "$out"/*) die "--out must not be the repository root or one of its parents: $out" ;; esac
    [ "$out" != "/" ] || die "--out must not be /"

    local PY
    PY="$(bash scripts/fastmob_python.sh)"

    local sizes size data_path tmp src
    tmp="$(mktemp -d)"
    # shellcheck disable=SC2064
    trap "rm -rf $(printf '%q' "$tmp")" EXIT
    if [ "$synthetic" -eq 1 ]; then
        PYTHONPATH="$ROOT" "$PY" - "$tmp" <<'PYEOF'
import sys
from pathlib import Path

from tests.synthetic import write_fixture_set

write_fixture_set(Path(sys.argv[1]))
PYEOF
        export FASTMOB_BENCH_DATA="$tmp"
        sizes="50 100"        # strictly below the synthetic file's row count: Indexed = seeded shuffle of the head
        size=100
    else
        src="${FASTMOB_BENCH_DATA:-$ROOT/data}/brightkite_sorted_1M.csv"
        [ -f "$src" ] || die "$src not found; run 'scripts/reproduce.sh data --quick' first (or use --synthetic)"
        ln -s "$src" "$tmp/brightkite_sorted_1M.csv"
        export FASTMOB_BENCH_DATA="$tmp"  # checksum caches etc. go to the temp dir, never into data/
        sizes="10000 100000"  # strictly below 1M rows: Indexed = seeded shuffle of the head
        size=100000
    fi
    data_path="$tmp/brightkite_sorted_1M.csv"
    # The preprocessing runner also wants the unsorted counterpart on disk for Indexed. Derive it with the
    # repository's shuffle rule (sample(frac=1.0, random_state=42)) into the temp dir, never into data/.
    "$PY" - "$data_path" <<'PYEOF'
import sys
from pathlib import Path

import pandas as pd

sorted_path = Path(sys.argv[1])
target = sorted_path.with_name(sorted_path.name.replace("_sorted_", "_unsorted_", 1))
if not target.exists():
    pd.read_csv(sorted_path).sample(frac=1.0, random_state=42).to_csv(target, index=False)
PYEOF

    local prep_libs=(fastmob) meas_libs=(fastmob) lib
    for lib in skmob movingpandas ptrail; do
        have_lib_env "$lib" && prep_libs+=("$lib")
    done
    for lib in skmob humobi movingpandas ptrail trackintel tracktable transbigdata pymove; do
        have_lib_env "$lib" && meas_libs+=("$lib")
    done

    echo "== quick run: data=$data_path out=$out libraries(preprocessing)=${prep_libs[*]} libraries(measures)=${meas_libs[*]}"
    # Only the directories this command writes are replaced; anything else in --out is left alone.
    rm -rf "$out/preprocessing" "$out/measures" "$out/figures" "$out/published"
    mkdir -p "$out"

    echo "== [1/3] preprocessing (Indexed + Presorted)"
    # shellcheck disable=SC2086  # $sizes is a deliberate word list
    "$PY" benchmarks/preprocessing/run_table_benchmarks.py \
        --data-path "$data_path" --sizes $sizes --order both --iterations 3 \
        --operations filter compress stay_locations \
        --case-libraries "${prep_libs[@]}" \
        --output-dir "$out/preprocessing"

    echo "== [2/3] measures (Indexed = raw, then Presorted = sorted)"
    local order
    for order in raw sorted; do
        "$PY" benchmarks/measures/run_table_benchmarks.py \
            --data-path "$data_path" --size "$size" --order "$order" --iterations 3 \
            --names jump_lengths radius_of_gyration number_of_locations random_entropy visits_per_location \
            --case-libraries "${meas_libs[@]}" \
            --output-dir "$out/measures"
    done

    echo "== [3/3] figures"
    local suite
    for suite in preprocessing measures; do
        "$PY" benchmarks/plot_benchmarks.py --suite "$suite" --metric both \
            --results-root "$out/$suite" --output-dir "$out/figures"
    done

    if [ ${#meas_libs[@]} -eq 1 ]; then
        echo "(measures figures compare libraries; none drawn because no comparison env exists. Run 'scripts/reproduce.sh setup' for skmob.)"
    fi
    "$PY" scripts/export_results.py "$out/preprocessing" "$out/measures" --out "$out/published" || echo "(CSV export failed)" >&2
    # A smoke run that measured nothing must not pass: every fastmob checkpoint has to be status "ok".
    "$PY" - "$out" <<'PYEOF'
import json, pathlib, sys

bad = []
n = 0
for path in pathlib.Path(sys.argv[1]).glob("*/checkpoints/**/*.json"):
    result = json.loads(path.read_text())
    if result.get("library", "fastmob") == "fastmob":
        n += 1
        if result.get("status") != "ok":
            bad.append(f"{path.name}: {result.get('status')} {result.get('reason') or ''}".strip())
if n == 0 or bad:
    print(f"ERROR: quick run produced {n} fastmob checkpoints, {len(bad)} not ok", file=sys.stderr)
    print("\n".join(bad[:10]), file=sys.stderr)
    sys.exit(1)
print(f"== check: {n} fastmob checkpoints, all ok")
PYEOF
    echo
    echo "== produced files"
    find "$out" \( -name checkpoints -o -name tables_partial \) -prune -o -type f \( -name '*.tex' -o -name '*.csv' -o -name '*.pdf' \) -print | sort
    echo
    echo "NOTE: this was a smoke run on $([ "$synthetic" -eq 1 ] && echo 'synthetic data' || echo 'a 1M-row Brightkite prefix') with few iterations; the numbers are NOT paper results."
}

cmd_tables() {
    wants_help "$@" && { usage_tables; return 0; }
    local suites=() passthrough=() arg list gov
    for arg in "$@"; do
        case "$arg" in
            --*|-*) passthrough+=("$arg") ;;   # e.g. --threads 1 / --dry-run are forwarded to run_campaign.sh
            *) if [ ${#passthrough[@]} -gt 0 ] && [ "${passthrough[-1]}" = "--threads" ]; then passthrough+=("$arg"); else suites+=("$arg"); fi ;;
        esac
    done
    [ ${#suites[@]} -eq 0 ] && suites=(preprocessing measures)
    list="$(IFS=,; echo "${suites[*]}")"
    gov="$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || echo unknown)"
    [ "$gov" = "performance" ] || echo "WARNING: CPU governor is '$gov', not 'performance' (results are recorded with it)." >&2
    echo "Full campaign (multi-hour): suites=$list" >&2
    bash scripts/run_campaign.sh --suites "$list" ${passthrough[@]+"${passthrough[@]}"}
    echo "Exporting CSVs and RESULTS.md to published/ ..." >&2
    cmd_export || echo "export failed (the checkpoints are intact; rerun: scripts/reproduce.sh export)" >&2
}

cmd_export() {
    wants_help "$@" && { python3 scripts/export_results.py --help; return 0; }
    local PY roots=()
    PY="$(bash scripts/fastmob_python.sh)"
    if [ $# -eq 0 ] || [ "${1:0:1}" = "-" ]; then
        if [ -d results/runs ]; then
            roots+=(results)
        else
            for d in benchmarks/*/results; do [ -d "$d" ] && roots+=("$d"); done
        fi
        [ ${#roots[@]} -gt 0 ] || die "no campaign or legacy result directories found"
    fi
    "$PY" scripts/export_results.py ${roots[@]+"${roots[@]}"} "$@"
}

cmd_figures() {
    wants_help "$@" && { usage_figures; return 0; }
    local PY
    PY="$(bash scripts/fastmob_python.sh)"
    "$PY" benchmarks/plot_benchmarks.py --suite all --metric both "$@"
}

cmd_test() {
    wants_help "$@" && { usage_test; return 0; }
    local PY
    PY="$(bash scripts/fastmob_python.sh)"
    "$PY" -m pytest -q -m "not slow" benchmarks tests "$@"
}

cmd="${1:-help}"
[ $# -gt 0 ] && shift
case "$cmd" in
    setup) cmd_setup "$@" ;;
    data) cmd_data "$@" ;;
    quick) cmd_quick "$@" ;;
    tables) cmd_tables "$@" ;;
    export) cmd_export "$@" ;;
    figures) cmd_figures "$@" ;;
    test) cmd_test "$@" ;;
    help|-h|--help) usage_main ;;
    *) usage_main >&2; die "unknown command: $cmd" ;;
esac
