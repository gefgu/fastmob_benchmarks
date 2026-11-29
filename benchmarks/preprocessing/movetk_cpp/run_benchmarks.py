#!/usr/bin/env python3
"""GNU-time benchmark runner for MoveTK's distance_frechet/distance_hausdorff
drivers.

Runs each driver against the fixed two-trajectory pair from prepare_data.py
(data/trajectory_a.csv, data/trajectory_b.csv -- the exact same GeoLife
user pair, same 3000-row-per-user cap, as
../run_table_benchmarks.py's load_distance_pair()) ITERATIONS times under
`/usr/bin/time -v`, reporting the average elapsed wall-clock time and
average peak RSS -- this repo's standard methodology (CLAUDE.md's "Report
average time, not minimum"; ../../outliers/movetk_cpp/run_benchmarks.py /
../../simplify/movetk_cpp/run_benchmarks.py's identical approach).

IMPORTANT: OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1 are set for every
MoveTK subprocess below. Discovered while validating this suite: even
though distance_frechet.cpp/distance_hausdorff.cpp are plain sequential
C++ with no threading of their own, the movetk-linked binary pulls in
OpenBLAS (via GSL) as a transitive dependency, and OpenBLAS eagerly spins
up a machine-wide thread pool (~40 threads on this host, "Percent of CPU
this job got: 646%" per `/usr/bin/time -v`) that neither the algorithm nor
this driver ever calls into. Left unrestricted, this both (a) reports a
misleadingly high "User time" that has nothing to do with the algorithm's
actual work, and (b) violates this repo's "one fastmob/heavy process at a
time" spirit by contending for CPU across a large chunk of the host during
what should be a single-threaded timing run. Pinning both env vars to 1
restored expected single-threaded behavior (~100% CPU) with no change in
correctness (same distance_km output). See build.sh / src/distance_frechet.cpp
for why these drivers hand-roll the DP directly rather than instantiating
MoveTK's own Discrete_Frechet/Discrete_Hausdorff template classes.
"""
from __future__ import annotations

import json
import os
import platform
import re
import subprocess
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
MOVETK_BUILD = REPO_ROOT / "movetk" / "build" / "examples"
TRAJ_A = HERE / "data" / "trajectory_a.csv"
TRAJ_B = HERE / "data" / "trajectory_b.csv"
FASTMOB_PYTHON = REPO_ROOT.parent / "fastmob" / ".venv" / "bin" / "python"
ITERATIONS = 3
TIMEOUT_S = 180

# Fair fastmob-side equivalent of distance_baseline.cpp: parse the exact
# same two CSVs, nothing more -- no Positionfixes construction, no
# haversine/Fréchet/Hausdorff computation, since MoveTK's baseline doesn't
# do the equivalent either (it only builds a Point struct per line).
PANDAS_READ_CODE = (
    "import pandas as pd, sys; "
    "a = pd.read_csv(sys.argv[1]); b = pd.read_csv(sys.argv[2]); "
    "print(len(a) + len(b))"
)
POLARS_READ_CODE = (
    "import polars as pl, sys; "
    "a = pl.read_csv(sys.argv[1]); b = pl.read_csv(sys.argv[2]); "
    "print(len(a) + len(b))"
)

ELAPSED_RE = re.compile(r"Elapsed \(wall clock\) time.*?:\s*([0-9:.]+)")
RSS_RE = re.compile(r"Maximum resident set size \(kbytes\):\s*(\d+)")

# See module docstring: neutralizes OpenBLAS's (transitively pulled in via
# GSL) eager machine-wide thread pool, which otherwise runs during every
# MoveTK-linked binary regardless of whether BLAS is actually called.
SINGLE_THREADED_ENV = {
    **os.environ,
    "OPENBLAS_NUM_THREADS": "1",
    "OMP_NUM_THREADS": "1",
}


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


def run_gnu_time(cmd: list[str]) -> dict[str, Any]:
    proc = subprocess.run(
        ["/usr/bin/time", "-v", "timeout", str(TIMEOUT_S), *cmd],
        capture_output=True,
        text=True,
        env=SINGLE_THREADED_ENV,
    )
    if proc.returncode != 0:
        return {
            "status": "timeout" if proc.returncode == 124 else "error",
            "returncode": proc.returncode,
            "stderr_tail": proc.stderr[-2000:],
        }
    return {
        "status": "ok",
        "elapsed_seconds": parse_elapsed(proc.stderr),
        "max_rss_kb": parse_max_rss_kb(proc.stderr),
    }


def bench_case(label: str, cmd: list[str]) -> dict[str, Any]:
    print(f"=== {label} ===", flush=True)
    runs = []
    for i in range(ITERATIONS):
        result = run_gnu_time(cmd)
        print(f"  run {i + 1}/{ITERATIONS}: {result.get('status')} "
              f"{result.get('elapsed_seconds', '')}", flush=True)
        runs.append(result)
        if result["status"] != "ok":
            break
    ok_runs = [r for r in runs if r["status"] == "ok"]
    payload: dict[str, Any] = {
        "benchmark": label,
        "command": cmd,
        "iterations": ITERATIONS,
        "runs": runs,
        "status": "ok" if len(ok_runs) == ITERATIONS else runs[-1]["status"],
    }
    if ok_runs:
        payload["average_seconds"] = sum(r["elapsed_seconds"] for r in ok_runs) / len(ok_runs)
        payload["average_max_rss_kb"] = sum(r["max_rss_kb"] for r in ok_runs) / len(ok_runs)
    return payload


def main() -> int:
    cpu_info = detect_cpu_info()
    out_dir = HERE / "results" / cpu_slug(cpu_info)
    out_dir.mkdir(parents=True, exist_ok=True)

    cases = [
        ("movetk_distance_baseline", [str(MOVETK_BUILD / "distance_baseline"), str(TRAJ_A), str(TRAJ_B)]),
        (
            "movetk_distance_frechet_full",
            [str(MOVETK_BUILD / "distance_frechet"), str(TRAJ_A), str(TRAJ_B), "/tmp/movetk_frechet_out.json"],
        ),
        (
            "movetk_distance_hausdorff_full",
            [str(MOVETK_BUILD / "distance_hausdorff"), str(TRAJ_A), str(TRAJ_B), "/tmp/movetk_hausdorff_out.json"],
        ),
        ("fastmob_pandas_baseline", [str(FASTMOB_PYTHON), "-c", PANDAS_READ_CODE, str(TRAJ_A), str(TRAJ_B)]),
        ("fastmob_polars_baseline", [str(FASTMOB_PYTHON), "-c", POLARS_READ_CODE, str(TRAJ_A), str(TRAJ_B)]),
    ]

    metadata = {
        "cpu_model": cpu_info["model"],
        "cpu_cores": cpu_info["cores"],
        "platform": platform.platform(),
        "trajectory_a_path": str(TRAJ_A),
        "trajectory_b_path": str(TRAJ_B),
        "method": "gnu_time_v_average",
        "env_overrides": {"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"},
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
