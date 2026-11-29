#!/usr/bin/env bash
# Print the interpreter the benchmarks use for fastmob (see benchmarks/_common/env.py):
# $FASTMOB_PYTHON, $FASTMOB_VENV, $FASTMOB_BENCH_VENV, <repo>/.venv, then (with a warning) the
# legacy sibling ../fastmob/.venv. Prints nothing and exits 1 if none exists.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHONPATH="$ROOT" python3 - <<'PY'
import sys
from benchmarks._common.env import resolve_python
p = resolve_python("fastmob")
if p is None:
    sys.exit(1)
print(p)
PY
