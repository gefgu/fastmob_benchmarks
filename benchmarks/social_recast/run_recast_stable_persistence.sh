#!/usr/bin/env bash
# Compare RECAST backends using a Fastmob Python checkout with both features.
set -euo pipefail
if [[ $# != 4 ]]; then
    echo "Usage: $0 FASTMOB_CHECKOUT PYTHON STAYS_PARQUET OUTPUT_DIRECTORY" >&2
    exit 2
fi
script_dir=$(cd "$(dirname "$0")" && pwd)
fastmob_checkout=$(realpath "$1")
python=$(realpath "$(dirname "$2")")/$(basename "$2")
stays=$(realpath "$3")
mkdir -p "$4"
out=$(realpath "$4")
target=$(realpath -m "${CARGO_TARGET_DIR:-$out/target}")
export CARGO_TARGET_DIR="$target"
if [[ ! -f "$fastmob_checkout/fastmob-py/Cargo.toml" ]]; then
    echo "Missing fastmob-py/Cargo.toml in $fastmob_checkout" >&2
    exit 2
fi
stable=${RECAST_STABLE_BIN:-"$HOME/.rustup/toolchains/stable-x86_64-unknown-linux-gnu/bin"}
export RUSTC="$stable/rustc" RUSTDOC="$stable/rustdoc" PYO3_PYTHON="$python"
export FASTMOB_RECAST_PROFILE=1 RAYON_NUM_THREADS=15 POLARS_MAX_THREADS=4
for variant in baseline both; do
    if [[ "${RECAST_REUSE_BUILDS:-0}" == 1 && -s "$out/$variant.so" ]]; then continue; fi
    features=simd,pyo3/extension-module
    case "$variant" in
        both) features+=,recast-roaring-persistence ;;
    esac
    (cd "$fastmob_checkout" &&
        "$stable/cargo" build --locked --profile fast-release -p fastmob-py --no-default-features --features "$features")
    cp "$target/fast-release/libfastmob.so" "$out/$variant.so"
done
run() {
    local users=$1 variant=$2 trial=$3
    local prefix="$out/$users-$variant-$trial"
    if [[ "${RECAST_RESUME:-0}" == 1 && -s "$prefix.json" ]]; then
        "$python" -m json.tool "$prefix.json" >/dev/null
        return
    fi
    taskset -c 0-14 "$python" "$script_dir/social_recast_roaring.py" "$stays" "$out/$variant.so" --users "$users" > "$prefix.json" 2> "$prefix.log"
    cat "$prefix.json"
}
run 10000 baseline 1
run 10000 both 1
for trial in 1 2; do
    if [[ "$trial" == 1 ]]; then variants=(baseline both); else variants=(both baseline); fi
    for variant in "${variants[@]}"; do run 60000 "$variant" "$trial"; done
done
"$python" - "$out" <<'PY'
import json
import sys
from pathlib import Path
from statistics import median

root = Path(sys.argv[1])
for size in (10000, 60000):
    variants = {v: [json.loads(p.read_text()) for p in root.glob(f"{size}-{v}-*.json")] for v in ("baseline", "both")}
    assert all(len(trials) == (1 if size == 10000 else 2) for trials in variants.values())
    baseline = variants["baseline"][0]
    for name, trials in variants.items():
        assert all(all(r[k] == baseline[k] for k in ("output_sha256", "thresholds", "days", "edges", "input_stays")) for r in trials)
        print(size, name, "median seconds", median(r["seconds"] for r in trials),
              "median peak GiB", median(r["peak_rss_kib"] for r in trials) / 2**20)
PY
