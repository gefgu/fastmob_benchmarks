#!/usr/bin/env bash
# Optional heavy extra: the fastmob-vs-sparkmobility GeoLife campaign.
#
# One blocking, strictly sequential driver (METHODOLOGY section 6: never run more than one
# fastmob benchmark process at a time, and Spark local[N] is multi-threaded too, so nothing
# else may run alongside it). run_table_benchmarks.py itself skips every sparkmobility case
# (status "skipped") when Java 11 or the sparkmobility interpreter is missing.
#
# Interpreters: fastmob via scripts/fastmob_python.sh ($FASTMOB_PYTHON or the root .venv);
# sparkmobility via $SPARKMOBILITY_PYTHON or .venvs/sparkmobility (see
# benchmarks/environments/sparkmobility.README.md). Inputs: scripts/fetch_data.sh --full, then
# benchmarks/sparkmobility/prepare_geolife.py. Extra arguments go to run_table_benchmarks.py.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

if pgrep -f "run_table_benchmarks.py" | grep -qv "^$$\$"; then
  echo "another run_table_benchmarks.py process is active; refusing to start" >&2
  pgrep -af "run_table_benchmarks.py" >&2
  exit 1
fi

PY="${FASTMOB_PYTHON:-$(bash "$ROOT/scripts/fastmob_python.sh")}"
export FASTMOB_PYTHON="$PY"

if [ -n "${SPARKMOBILITY_PYTHON:-}" ]; then
  [ -x "$SPARKMOBILITY_PYTHON" ] || echo "WARNING: SPARKMOBILITY_PYTHON=$SPARKMOBILITY_PYTHON is not executable; sparkmobility cases will be skipped" >&2
elif [ ! -x "$ROOT/.venvs/sparkmobility/bin/python" ]; then
  echo "NOTE: no sparkmobility interpreter (SPARKMOBILITY_PYTHON or .venvs/sparkmobility); sparkmobility cases will be skipped." >&2
fi

for f in data/geolife_sparkmobility_sorted.parquet data/geolife_sparkmobility_unsorted.parquet; do
  if [ ! -e "${FASTMOB_BENCH_DATA:-$ROOT/data}/$(basename "$f")" ]; then
    echo "ERROR: missing $(basename "$f"); run scripts/fetch_data.sh --full, then $PY benchmarks/sparkmobility/prepare_geolife.py" >&2
    exit 1
  fi
done

exec "$PY" benchmarks/sparkmobility/run_table_benchmarks.py "$@"
