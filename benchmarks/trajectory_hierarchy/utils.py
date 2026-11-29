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
import sys
import time
from pathlib import Path
from typing import Any, Callable

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from benchmarks._common import measure as common_measure  # noqa: E402


def size_label(n_users: int, total_users: int) -> str:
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
            start = time.perf_counter()
            result = func()
            iterations_done.append(time.perf_counter() - start)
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


def write_json(payload: dict[str, Any], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return output_path
