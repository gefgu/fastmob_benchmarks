#!/usr/bin/env bash
# Create the root environment (.venv) from the committed uv.lock.
#
# fastmob comes from PyPI at the exact version pinned in pyproject.toml/uv.lock.
# Comparison libraries use their own environments:
#   bash scripts/setup_benchmark_env.sh --list
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

GROUPS_ARGS=()
while [ "$#" -gt 0 ]; do
    case "$1" in
        --test) GROUPS_ARGS+=(--group test) ;;
        --dev) GROUPS_ARGS+=(--group dev) ;;
        -h | --help)
            echo "Usage: bash scripts/setup_env.sh [--test] [--dev]"
            echo "  --test  also install the 'test' dependency group (pytest, h3, ...)"
            echo "  --dev   also install the 'dev' dependency group (pytest, ruff, shellcheck)"
            exit 0
            ;;
        *)
            echo "ERROR: unknown argument: $1" >&2
            echo "Usage: bash scripts/setup_env.sh [--test] [--dev]" >&2
            exit 2
            ;;
    esac
    shift
done

echo "==> Syncing .venv from uv.lock ..."
UV_PROJECT_ENVIRONMENT=.venv uv sync --frozen ${GROUPS_ARGS[@]+"${GROUPS_ARGS[@]}"}
echo "Done. Interpreter: ${REPO_ROOT}/.venv/bin/python"
