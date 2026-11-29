#!/usr/bin/env bash
# Build the MoveTK outlier-detection oracle driver binaries (Greedy,
# SmartGreedy, Zheng).
#
# Same approach as ../../simplify/movetk_cpp/build.sh: copy the tracked
# sources into movetk/src-repo/examples/, register them via CreateExample(),
# and rebuild through movetk's own proven build.sh mechanism.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

MOVETK_ROOT="../../../movetk"
EXAMPLES_DIR="$MOVETK_ROOT/src-repo/examples"
EXAMPLES_CMAKE="$EXAMPLES_DIR/CMakeLists.txt"

cp ../../_common/cpp/bench_protocol.hpp "$EXAMPLES_DIR/"
cp src/outliers_greedy.cpp "$EXAMPLES_DIR/"
cp src/outliers_smart_greedy.cpp "$EXAMPLES_DIR/"
cp src/outliers_zheng.cpp "$EXAMPLES_DIR/"
cp src/outliers_baseline.cpp "$EXAMPLES_DIR/"

for name in outliers_greedy outliers_smart_greedy outliers_zheng outliers_baseline; do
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

cmake --build "$MOVETK_ROOT/build" --target outliers_greedy outliers_smart_greedy outliers_zheng outliers_baseline -- -j "$(nproc)"

echo ""
echo "Binaries at:"
echo "  $MOVETK_ROOT/build/examples/outliers_greedy"
echo "  $MOVETK_ROOT/build/examples/outliers_smart_greedy"
echo "  $MOVETK_ROOT/build/examples/outliers_zheng"
echo "  $MOVETK_ROOT/build/examples/outliers_baseline"
