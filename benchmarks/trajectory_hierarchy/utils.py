"""Self-contained timing/reporting helpers for the trajectory_hierarchy benchmark.

Modeled on fastmob's own `benchmarks/utils.py` (`run_timed_call`, `summarize_times`,
`write_json`) but copied locally rather than cross-imported: trackintel's `.venv` has no
fastmob installed, and `fastmob_nightly/.venv` isn't guaranteed to have this repo's other
libraries either. Every benchmark script in this repo is meant to run standalone through its
own library's interpreter (see `../jump_lengths/analyze_results.py`'s "no special deps beyond
stdlib" convention).
"""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Callable


def size_label(n_users: int, total_users: int) -> str:
    return "full" if n_users >= total_users else f"n{n_users}"


def summarize_times(times: list[float]) -> dict[str, float | None]:
    if not times:
        return {"average_seconds": None, "minimum_seconds": None}
    return {"average_seconds": sum(times) / len(times), "minimum_seconds": min(times)}


def run_timed_stage(
    func: Callable[[], Any],
    *,
    iterations: int,
    warmup: bool = True,
) -> tuple[Any, dict[str, Any]]:
    """Time a single pipeline stage; return (last result, timing summary).

    `func` takes no arguments -- callers close over whatever inputs the stage
    needs (e.g. `lambda: pfs.generate_staypoints(**kwargs)`). Unlike
    fastmob's `run_timed_call`, there is no `make_input` factory: hierarchy
    stages consume the previous stage's *output* object, which is expensive
    to rebuild from scratch per iteration, so the same input object is reused
    across iterations (safe here since every stage returns a new object
    rather than mutating its input in place).
    """
    if warmup:
        func()

    times: list[float] = []
    result: Any = None
    for _ in range(iterations):
        start = time.perf_counter()
        result = func()
        times.append(time.perf_counter() - start)

    return result, {
        "status": "ok",
        "times_seconds": times,
        "iterations_completed": len(times),
        **summarize_times(times),
    }


def error_stage(reason: str) -> dict[str, Any]:
    return {
        "status": "error",
        "reason": reason,
        "times_seconds": [],
        "iterations_completed": 0,
        **summarize_times([]),
    }


def write_json(payload: dict[str, Any], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return output_path
