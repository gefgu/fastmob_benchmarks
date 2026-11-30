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

if [ ! -f "$EXAMPLES_CMAKE" ]; then
  echo "ERROR: MoveTK source not found at $MOVETK_ROOT/src-repo." >&2
  echo "Run scripts/setup_movetk.sh first (optional heavy extra; see movetk/README.md)." >&2
  exit 1
fi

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

cmake --build "$MOVETK_ROOT/build" --target outliers_greedy outliers_smart_greedy outliers_zheng outliers_baseline -- -j "$(nproc)"

echo ""
echo "Binaries at:"
echo "  $MOVETK_ROOT/build/examples/outliers_greedy"
echo "  $MOVETK_ROOT/build/examples/outliers_smart_greedy"
echo "  $MOVETK_ROOT/build/examples/outliers_zheng"
echo "  $MOVETK_ROOT/build/examples/outliers_baseline"
