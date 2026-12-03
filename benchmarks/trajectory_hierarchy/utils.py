"""Self-contained timing/reporting helpers for the trajectory_hierarchy benchmark.

Thin wrappers over `benchmarks._common`. trackintel's interpreter has no fastmob installed, so
these scripts import only the stdlib-only `_common` modules and run standalone through each
library's own interpreter.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path
from typing import Any, Callable

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from benchmarks._common import measure as common_measure  # noqa: E402
from benchmarks._common.output import write_json  # noqa: E402,F401  (re-exported)


def user_tier_label(n_users: int, total_users: int) -> str:
    return "full" if n_users >= total_users else f"n{n_users}"


def summarize_times(times: list[float]) -> dict[str, float | None]:
    return common_measure.summarize_times(times)


def run_timed_stage(
    func: Callable[[], Any],
    *,
    iterations: int,
    warmup: bool = True,
) -> tuple[Any, dict[str, Any]]:
    """Time a single pipeline stage (METHODOLOGY.md section 3); return (last result, timing summary).

    `func` takes no arguments -- callers close over whatever inputs the stage needs. Stages consume the previous
    stage's output (expensive to rebuild per call) and none mutates its input, so the input is reused; recorded as
    ``fresh_input_per_call: false``. One untimed warm-up (its duration is ``warmup_seconds``), then ``iterations``
    rounds, mean reported. These stage-timed pipelines measure time only -- no peak memory -- by design: stages run in
    one process, where the allocator would carry earlier stages' memory into later ones.
    """
    if not warmup:
        iterations_done, result = [], None
        for _ in range(iterations):
            start = time.perf_counter_ns()
            result = func()
            iterations_done.append((time.perf_counter_ns() - start) / 1e9)
        return result, {"status": "ok", "times_seconds": iterations_done, "iterations_completed": len(iterations_done),
                        "warmup_seconds": None, "fresh_input_per_call": False, **summarize_times(iterations_done)}
    # the warm-up call's output is returned: stages are deterministic, and it feeds the next stage
    times, warmup_seconds, result = common_measure.time_calls(
        lambda _value: func(), None, iterations=iterations, fresh_input=False
    )
    return result, {
        "status": "ok",
        "times_seconds": times,
        "warmup_seconds": warmup_seconds,
        "iterations_completed": len(times),
        "fresh_input_per_call": False,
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
