"""Timing, peak-memory and output-digest primitives shared by every harness.

Protocol (see METHODOLOGY.md): one fresh child process per case; the operation
alone is timed after one untimed warm-up on a fresh input copy per call; peak
memory is a separate single-call pass using the kernel's resettable RSS
high-water mark, so there is no baseline subtraction and nothing is clamped.
"""

from __future__ import annotations

import copy
import gc
import json
import math
import random
import statistics
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

_STATUS = Path("/proc/self/status")
_CLEAR_REFS = Path("/proc/self/clear_refs")
HEARTBEAT_MARKER = "__FASTMOB_HEARTBEAT__="
BOOTSTRAP_RESAMPLES = 10_000
BOOTSTRAP_SEED = 42


def _status_kb(field: str) -> int | None:
    try:
        for line in _STATUS.read_text().splitlines():
            if line.startswith(field + ":"):
                return int(line.split()[1])
    except (OSError, ValueError):
        pass
    return None


def current_rss_kb() -> int | None:
    return _status_kb("VmRSS")


def peak_rss_kb() -> int | None:
    return _status_kb("VmHWM")


def reset_peak_rss() -> bool:
    """Reset VmHWM to the current RSS (Linux ``clear_refs`` = 5). False if unsupported."""
    try:
        _CLEAR_REFS.write_text("5")
        return True
    except OSError:
        return False


def release_freed_memory() -> None:
    """Ask glibc to return freed heap to the OS so a prior warm-up cannot pre-pay the measured call's allocations."""
    try:
        import ctypes

        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):
        pass


def measure_peak_rss(call: Callable[[], Any]) -> dict[str, Any]:
    """Peak RSS of one ``call()``, relative to the RSS just before it.

    Returns ``rss_before_mb``, ``peak_rss_mb`` (gross, includes the loaded input)
    and ``delta_mb`` (= peak - before; never clamped, may be ~0 for calls that
    allocate nothing resident). When the kernel cannot reset the high-water
    mark every value is ``None`` and ``method`` says why -- no silent fallback.
    """
    gc.collect()
    release_freed_memory()
    before = current_rss_kb()
    if not reset_peak_rss() or before is None:
        call()
        return {"method": "unavailable", "rss_before_mb": None, "peak_rss_mb": None, "delta_mb": None}
    call()
    peak = peak_rss_kb()
    if peak is None:
        return {"method": "unavailable", "rss_before_mb": None, "peak_rss_mb": None, "delta_mb": None}
    return {
        "method": "vmhwm_reset",
        "rss_before_mb": before / 1024,
        "peak_rss_mb": peak / 1024,
        "delta_mb": (peak - before) / 1024,
    }


def fresh_copy(value: Any) -> Any:
    """An independent copy of a benchmark input, made outside the timer."""
    if isinstance(value, tuple):
        return tuple(fresh_copy(v) for v in value)
    if isinstance(value, list):
        return [fresh_copy(v) for v in value]
    if hasattr(value, "clone") and type(value).__module__.startswith("polars"):
        return value.clone()
    if hasattr(value, "copy") and type(value).__module__.split(".")[0] in {"pandas", "skmob", "ptrail", "geopandas"}:
        return value.copy()
    return copy.deepcopy(value)


def measure_call_memory(
    call: Callable[[Any], Any], input_value: Any, *, warm: bool, fresh_input: bool = True,
) -> dict[str, Any]:
    """Measure one call with a new input and an optional untimed warm-up."""
    if warm:
        call(fresh_copy(input_value) if fresh_input else input_value)
    target = fresh_copy(input_value) if fresh_input else input_value
    return measure_peak_rss(lambda: call(target))


def summarize_times(times: list[float]) -> dict[str, Any]:
    """Mean/SD/min/max of per-iteration seconds (mean is the reported figure)."""
    if not times:
        return {"average_seconds": None, "minimum_seconds": None, "stdev_seconds": None,
                "maximum_seconds": None, "mean_ci95_seconds": None, "n": 0}
    ci = bootstrap_mean_ci(times)
    return {
        "average_seconds": sum(times) / len(times),
        "minimum_seconds": min(times),
        "maximum_seconds": max(times),
        "stdev_seconds": statistics.stdev(times) if len(times) > 1 else 0.0,
        "mean_ci95_seconds": ci,
        "mean_ci_scope": "within-process",
        "n": len(times),
    }


