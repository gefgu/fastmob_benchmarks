#!/usr/bin/env bash
# Print the interpreter the benchmarks use for fastmob: $FASTMOB_PYTHON if set,
# otherwise <repo>/.venv/bin/python. Exits 1 with a hint if it does not exist.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${FASTMOB_PYTHON:-$ROOT/.venv/bin/python}"
if [ ! -x "$PY" ]; then
    echo "ERROR: fastmob interpreter not found: $PY" >&2
    echo "Run 'bash scripts/setup_env.sh' or set FASTMOB_PYTHON to a python with fastmob installed." >&2
    exit 1
fi
echo "$PY"
