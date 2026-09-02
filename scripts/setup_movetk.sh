#!/usr/bin/env bash
# Build the MoveTK C++ toolchain per movetk/README.md, now that conda is
# available on this host (it wasn't earlier in this session -- both
# miniforge/micromamba installer downloads were network-blocked, and the
# apt fallback needed sudo). Not fastmob work -- safe to run concurrently
# with any fastmob/comparison-library benchmark pass.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../movetk"

source /home/gustavo/anaconda3/etc/profile.d/conda.sh

if [ ! -d .conda-env ]; then
    echo "=== creating conda env ==="
    # --override-channels: ~/.condarc lists both conda-forge and defaults, and
    # without this, the classic solver (no working libmamba here -- missing
    # libarchive.so.19) pulled gcc_impl/gxx_impl_linux-64 from defaults while
    # everything else (libstdc++, sysroot_linux-64) came from conda-forge --
    # an ABI mismatch that broke every link with "undefined reference to
    # memcpy@GLIBC_2.14" etc. Force conda-forge exclusively.
    conda create -y -p ./.conda-env --override-channels -c conda-forge \
        cmake ninja boost cgal-cpp gsl mpfr gmp cxx-compiler make \
        geographiclib geographiclib-cpp
else
    echo "=== .conda-env already exists, reusing ==="
fi

if [ ! -d src-repo ]; then
    echo "=== cloning movetk source ==="
    git clone --recursive https://github.com/movetk/movetk.git src-repo
else
    echo "=== src-repo already exists, reusing ==="
fi

echo "=== building ==="
./build.sh

echo "=== verifying ==="
PATH="$PWD/.conda-env/bin:$PATH" ./build/examples/make_point
cd build && PATH="$PWD/../.conda-env/bin:$PATH" ctest