def bootstrap_mean_ci(times: list[float]) -> list[float]:
    if len(times) == 1:
        return [times[0], times[0]]
    rng = random.Random(BOOTSTRAP_SEED)
    n = len(times)
    means = sorted(sum(rng.choices(times, k=n)) / n for _ in range(BOOTSTRAP_RESAMPLES))

    def percentile(fraction: float) -> float:
        index = fraction * (len(means) - 1)
        lo = int(index)
        return means[lo] + (means[lo + 1] - means[lo]) * (index - lo)

    return [percentile(0.025), percentile(0.975)]


def emit_heartbeat(event: str, seconds: float) -> None:
    print(HEARTBEAT_MARKER + json.dumps({"event": event, "seconds": seconds}), flush=True)


def time_calls(
    call: Callable[[Any], Any],
    input_value: Any,
    *,
    iterations: int,
    fresh_input: bool = True,
    heartbeat: Callable[[str, float], None] | None = None,
) -> tuple[list[float], float, Any]:
    """Warm up once, then time ``iterations`` calls. Returns (times, warmup_seconds, warmup_output).

    Each call gets its own input copy built *before* the timer starts, so a
    library that mutates or caches state on its input cannot speed up later
    iterations. ``warmup_seconds`` is the first (cold) call and is reported
    separately, never mixed into the mean.
    """
    first = fresh_copy(input_value) if fresh_input else input_value
    start = time.perf_counter_ns()
    output = call(first)
    warmup = (time.perf_counter_ns() - start) / 1e9
    if heartbeat:
        heartbeat("warmup", warmup)
    del first
    times: list[float] = []
    for _ in range(iterations):
        value = fresh_copy(input_value) if fresh_input else input_value
        gc.collect()
        start = time.perf_counter_ns()
        call(value)
        times.append((time.perf_counter_ns() - start) / 1e9)
        if heartbeat:
            heartbeat("iteration", times[-1])
        del value
    return times, warmup, output


def _round_sig(value: float, digits: int = 6) -> float:
    if value == 0 or not math.isfinite(value):
        return value
    return round(value, digits - 1 - math.floor(math.log10(abs(value))))


def _nansum(values: Any) -> float:
    import numpy as np

    return float(np.nansum(values))


def output_digest(obj: Any) -> dict[str, Any]:
    """A small, library-neutral fingerprint of an operation's output.

    ``rows`` is comparable across libraries whenever ``kind`` is ``table`` for
    both; ``numeric_sum`` (6 significant digits) is informative when column
    sets match. Anything exotic degrades to ``kind="other"`` with only a type.
    """
    module = type(obj).__module__.split(".")[0]
    try:
        if module in {"pandas", "skmob", "ptrail", "geopandas"} and hasattr(obj, "select_dtypes"):
            numeric = obj.select_dtypes("number")
            values = numeric.to_numpy(dtype="float64", na_value=float("nan")) if numeric.shape[1] else None
            total = float(_nansum(values)) if values is not None else 0.0
            return {"kind": "table", "rows": len(obj), "columns": int(obj.shape[1]),
                    "numeric_sum": _round_sig(total), "type": type(obj).__name__}
        if module == "polars" and hasattr(obj, "select"):
            import polars as pl

            numeric = obj.select(pl.selectors.numeric()) if hasattr(obj, "columns") else None
            total = 0.0
            if numeric is not None:
                for col in numeric.columns:
                    s = numeric[col].cast(pl.Float64).drop_nans().drop_nulls().sum()
                    total += float(s or 0.0)
            return {"kind": "table", "rows": int(obj.height), "columns": int(obj.width),
                    "numeric_sum": _round_sig(total), "type": type(obj).__name__}
        if module == "pandas" and hasattr(obj, "dropna"):  # Series
            return {"kind": "table", "rows": len(obj), "columns": 1, "type": type(obj).__name__}
        if isinstance(obj, (int, float)):
            return {"kind": "scalar", "value": _round_sig(float(obj)), "type": type(obj).__name__}
        if hasattr(obj, "__len__"):
            return {"kind": "other", "length": len(obj), "type": type(obj).__name__}
    except Exception as exc:  # noqa: BLE001 - a digest must never fail a benchmark
        return {"kind": "other", "type": type(obj).__name__, "digest_error": f"{type(exc).__name__}: {exc}"}
    return {"kind": "other", "type": type(obj).__name__}


