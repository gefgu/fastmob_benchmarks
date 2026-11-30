#!/usr/bin/env bash
# Create isolated, exactly pinned environments for the comparison libraries.
#
# Each library has benchmarks/environments/<lib>.txt whose first line is
# "# python X.Y"; the environment is created at .venvs/<lib>.
# (fastmob itself is installed from the root uv.lock: bash scripts/setup_env.sh)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

ENV_DIR="benchmarks/environments"

usage() {
    cat <<'EOF'
Usage: bash scripts/setup_benchmark_env.sh [--quick] [--all] [--list] [--force] [lib ...]

  --quick   only skmob (smallest useful comparison environment)
  --all     every library that has a pinned requirements file
  --list    list the available libraries and their Python versions
  --force   recreate environments that already exist
  lib ...   one or more of the libraries shown by --list

Environments are created at .venvs/<lib>; existing ones are skipped unless --force.
EOF
}

available_libs() {
    local f
    for f in "$ENV_DIR"/*.txt; do
        [ -e "$f" ] || continue
        # Only files that start with "# python X.Y" are installable environments.
        head -n 1 "$f" | grep -q '^# python [0-9]' || continue
        basename "$f" .txt
    done
}

python_version_of() {
    sed -n '1s/^# python \([0-9][0-9.]*\).*$/\1/p' "$ENV_DIR/$1.txt"
}

FORCE=0
DO_LIST=0
DO_ALL=0
DO_QUICK=0
LIBS=()
while [ "$#" -gt 0 ]; do
    case "$1" in
        --quick) DO_QUICK=1 ;;
        --all) DO_ALL=1 ;;
        --list) DO_LIST=1 ;;
        --force) FORCE=1 ;;
        -h | --help) usage; exit 0 ;;
        -*) echo "ERROR: unknown option: $1" >&2; usage >&2; exit 2 ;;
        *) LIBS+=("$1") ;;
    esac
    shift
done

if [ "$DO_LIST" -eq 1 ]; then
    for lib in $(available_libs); do
        printf '%-14s python %s\n' "$lib" "$(python_version_of "$lib")"
    done
    exit 0
fi

if [ "$DO_ALL" -eq 1 ]; then
    mapfile -t LIBS < <(available_libs)
elif [ "$DO_QUICK" -eq 1 ]; then
    LIBS+=(skmob)
fi

if [ "${#LIBS[@]}" -eq 0 ]; then
    usage
    exit 0
fi

for lib in "${LIBS[@]}"; do
    req="$ENV_DIR/$lib.txt"
    if [ ! -f "$req" ]; then
        echo "ERROR: no pinned environment for '$lib' (see --list)" >&2
        exit 2
    fi
    pyver="$(python_version_of "$lib")"
    if [ -z "$pyver" ]; then
        echo "ERROR: $req must start with a '# python X.Y' line" >&2
        exit 2
    fi
    venv=".venvs/$lib"
    if [ -f "$venv/.complete" ] && [ "$FORCE" -eq 0 ]; then
        echo "==> $lib: $venv already exists (use --force to recreate); skipping"
        continue
    fi
    echo "==> $lib: creating $venv (python $pyver)"
    rm -rf "$venv"
    if ! { uv venv --python "$pyver" "$venv" &&
        uv pip install --python "$venv/bin/python" -r "$req"; }; then
        echo "ERROR: $lib: environment build failed; removing $venv" >&2
        rm -rf "$venv"
        exit 1
    fi
    touch "$venv/.complete"
    echo "==> $lib: done ($venv/bin/python)"
done
