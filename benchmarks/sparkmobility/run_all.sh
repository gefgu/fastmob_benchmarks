#!/usr/bin/env bash
# One blocking, strictly sequential driver for the whole fastmob-vs-sparkmobility campaign
# (see CLAUDE.md: never run more than one fastmob benchmark process at a time, and Spark
# local[40] is multi-threaded too, so nothing else may run alongside it).
set -euo pipefail
cd "$(dirname "$0")/../.."
if pgrep -f "run_table_benchmarks.py" | grep -qv "^$$\$"; then
  echo "another run_table_benchmarks.py process is active; refusing to start" >&2
  pgrep -af "run_table_benchmarks.py" >&2
  exit 1
fi
PY="${FASTMOB_PYTHON:-$(bash "$(git rev-parse --show-toplevel)/scripts/fastmob_python.sh")}"
exec "$PY" benchmarks/sparkmobility/run_table_benchmarks.py "$@"