def digests_disagree(reference: dict[str, Any] | None, other: dict[str, Any] | None) -> bool:
    """True only when both digests are comparable tables and their row counts differ."""
    if not reference or not other:
        return False
    if reference.get("kind") != "table" or other.get("kind") != "table":
        return False
    return reference.get("rows") != other.get("rows")


# ---------------------------------------------------------------------------- factory-style rounds
# For the engines (legacy speed suites, privacy, generative models) that already build a fresh input per call.


def timed_rounds(
    call: Callable[[Any], Any],
    make_input: Callable[[], Any],
    *,
    iterations: int,
    sleep_seconds: float = 0.0,
    before: Callable[[], None] | None = None,
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    """Warm up once, then ``iterations`` timed calls, each on ``make_input()`` built outside the timer."""
    if before:
        before()
    log("    Warming up...")
    value = make_input()
    start = time.perf_counter_ns()
    output = call(value)
    warmup = (time.perf_counter_ns() - start) / 1e9
    del value
    times: list[float] = []
    for i in range(iterations):
        if sleep_seconds:
            time.sleep(sleep_seconds)
        value = make_input()
        if before:
            before()
        gc.collect()
        start = time.perf_counter_ns()
        call(value)
        times.append((time.perf_counter_ns() - start) / 1e9)
        del value
        log(f"    Round {i + 1}: {times[-1]:.4f} seconds")
    summary = summarize_times(times)
    if times:
        log(f"    Average Time: {summary['average_seconds']:.4f} s")
    return {
        "status": "ok",
        "times_seconds": times,
        "warmup_seconds": warmup,
        "iterations_completed": len(times),
        "output_digest": output_digest(output),
        "fresh_input_per_call": True,
        **summary,
    }


def memory_rounds(
    call: Callable[[Any], Any],
    make_input: Callable[[], Any],
    *,
    sleep_seconds: float = 0.0,
    before: Callable[[], None] | None = None,
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    """One warm-up, then ONE measured call (peak-RSS increase). Repeating in-process would let the allocator hide later calls."""
    if sleep_seconds:
        time.sleep(sleep_seconds)
    if before:
        before()
    call(make_input())  # untracked warm-up
    target = make_input()
    if before:
        before()
    peak = measure_peak_rss(lambda: call(target))
    delta = peak["delta_mb"]
    log(f"    Peak RSS increase: {delta if delta is None else round(delta, 4)} MB ({peak['method']})")
    values = [] if delta is None else [delta]
    return {
        "status": "ok",
        "peak_memory_mb": values,
        "current_memory_mb": [],
        "iterations_completed": len(values),
        "average_peak_memory_mb": delta,
        "minimum_peak_memory_mb": delta,
        "maximum_peak_memory_mb": delta,
        "operation_memory_mb": delta,
        "gross_max_rss_mb": peak["peak_rss_mb"],
        "load_baseline_rss_mb": peak["rss_before_mb"],
        "memory_method": peak["method"],
    }


def measure_tree_peak_rss(call: Callable[[], Any], *, interval: float = 0.02) -> dict[str, Any]:
    """Peak summed RSS over this process *and all descendants* during one call, relative to the pre-call sum.

    For subjects whose memory lives in child processes (a Spark JVM is a grandchild), where the per-process
    kernel counter of ``measure_peak_rss`` cannot see it. Sampled with psutil, so short spikes between samples can
    be missed; ``method`` says ``psutil_tree_peak_over_pre_call``.
    """
    import threading

    import psutil

    gc.collect()
    release_freed_memory()
    root = psutil.Process()

    def tree_kb() -> int:
        total = 0
        try:
            for proc in [root, *root.children(recursive=True)]:
                try:
                    total += proc.memory_info().rss
                except psutil.Error:
                    pass
        except psutil.Error:
            pass
        return total // 1024

    before = tree_kb()
    peak = [before]
    stop = threading.Event()

    def sample() -> None:
        while not stop.is_set():
            peak[0] = max(peak[0], tree_kb())
            stop.wait(interval)

    thread = threading.Thread(target=sample, daemon=True)
    thread.start()
    try:
        call()
    finally:
        stop.set()
        thread.join(timeout=2)
        peak[0] = max(peak[0], tree_kb())
    return {
        "method": "psutil_tree_peak_over_pre_call",
        "rss_before_mb": before / 1024,
        "peak_rss_mb": peak[0] / 1024,
        "delta_mb": (peak[0] - before) / 1024,
    }
