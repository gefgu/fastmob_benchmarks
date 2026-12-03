"""Benchmark an external command (C++ driver, CLI) under the protocol, for runners that cannot run in-process.

Each repetition is one fresh process run under ``/usr/bin/time -v``. Drivers that include
``_common/cpp/bench_protocol.hpp`` additionally emit an operation-only timing and a peak-RSS delta
(``__FASTMOB_CPP_BENCH__=`` on stderr); both views are recorded so end-to-end and operation-only claims are never mixed:

- ``average_seconds`` / ``average_max_rss_kb``: whole process (includes loading) -- compare with end-to-end rows.
- ``operation_average_seconds`` / ``operation_memory_mb``: in-driver, operation only -- compare with the Python rows.
"""

from __future__ import annotations

import json
import re
import statistics
import subprocess
from typing import Any

from benchmarks._common.campaign_lock import lock_fds

BENCH_MARKER = "__FASTMOB_CPP_BENCH__="
ELAPSED_RE = re.compile(r"Elapsed \(wall clock\) time.*?:\s*([0-9:.]+)")
RSS_RE = re.compile(r"Maximum resident set size \(kbytes\):\s*(\d+)")
DEFAULT_ITERATIONS = 5


def parse_elapsed(text: str) -> float:
    match = ELAPSED_RE.search(text)
    if not match:
        raise ValueError(f"no elapsed time in:\n{text[-500:]}")
    parts = [float(p) for p in match.group(1).split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def _run_once(cmd: list[str], timeout: float, env: dict[str, str] | None = None) -> dict[str, Any]:
    proc = subprocess.run(
        ["/usr/bin/time", "-v", "timeout", str(timeout), *cmd], capture_output=True, text=True, check=False, env=env, pass_fds=lock_fds()
    )
    if proc.returncode != 0:
        return {"status": "timeout" if proc.returncode == 124 else "error", "returncode": proc.returncode,
                "stderr_tail": proc.stderr[-2000:]}
    run: dict[str, Any] = {
        "status": "ok",
        "elapsed_seconds": parse_elapsed(proc.stderr),
        "max_rss_kb": int(RSS_RE.search(proc.stderr).group(1)),
    }
    for line in proc.stderr.splitlines():
        if line.startswith(BENCH_MARKER):
            probe = json.loads(line[len(BENCH_MARKER):])
            run["operation_seconds"] = probe["elapsed_seconds"]
            run["operation_memory_mb"] = (probe["peak_rss_kb"] - probe["rss_before_kb"]) / 1024
            run["gross_peak_rss_mb"] = probe["peak_rss_kb"] / 1024
    return run


def _stats(values: list[float]) -> tuple[float, float]:
    return sum(values) / len(values), (statistics.stdev(values) if len(values) > 1 else 0.0)


def bench_process(label: str, cmd: list[str], *, iterations: int = DEFAULT_ITERATIONS, timeout: float = 1800.0,
                  warmup: bool = True, log=print, env: dict[str, str] | None = None) -> dict[str, Any]:
    """One untimed warm-up run (primes the page cache for the input file), then ``iterations`` measured runs; ``env`` (optional) replaces the child environment."""
    log(f"=== {label} ===")
    if warmup:
        _run_once(cmd, timeout, env)
    runs: list[dict[str, Any]] = []
    for i in range(iterations):
        result = _run_once(cmd, timeout, env)
        log(f"  run {i + 1}/{iterations}: {result.get('status')} {result.get('elapsed_seconds', '')}")
        runs.append(result)
        if result["status"] != "ok":
            break
    ok = [r for r in runs if r["status"] == "ok"]
    payload: dict[str, Any] = {
        "benchmark": label, "command": cmd, "iterations": iterations, "runs": runs,
        "status": "ok" if len(ok) == iterations else runs[-1]["status"],
        "warmup_run": warmup,
        "memory_method": "gnu_time_whole_process",
    }
    if ok:
        payload["average_seconds"], payload["stdev_seconds"] = _stats([r["elapsed_seconds"] for r in ok])
        payload["times_seconds"] = [r["elapsed_seconds"] for r in ok]
        payload["average_max_rss_kb"] = sum(r["max_rss_kb"] for r in ok) / len(ok)
        payload["measurement_scope"] = "end_to_end"
        if all("operation_seconds" in r for r in ok):
            payload["operation_average_seconds"], payload["operation_stdev_seconds"] = _stats([r["operation_seconds"] for r in ok])
            payload["operation_times_seconds"] = [r["operation_seconds"] for r in ok]
            payload["operation_memory_mb"] = sum(r["operation_memory_mb"] for r in ok) / len(ok)
            payload["gross_max_rss_mb"] = sum(r["gross_peak_rss_mb"] for r in ok) / len(ok)
            payload["memory_method"] = "vmhwm_reset_in_driver"
            payload["measurement_scope"] = "end_to_end_and_operation"
    return payload
