#!/usr/bin/env bash
# Build the MoveTK distance oracle driver binaries (Fréchet, Hausdorff).
#
# Same approach as ../../outliers/movetk_cpp/build.sh and
# ../../simplify/movetk_cpp/build.sh: copy the tracked sources into
# movetk/src-repo/examples/, register them via CreateExample(), and
# rebuild through movetk's own proven build.sh mechanism. Note these
# drivers do NOT actually instantiate MoveTK's templated
# Discrete_Frechet<Kernel,Norm>/Discrete_Hausdorff<Kernel,Norm> classes --
# see src/distance_frechet.cpp's header comment for why (the Norm interface
# can't express real geographic distance) -- they reimplement the same
# classic DP recurrence directly. They're still built through movetk's own
# CMake/compiler setup (same Release flags, same toolchain) for a fair,
# consistent build across every driver in this repo's movetk_cpp suites.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

MOVETK_ROOT="../../../movetk"
EXAMPLES_DIR="$MOVETK_ROOT/src-repo/examples"
EXAMPLES_CMAKE="$EXAMPLES_DIR/CMakeLists.txt"

if [ ! -f "$EXAMPLES_CMAKE" ]; then
  echo "ERROR: MoveTK source not found at $MOVETK_ROOT/src-repo." >&2
  echo "Run scripts/setup_movetk.sh first (optional heavy extra; see movetk/README.md)." >&2
  exit 1
fi

cp ../../_common/cpp/bench_protocol.hpp "$EXAMPLES_DIR/"
cp src/distance_baseline.cpp "$EXAMPLES_DIR/"
cp src/distance_frechet.cpp "$EXAMPLES_DIR/"
cp src/distance_hausdorff.cpp "$EXAMPLES_DIR/"

for name in distance_baseline distance_frechet distance_hausdorff; do
  if ! grep -q "CreateExample(${name})" "$EXAMPLES_CMAKE"; then
    printf '\nCreateExample(%s)\n' "$name" >> "$EXAMPLES_CMAKE"
  fi
done

PREFIX_ARGS=()
if [ -d "$MOVETK_ROOT/.conda-env" ]; then
  export PATH="$MOVETK_ROOT/.conda-env/bin:$PATH"
  PREFIX_ARGS=(-DCMAKE_PREFIX_PATH="$(cd "$MOVETK_ROOT/.conda-env" && pwd)")
fi
export CMAKE_POLICY_VERSION_MINIMUM=3.5

cmake -S "$MOVETK_ROOT/src-repo" -B "$MOVETK_ROOT/build" \
  -DCMAKE_BUILD_TYPE=Release \
  "${PREFIX_ARGS[@]}" \
  -DMOVETK_BUILD_TESTS=ON \
  -DMOVETK_BUILD_EXAMPLES=ON \
  -DBoost_NO_BOOST_CMAKE=ON

cmake --build "$MOVETK_ROOT/build" --target distance_baseline distance_frechet distance_hausdorff -- -j "$(nproc)"

echo ""
echo "Binaries at:"
echo "  $MOVETK_ROOT/build/examples/distance_baseline"
echo "  $MOVETK_ROOT/build/examples/distance_frechet"
echo "  $MOVETK_ROOT/build/examples/distance_hausdorff"
