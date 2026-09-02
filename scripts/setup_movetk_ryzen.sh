#!/usr/bin/env bash
# One-time MoveTK C++ toolchain bootstrap for a host with no system conda
# (this Ryzen 9 9950X3D host, 2026-09-01). Mirrors movetk/README.md's
# documented approach (conda-forge toolchain, no sudo needed) but adds the
# one missing prerequisite step: installing conda itself, via Miniforge,
# into a throwaway local prefix under movetk/ so it doesn't touch any
# other environment on the host.
#
# Does NOT touch fastmob at all (no fastmob process launched here) --
# safe to run concurrently with any fastmob work elsewhere per CLAUDE.md's
# serialization rule. Only the *benchmark* runs afterward (run_benchmarks.py
# in outliers/movetk_cpp, simplify/movetk_cpp) invoke a trivial one-line
# fastmob baseline call and must be serialized against other fastmob work.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../movetk"
REPO_ROOT="$(pwd)"

MINIFORGE_PREFIX="$REPO_ROOT/.miniforge3"
CONDA_ENV="$REPO_ROOT/.conda-env"
SRC_REPO="$REPO_ROOT/src-repo"

echo "### 1/4: conda bootstrap (Miniconda, github.io/githubusercontent CDN is unreachable from this host -- repo.anaconda.com works)"
if [ ! -x "$MINIFORGE_PREFIX/bin/conda" ]; then
    INSTALLER="/tmp/claude-1000/-home-gustavo-fastmob-benchmarks/56ae732d-d14b-4eb5-be86-0f24da7920b5/scratchpad/miniconda_installer.sh"
    curl -fsSL -o "$INSTALLER" \
        https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
    bash "$INSTALLER" -b -p "$MINIFORGE_PREFIX"
else
    echo "conda already present at $MINIFORGE_PREFIX, skipping install."
fi

echo "### 2/4: conda-forge toolchain env at $CONDA_ENV"
if [ ! -x "$CONDA_ENV/bin/cmake" ]; then
    "$MINIFORGE_PREFIX/bin/conda" create -y -p "$CONDA_ENV" -c conda-forge \
        cmake ninja boost cgal-cpp gsl mpfr gmp cxx-compiler make \
        geographiclib geographiclib-cpp
else
    echo "conda-env already has cmake, skipping create."
fi

echo "### 3/4: clone movetk source (recursive, for py/pybind11 submodule)"
if [ ! -d "$SRC_REPO/.git" ]; then
    git clone --recursive https://github.com/movetk/movetk.git "$SRC_REPO"
else
    echo "src-repo already cloned, skipping."
fi

echo "### 4/4: build MoveTK (library + tests + examples)"
"$REPO_ROOT/build.sh"

echo "### Done. Verifying make_point example:"
./build/examples/make_point
