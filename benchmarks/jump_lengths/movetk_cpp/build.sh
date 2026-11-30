#!/usr/bin/env bash
# Build the MoveTK jump_lengths benchmark binaries.
#
# The tracked source lives here (src/jump_lengths_{baseline,bench}.cpp) --
# NOT inside movetk/src-repo/, which is gitignored/disposable. An earlier
# attempt to consume movetk as an installed CMake package
# (find_package(movetk CONFIG REQUIRED) against a local `cmake --install`)
# hit an upstream packaging bug: movetk's install rules reference a
# helpers/CreateImportTarget.cmake file that never actually gets installed,
# so external consumption of the package config is broken as shipped.
#
# Reusing the existing examples/ build avoids this entirely: when built as
# part of the main movetk CMake project (add_subdirectory), the c2d::movetk
# target already exists in-memory, so examples/CMakeLists.txt's own guard
# (`if (NOT TARGET c2d::movetk) find_package(...)`) never hits the broken
# path. So: copy our two sources into movetk/src-repo/examples/, register
# them via the same CreateExample() macro every other example uses, and
# rebuild through movetk's own proven build.sh mechanism.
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
cp src/jump_lengths_baseline.cpp "$EXAMPLES_DIR/"
cp src/jump_lengths_bench.cpp "$EXAMPLES_DIR/"

for name in jump_lengths_baseline jump_lengths_bench; do
  if ! grep -q "CreateExample(${name})" "$EXAMPLES_CMAKE"; then
    # the upstream file may not end in a newline -- guarantee one before appending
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

cmake --build "$MOVETK_ROOT/build" --target jump_lengths_baseline jump_lengths_bench -- -j "$(nproc)"

echo ""
echo "Binaries at:"
echo "  $MOVETK_ROOT/build/examples/jump_lengths_baseline"
echo "  $MOVETK_ROOT/build/examples/jump_lengths_bench"
