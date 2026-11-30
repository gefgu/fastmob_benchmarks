#!/usr/bin/env bash
# Configure + build MoveTK (Boost geometry backend) using the local conda
# toolchain. Run once after cloning; re-run after pulling movetk updates.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

if [ ! -f src-repo/CMakeLists.txt ]; then
  echo "ERROR: movetk/src-repo is missing. Run scripts/setup_movetk.sh first." >&2
  exit 1
fi
# Use the conda-forge toolchain when scripts/setup_movetk.sh created one;
# otherwise fall back to the system toolchain (setup_movetk.sh --system).
PREFIX_ARGS=()
if [ -d .conda-env ]; then
  export PATH="$PWD/.conda-env/bin:$PATH"
  PREFIX_ARGS=(-DCMAKE_PREFIX_PATH="$PWD/.conda-env")
fi
export CMAKE_POLICY_VERSION_MINIMUM=3.5  # rapidjson/catch2 sub-builds predate modern CMake

cmake -S src-repo -B build \
  -DCMAKE_BUILD_TYPE=Release \
  "${PREFIX_ARGS[@]}" \
  -DMOVETK_BUILD_TESTS=ON \
  -DMOVETK_BUILD_EXAMPLES=ON \
  -DBoost_NO_BOOST_CMAKE=ON \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5

cmake --build build -- -j "$(nproc)"
