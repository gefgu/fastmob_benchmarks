#!/usr/bin/env python3
"""MoveTK ``jump_lengths`` benchmark (METHODOLOGY.md section 9).

Runs the two drivers built by ``build.sh`` against the sorted Brightkite slices:

- ``jump_lengths_baseline``: reads the CSV only (end-to-end reference);
- ``jump_lengths_bench``: reads the CSV, then computes geodesic distances between consecutive same-user rows.

``jump_lengths_bench`` is instrumented with ``_common/cpp/bench_protocol.hpp``, so each result carries the
whole-process figures (compare with end-to-end rows) *and* an operation-only time and peak-RSS delta (compare with
the Python ``measures`` ``jump_lengths`` rows). No baseline subtraction is needed or used.

    python3 benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py [--sizes 1k 10k ...]
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import datasets as common_datasets  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import process_bench  # noqa: E402
from benchmarks._common.sysinfo import cpu_slug, detect_cpu_info  # noqa: E402

MOVETK_BUILD = REPO_ROOT / "movetk" / "build" / "examples"
DATA_DIR = common_datasets.DATA_DIR
SIZES = ("1k", "10k", "100k", "1M", "4M")
TIMEOUT_S = 1800


@campaign_entrypoint
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sizes", nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--iterations", type=int, default=process_bench.DEFAULT_ITERATIONS)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--list-cases", action="store_true")
    args = parser.parse_args()

    cases: list[tuple[str, list[str]]] = []
    for size in args.sizes:
        data = DATA_DIR / f"brightkite_sorted_{size}.csv"
        cases.append((f"movetk_jump_lengths_baseline_{size}", [str(MOVETK_BUILD / "jump_lengths_baseline"), str(data)]))
        cases.append((f"movetk_jump_lengths_bench_{size}", [str(MOVETK_BUILD / "jump_lengths_bench"), str(data)]))

    if args.list_cases:
        print(json.dumps([{"operation": label, "command": cmd} for label, cmd in cases]))
        return 0
    cpu = common_metadata.host_provenance()
    out_dir = args.output_dir or (HERE / "results" / cpu_slug(detect_cpu_info()))
    out_dir.mkdir(parents=True, exist_ok=True)

    metadata: dict[str, Any] = {
        "platform": platform.platform(),
        "method": "gnu_time_v_average_plus_in_driver_probe",
        "host": cpu,
        "data_dir": str(DATA_DIR),
    }
    for label, cmd in cases:
        result = process_bench.bench_process(label, cmd, iterations=args.iterations, timeout=TIMEOUT_S)
        result["metadata"] = metadata
        path = out_dir / f"{label}.json"
        path.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print(f"wrote {path}\n", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
