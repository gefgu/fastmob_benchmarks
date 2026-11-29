#!/usr/bin/env bash
# Build the MoveTK simplify oracle driver binaries (Chan-Chin, Imai-Iri).
#
# Same approach as ../../jump_lengths/movetk_cpp/build.sh: copy the tracked
# sources into movetk/src-repo/examples/, register them via CreateExample(),
# and rebuild through movetk's own proven build.sh mechanism (consuming
# movetk as an installed CMake package hits an upstream packaging bug --
# see the comment in jump_lengths/movetk_cpp/build.sh for details).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

MOVETK_ROOT="../../../movetk"
EXAMPLES_DIR="$MOVETK_ROOT/src-repo/examples"
EXAMPLES_CMAKE="$EXAMPLES_DIR/CMakeLists.txt"

cp ../../_common/cpp/bench_protocol.hpp "$EXAMPLES_DIR/"
cp src/simplify_chan_chin.cpp "$EXAMPLES_DIR/"
cp src/simplify_imai_iri.cpp "$EXAMPLES_DIR/"
cp src/simplify_douglas_peucker.cpp "$EXAMPLES_DIR/"
cp src/simplify_baseline.cpp "$EXAMPLES_DIR/"

for name in simplify_chan_chin simplify_imai_iri simplify_douglas_peucker simplify_baseline; do
  if ! grep -q "CreateExample(${name})" "$EXAMPLES_CMAKE"; then
    printf '\nCreateExample(%s)\n' "$name" >> "$EXAMPLES_CMAKE"
  fi
done

export PATH="$MOVETK_ROOT/.conda-env/bin:$PATH"
export CMAKE_POLICY_VERSION_MINIMUM=3.5

cmake -S "$MOVETK_ROOT/src-repo" -B "$MOVETK_ROOT/build" \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="$(cd "$MOVETK_ROOT/.conda-env" && pwd)" \
  -DMOVETK_BUILD_TESTS=ON \
  -DMOVETK_BUILD_EXAMPLES=ON \
  -DBoost_NO_BOOST_CMAKE=ON

cmake --build "$MOVETK_ROOT/build" --target simplify_chan_chin simplify_imai_iri simplify_douglas_peucker simplify_baseline -- -j "$(nproc)"

echo ""
echo "Binaries at:"
echo "  $MOVETK_ROOT/build/examples/simplify_chan_chin"
echo "  $MOVETK_ROOT/build/examples/simplify_imai_iri"
echo "  $MOVETK_ROOT/build/examples/simplify_douglas_peucker"
echo "  $MOVETK_ROOT/build/examples/simplify_baseline"
