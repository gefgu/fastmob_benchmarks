#!/usr/bin/env python3
"""GNU-time benchmark runner for MoveTK's simplification drivers.

Runs each driver against the same 4M-row GeoLife slice
(data/geolife_4M.csv, uid/row_index/x_km/y_km -- already projected to local
planar kilometre coordinates the same way fastmob's own
project_local_planar_km does, so this and fastmob's simplify_* operations
compare apples-to-apples on identical coordinates) ITERATIONS times under
`/usr/bin/time -v`, reporting the average elapsed wall-clock time and
average peak RSS -- this repo's standard methodology (CLAUDE.md's "Report
average time, not minimum"; ../../preprocessing/run_table_benchmarks.py's
GNU-time RSS approach).

Added 2026-08-30, modeled on ../../outliers/movetk_cpp/run_benchmarks.py.
Before this script existed, only douglas_peucker had ever been run here
(build.sh compiles all four binaries, but nothing ran chan_chin/imai_iri --
see results_notes.md). This script covers all three simplification
algorithms plus baseline, all at epsilon_km=0.05 to match fastmob's own
simplify_douglas_peucker spec (see PREPROCESSING_METRICS in
../../preprocessing/run_table_benchmarks.py) -- chan_chin/imai_iri have no
fastmob analogue, but are run at the same epsilon for a consistent sweep.
"""
from __future__ import annotations

import json
import os
import platform
import re
import subprocess
from pathlib import Path
from typing import Any
import sys

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
MOVETK_BUILD = REPO_ROOT / "movetk" / "build" / "examples"
DATA = HERE / "data" / "geolife_4M.csv"
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import process_bench  # noqa: E402

FASTMOB_PYTHON = common_env.resolve_python("fastmob") or Path("python3")
EPSILON_KM = "0.05"
ITERATIONS = process_bench.DEFAULT_ITERATIONS
TIMEOUT_S = 180

# Fair fastmob-side equivalent of simplify_baseline.cpp: parse the exact
# same CSV into an in-memory table, nothing more -- no Positionfixes
# construction, since MoveTK's baseline doesn't do the equivalent either
# (it only builds a Row struct per line).
PANDAS_READ_CODE = "import pandas as pd, sys; df = pd.read_csv(sys.argv[1]); print(len(df))"
POLARS_READ_CODE = "import polars as pl, sys; df = pl.read_csv(sys.argv[1]); print(len(df))"

ELAPSED_RE = re.compile(r"Elapsed \(wall clock\) time.*?:\s*([0-9:.]+)")
RSS_RE = re.compile(r"Maximum resident set size \(kbytes\):\s*(\d+)")


def parse_elapsed(text: str) -> float:
    match = ELAPSED_RE.search(text)
    if not match:
        raise ValueError(f"could not find elapsed time in:\n{text}")
    parts = [float(p) for p in match.group(1).split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    h, m, s = parts
    return h * 3600 + m * 60 + s


def parse_max_rss_kb(text: str) -> int:
    match = RSS_RE.search(text)
    if not match:
        raise ValueError(f"could not find max RSS in:\n{text}")
    return int(match.group(1))


def detect_cpu_info() -> dict[str, Any]:
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {"model": platform.machine() or "unknown", "cores": os.cpu_count() or 1}
    model = ""
    for line in text.splitlines():
        if re.match(r"model name\s*:", line, re.IGNORECASE):
            model = line.split(":", 1)[1].strip()
            break
    if not model:
        model = platform.machine() or "unknown"
    cores = text.count("\nprocessor\t:") + (1 if text.startswith("processor\t:") else 0) or (os.cpu_count() or 1)
    return {"model": model, "cores": cores}


def cpu_slug(cpu_info: dict[str, Any]) -> str:
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu_info["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"{normalized}_{cpu_info['cores']}c"


def bench_case(label: str, cmd: list[str]) -> dict[str, Any]:
    """Protocol runs of one command (see benchmarks/_common/process_bench.py): end-to-end figures from
    GNU ``time -v`` plus, for the instrumented drivers, operation-only time and peak-RSS delta."""
    return process_bench.bench_process(label, cmd, iterations=ITERATIONS, timeout=TIMEOUT_S)


def main() -> int:
    cpu_info = detect_cpu_info()
    out_dir = HERE / "results" / cpu_slug(cpu_info)
    out_dir.mkdir(parents=True, exist_ok=True)

    cases = [
        ("movetk_simplify_baseline", [str(MOVETK_BUILD / "simplify_baseline"), str(DATA)]),
        (
            "movetk_simplify_douglas_peucker_full",
            [str(MOVETK_BUILD / "simplify_douglas_peucker"), str(DATA), EPSILON_KM, "/tmp/movetk_dp_out.json"],
        ),
        (
            "movetk_simplify_chan_chin_full",
            [str(MOVETK_BUILD / "simplify_chan_chin"), str(DATA), EPSILON_KM, "/tmp/movetk_chanchin_out.json"],
        ),
        (
            "movetk_simplify_imai_iri_full",
            [str(MOVETK_BUILD / "simplify_imai_iri"), str(DATA), EPSILON_KM, "/tmp/movetk_imairi_out.json"],
        ),
        ("fastmob_pandas_baseline", [str(FASTMOB_PYTHON), "-c", PANDAS_READ_CODE, str(DATA)]),
        ("fastmob_polars_baseline", [str(FASTMOB_PYTHON), "-c", POLARS_READ_CODE, str(DATA)]),
    ]

    metadata = {
        "cpu_model": cpu_info["model"],
        "cpu_cores": cpu_info["cores"],
        "platform": platform.platform(),
        "data_path": str(DATA),
        "epsilon_km": EPSILON_KM,
        "method": "gnu_time_v_average_plus_in_driver_probe",
        "host": common_metadata.host_provenance(cpu_info["model"]),
    }

    for label, cmd in cases:
        result = bench_case(label, cmd)
        result["metadata"] = metadata
        out_path = out_dir / f"{label}.json"
        out_path.write_text(json.dumps(result, indent=2))
        print(f"wrote {out_path}\n", flush=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
