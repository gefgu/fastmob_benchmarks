#!/usr/bin/env bash
# Build the optional MoveTK C++ baseline (https://github.com/movetk/movetk).
#
# What it does (idempotent; each step is skipped when already done):
#   1. Toolchain: creates movetk/.conda-env from conda-forge (cmake, boost, gsl,
#      geographiclib, a C++17 compiler, ...). Uses `micromamba`/`mamba`/`conda`
#      from PATH when present; otherwise downloads Miniforge from its official
#      release URL into movetk/.miniforge3 (git-ignored). `--system` skips this
#      and relies on a C++17 toolchain, cmake, Boost, GSL, GMP/MPFR and
#      GeographicLib already installed on the host.
#   2. Clones MoveTK into movetk/src-repo (recursive) at the pinned MOVETK_REF.
#   3. Builds with movetk/build.sh (library + tests + examples), then verifies.
#
# Only needs: git, curl or wget (only when Miniforge must be downloaded), bash.
# Not fastmob work: safe to run while other benchmarks run, but do not time
# anything else while the build is using all cores.
set -euo pipefail

# Pinned upstream commit (default-branch HEAD of movetk/movetk, looked up with
# `git ls-remote` on 2026-11-30). Override: MOVETK_REF=<sha|tag> or --ref.
MOVETK_REF="${MOVETK_REF:-facd6babd3f6915ccfb92ae405347da48ae5e98d}"
MOVETK_URL="${MOVETK_URL:-https://github.com/movetk/movetk.git}"
MINIFORGE_URL="${MINIFORGE_URL:-https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-$(uname -m).sh}"
CONDA_PACKAGES=(cmake ninja boost cgal-cpp gsl mpfr gmp cxx-compiler make geographiclib geographiclib-cpp)

DRY_RUN=0
SYSTEM=0
VERIFY=1

usage() {
    cat <<USAGE
Usage: scripts/setup_movetk.sh [--ref REF] [--system] [--no-verify] [--dry-run] [--help]

  --ref REF     MoveTK commit or tag to build (default: $MOVETK_REF)
  --system      do not create a conda-forge toolchain; use the host's compilers/libs
  --no-verify   skip the make_point example and ctest after building
  --dry-run     print every command instead of running it
  --help        show this message

Environment: MOVETK_REF, MOVETK_URL, MINIFORGE_URL override the defaults.
Result: movetk/src-repo (source), movetk/build (binaries), movetk/.conda-env.
Afterwards build the benchmark drivers with benchmarks/<suite>/movetk_cpp/build.sh.
USAGE
}

while [ $# -gt 0 ]; do
    case "$1" in
        --ref) MOVETK_REF="${2:?--ref needs a value}"; shift 2 ;;
        --system) SYSTEM=1; shift ;;
        --no-verify) VERIFY=0; shift ;;
        --dry-run) DRY_RUN=1; shift ;;
        -h|--help) usage; exit 0 ;;
        *) echo "unknown option: $1" >&2; usage >&2; exit 2 ;;
    esac
done

MOVETK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../movetk" && pwd)"
MINIFORGE_PREFIX="$MOVETK_DIR/.miniforge3"
CONDA_ENV="$MOVETK_DIR/.conda-env"
SRC_REPO="$MOVETK_DIR/src-repo"

run() {
    echo "+ $*"
    if [ "$DRY_RUN" -eq 0 ]; then
        "$@"
    fi
}

need() {
    if ! command -v "$1" >/dev/null 2>&1; then
        echo "ERROR: '$1' is required but not on PATH." >&2
        if [ "$DRY_RUN" -eq 0 ]; then
            exit 1
        fi
    fi
}

need git

# ---------------------------------------------------------------- 1. toolchain
if [ "$SYSTEM" -eq 1 ]; then
    echo "### 1/3 toolchain: --system, using the host's cmake/C++ toolchain"
    need cmake
    need c++
else
    CONDA_BIN=""
    for candidate in micromamba mamba conda; do
        if command -v "$candidate" >/dev/null 2>&1; then
            CONDA_BIN="$(command -v "$candidate")"
            break
        fi
    done
    if [ -z "$CONDA_BIN" ] && [ -x "$MINIFORGE_PREFIX/bin/conda" ]; then
        CONDA_BIN="$MINIFORGE_PREFIX/bin/conda"
    fi
    if [ -z "$CONDA_BIN" ]; then
        echo "### 1/3 toolchain: no conda/mamba on PATH; installing Miniforge into $MINIFORGE_PREFIX"
        INSTALLER="$MOVETK_DIR/.miniforge-installer.sh"
        if command -v curl >/dev/null 2>&1; then
            run curl -fsSL -o "$INSTALLER" "$MINIFORGE_URL"
        else
            need wget
            run wget -q -O "$INSTALLER" "$MINIFORGE_URL"
        fi
        run bash "$INSTALLER" -b -p "$MINIFORGE_PREFIX"
        run rm -f "$INSTALLER"
        CONDA_BIN="$MINIFORGE_PREFIX/bin/conda"
    fi
    echo "### 1/3 toolchain: conda-forge env at $CONDA_ENV (using $CONDA_BIN)"
    if [ ! -x "$CONDA_ENV/bin/cmake" ]; then
        # --override-channels: mixing the defaults channel with conda-forge once
        # produced an ABI mismatch (gcc from defaults, libstdc++ from conda-forge).
        run "$CONDA_BIN" create -y -p "$CONDA_ENV" --override-channels -c conda-forge "${CONDA_PACKAGES[@]}"
    else
        echo "$CONDA_ENV already has cmake, reusing."
    fi
fi

# --------------------------------------------------------------------- 2. source
echo "### 2/3 source: $MOVETK_URL @ $MOVETK_REF"
if [ ! -d "$SRC_REPO/.git" ]; then
    run git clone "$MOVETK_URL" "$SRC_REPO"
    run git -C "$SRC_REPO" checkout --detach "$MOVETK_REF"
    run git -C "$SRC_REPO" submodule update --init --recursive
else
    HEAD_SHA="$(git -C "$SRC_REPO" rev-parse HEAD)"
    case "$HEAD_SHA" in
        "$MOVETK_REF"*) echo "src-repo already at $MOVETK_REF, reusing." ;;
        *)
            echo "WARNING: $SRC_REPO is at $HEAD_SHA, not the pinned $MOVETK_REF; leaving it untouched." >&2
            echo "         Delete movetk/src-repo and re-run to rebuild at the pinned ref." >&2
            ;;
    esac
fi

# ---------------------------------------------------------------------- 3. build
echo "### 3/3 build: movetk/build.sh"
run "$MOVETK_DIR/build.sh"

if [ "$VERIFY" -eq 1 ]; then
    echo "### verify: make_point example + ctest"
    if [ -d "$CONDA_ENV/bin" ]; then
        export PATH="$CONDA_ENV/bin:$PATH"
    fi
    run "$MOVETK_DIR/build/examples/make_point"
    run ctest --test-dir "$MOVETK_DIR/build"
fi
echo "Done. Next: benchmarks/{outliers,simplify,preprocessing,jump_lengths}/movetk_cpp/build.sh"
