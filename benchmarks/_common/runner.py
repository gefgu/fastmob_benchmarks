"""Child- and parent-side helpers so every harness runs the same two-pass protocol.

Child side: ``child_payload(mode, ...)`` runs the "run" (timing + digest) or "memory" (single-call peak RSS) pass.
Parent side: ``two_pass(...)`` launches the two child processes, enforces the timeout, and ``result_fields``
flattens both into the checkpoint schema used by ``preprocessing`` and ``measures`` (so plotting and tables read
the same field names everywhere). Stdlib-only at import time.
"""

from __future__ import annotations

import hashlib
import inspect
import json
import math
import os
import re
import signal
import subprocess
from collections.abc import Callable
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
from functools import cache
from pathlib import Path
from typing import Any

from benchmarks._common import datasets, measure, metadata
from benchmarks._common.campaign_lock import lock_fds
from benchmarks._common.output import atomic_write_json, smoke_root
from benchmarks._common.process_bench import parse_elapsed

TIME_BIN = Path("/usr/bin/time")
DEFAULT_ITERATIONS = 5
DEFAULT_CHILD_TIMEOUT = 1800
THREAD_LIMIT_ENV = {
    "POLARS_MAX_THREADS": "1",
    "RAYON_NUM_THREADS": "1",
    "OMP_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "NUMEXPR_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
}
MEMORY_METHOD_NAME = "vmhwm_reset_single_call_delta_over_pre_call_rss"
CURRENT_MEMORY_METHODS = {"vmhwm_reset", "psutil_tree_peak_over_pre_call"}
MEMORY_MODES = ("cold", "steady")
JEMALLOC_CONF = "_RJEM_MALLOC_CONF"
STEADY_MEMORY_DECAY = "dirty_decay_ms:0,muzzy_decay_ms:0"
CHECKPOINT_IDENTITY_FIELDS = (
    "code_hash", "data_file_sha256", "iterations_requested", "threads", "data_order",
    "fresh_input_per_call", "timeout_seconds",
)


def add_protocol_args(parser: Any, *, iterations: int = DEFAULT_ITERATIONS) -> None:
    """The protocol's common CLI switches (METHODOLOGY.md sections 3 and 5)."""
    if not any("--iterations" in a.option_strings for a in parser._actions):
        parser.add_argument("--iterations", type=int, default=iterations)
    parser.add_argument(
        "--threads", choices=["default", "1"], default="default",
        help="'1' pins every library to one thread and writes to a *_threads1 results directory.",
    )
    parser.add_argument("--no-fresh-input", action="store_true", help="Reuse one input object across iterations.")


def add_phase_arg(parser: Any) -> None:
    parser.add_argument("--phase", choices=("speed", "memory", "all"), default="all")


def show_case_list(cases: list) -> int:
    print(json.dumps([asdict(case) if is_dataclass(case) else case for case in cases], default=str))
    return 0


def add_pair_arg(parser: Any) -> None:
    parser.add_argument("--pair-seed", type=int, default=42)


def paired_orders(
    orders: tuple[str, ...], seed: int, *case_identity: Any,
) -> list[tuple[str, str | None, int | None]]:
    if set(orders) != {"raw", "sorted"}:
        return [(order, None, None) for order in orders]
    key = json.dumps([seed, *case_identity], separators=(",", ":")).encode()
    first, second = ("sorted", "raw") if hashlib.sha256(key).digest()[-1] & 1 else ("raw", "sorted")
    return [(first, first, 1), (second, first, 2)]


def presorted_kwargs(function: Callable[..., Any], order: str) -> dict[str, bool]:
    if order != "sorted":
        return {}
    try:
        parameters = inspect.signature(function).parameters
    except (TypeError, ValueError):
        return {}
    for flag in ("presorted", "is_sorted"):
        if flag in parameters and parameters[flag].kind in {
            inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY,
        }:
            return {flag: True}
    return {}


def threads_suffix(threads: str) -> str:
    return "" if threads == "default" else f"_threads{threads}"


# ----------------------------------------------------------------------------- child side


def child_payload(
    mode: str,
    call: Callable[[Any], Any],
    *,
    input_value: Any = None,
    iterations: int,
    fresh_input: bool = True,
    packages: list[str],
    rows: int | None = None,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run one pass and return the payload to emit.

    ``call(value)`` is the operation. Closure-style harnesses pass ``input_value=None`` and
    ``fresh_input=False`` (their inputs are captured by the closure); that is recorded in the result.
    """
    provenance = metadata.child_provenance(packages)
    base: dict[str, Any] = {"status": "ok", "rows": rows, "provenance": provenance, **(extra or {})}
    if mode in {"memory", "memory-cold"}:
        base["memory"] = measure.measure_call_memory(
            call, input_value, warm=mode == "memory", fresh_input=fresh_input,
        )
        return base
    times, warmup, output = measure.time_calls(call, input_value, iterations=iterations, fresh_input=fresh_input)
    return {
        **base,
        "times_seconds": times,
        "warmup_seconds": warmup,
        "iterations_completed": len(times),
        "output_digest": measure.output_digest(output),
        "fresh_input_per_call": fresh_input,
        **measure.summarize_times(times),
    }


def error_payload(exc: BaseException) -> dict[str, Any]:
    return {"status": "error", "reason": f"{type(exc).__name__}: {exc}", "rows": 0, "times_seconds": [],
            "iterations_completed": 0, **measure.summarize_times([])}


# ---------------------------------------------------------------------------- parent side


def parse_marker(stdout: str, marker: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(marker):
            return json.loads(line[len(marker):])
    return {}


def parse_heartbeats(stdout: str) -> list[dict[str, Any]]:
    """Recover completed work from stdout after a killed child."""
    records = []
    for line in stdout.splitlines():
        if not line.startswith(measure.HEARTBEAT_MARKER):
            continue
        try:
            event = json.loads(line[len(measure.HEARTBEAT_MARKER):])
        except ValueError:
            continue
        if not isinstance(event, dict) or event.get("event") not in {"load", "warmup", "iteration"}:
            continue
        seconds = event.get("seconds")
        if isinstance(seconds, (float, int)) and math.isfinite(seconds) and seconds >= 0:
            records.append(event)
    return records


def cpu_accounting(stderr: str) -> dict[str, float | None]:
    def read(label: str) -> float | None:
        match = re.search(rf"^\s*{label} time \(seconds\):\s*(\d+(?:\.\d+)?)", stderr, re.MULTILINE)
        return float(match[1]) if match else None

    user = read("User")
    system = read("System")
    try:
        elapsed = parse_elapsed(stderr)
    except ValueError:
        elapsed = None
    ratio = (user + system) / elapsed if user is not None and system is not None and elapsed else None
    return {"user_seconds": user, "system_seconds": system, "elapsed_seconds": elapsed, "cpu_ratio": ratio}


def timing_diagnostics(run: dict[str, Any], threads: str) -> dict[str, Any]:
    child = run.get("child", {})
    accounting = cpu_accounting(run.get("stderr") or "")
    ratio = accounting["cpu_ratio"]
    return {
        **accounting,
        "wall_elapsed_seconds": run.get("wall_elapsed_seconds"),
        "maximum_seconds": child.get("maximum_seconds"),
        "mean_ci95_seconds": child.get("mean_ci95_seconds"),
        "mean_ci_scope": child.get("mean_ci_scope"),
        "not_single_threaded": threads == "1" and ratio is not None and ratio > 1.2,
        "completed_heartbeats": parse_heartbeats(run.get("stdout") or "") if run.get("status") == "timeout" else [],
    }


def monotone_skip(
    prior: list[dict[str, Any]], rungs: list[str], rung: str, *, mode: str | None = None,
) -> dict[str, Any] | None:
    """Find the earliest real timeout among smaller rungs of one case identity."""
    smaller_rungs = rungs[:rungs.index(rung)]
    for previous_rung in smaller_rungs:
        for row in prior:
            if row.get("rung") != previous_rung:
                continue
            statuses = row.get("memory_status")
            status = row.get("status") if mode is None else statuses.get(mode) if isinstance(statuses, dict) else None
            if status == "timeout":
                return {"status": "skipped", "reason": f"censored by timeout at {previous_rung}",
                        "censored_by_rung": previous_rung}
    return None


def prior_ladder_checkpoints(
    manifest: Path, dataset: str, rung: str, order: str, identity: dict[str, Any],
    path_for_rung: Callable[[str, int], Path],
) -> tuple[list[str], list[dict[str, Any]]]:
    """Look up smaller, nested rungs for the same subject and operation."""
    entry = datasets.read_ladder(manifest)["datasets"][dataset]
    rungs = entry["measured_rungs"]
    if rung not in rungs:
        return [rung], []
    prior = []
    for name in rungs[:rungs.index(rung)]:
        record = entry["rungs"][name]
        path = path_for_rung(name, record["rows"])
        old = read_checkpoint(path)
        expected = {**identity, "data_file_sha256": record[order]["sha256"]}
        if checkpoint_state(old, expected, "speed") in {"current", "settled"}:
            prior.append(old)
    return rungs, prior


def add_ladder_args(parser: Any) -> None:
    parser.add_argument("--ladder", type=Path, help="Path to the campaign ladder.json")
    parser.add_argument("--rungs", nargs="+", help="Use materialized user rungs")
    parser.add_argument("--rung", help="One case's rung (child mode)")


def run_child_process(
    cmd: list[str], marker: str, *, timeout: float, env: dict[str, str] | None = None,
    cwd: Path | None = None, use_time: bool = False,
) -> dict[str, Any]:
    if use_time:
        if not TIME_BIN.exists():
            return {"status": "skipped", "reason": "/usr/bin/time not found", "child": {}}
        cmd = [str(TIME_BIN), "-v", *cmd]
    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, pass_fds=lock_fds(),
                            start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()
    match = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    child = parse_marker(stdout, marker)
    out = {"child": child, "returncode": proc.returncode, "stdout": stdout, "stderr": stderr,
           "maximum_rss_kb": int(match.group(1)) if match else None}
    if timed_out:
        return {"status": "timeout", "reason": f"case exceeded timeout of {timeout:g} seconds", **out}
    status = child.get("status", "error" if proc.returncode else "unknown")
    reason = child.get("reason")
    if proc.returncode != 0 and status == "unknown":
        status, reason = "error", stderr.strip()[-500:]
    return {"status": status, "reason": reason, **out}


def child_env(python: Path | None, threads: str, base: dict[str, str] | None = None) -> dict[str, str]:
    env = dict(base if base is not None else os.environ)
    env.pop("CONDA_PREFIX", None)
    if python is not None:
        venv = str(python.parents[1])
        env["VIRTUAL_ENV"] = venv
        env["PATH"] = f"{venv}/bin:{env.get('PATH', '')}"
    if threads == "1":
        env.update(THREAD_LIMIT_ENV)
    return env


def phased_child_env(python: Path, threads: str, mode: str) -> dict[str, str]:
    """Use the shipped allocator for timing and cold memory."""
    env = child_env(python, threads)
    env.pop(JEMALLOC_CONF, None)
    if mode == "memory":
        env[JEMALLOC_CONF] = STEADY_MEMORY_DECAY
    if mode == "run":
        env["LC_ALL"] = "C"
    return env


def two_pass(
    build_cmd: Callable[[str], list[str]], marker: str, *, timeout: float, env: dict[str, str] | None = None,
    cwd: Path | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Run the "run" pass (under GNU time) then, only if it succeeded, the "memory" pass."""
    run = run_child_process(build_cmd("run"), marker, timeout=timeout, env=env, cwd=cwd, use_time=True)
    if run.get("status") != "ok":
        return run, {"status": run.get("status"), "child": {}}
    mem = run_child_process(build_cmd("memory"), marker, timeout=timeout, env=env, cwd=cwd)
    return run, mem


def result_fields(run: dict[str, Any], mem: dict[str, Any], *, threads: str, python: Path | str | None = None) -> dict[str, Any]:
    """Flatten the two passes into the common checkpoint schema."""
    child = run.get("child", {})
    memory = mem.get("child", {}).get("memory") or {}
    process_rss = run.get("maximum_rss_kb")
    delta = memory.get("delta_mb")
    ok = run.get("status") == "ok"
    return {
        "status": run.get("status"),
        "reason": run.get("reason"),
        **timing_diagnostics(run, threads),
        "rows": child.get("rows"),
        "average_seconds": child.get("average_seconds"),
        "stdev_seconds": child.get("stdev_seconds"),
        "minimum_seconds": child.get("minimum_seconds"),
        "warmup_seconds": child.get("warmup_seconds"),
        "iterations_completed": child.get("iterations_completed", 0),
        "times_seconds": child.get("times_seconds", []),
        "output_digest": child.get("output_digest"),
        "process_max_rss_mb": process_rss / 1024 if isinstance(process_rss, int) else None,
        "gross_max_rss_mb": memory.get("peak_rss_mb"),
        "load_baseline_rss_mb": memory.get("rss_before_mb"),
        "operation_rss_delta_mb": delta,
        "operation_memory_mb": delta if ok else None,
        "memory_method": memory.get("method", "unavailable"),
        "memory_status": mem.get("status"),
        "memory_reason": mem.get("reason"),
        "provenance": child.get("provenance"),
        "python_executable": str(python) if python else None,
        "threads": threads,
        "fresh_input_per_call": child.get("fresh_input_per_call"),
    }


def is_current_checkpoint(old: dict[str, Any], *, threads: str, **expected: Any) -> bool:
    """A reusable checkpoint matches the current protocol; extra ``expected`` fields must equal."""
    return (
        old.get("memory_method") in {"vmhwm_reset", "unavailable"}
        and old.get("threads", "default") == threads
        and all(old.get(k) == v for k, v in expected.items())
    )


def checkpoint_path(
    directory: Path, library: str, backend: str | None, env_id: str, case_name: str,
) -> Path:
    """Build a checkpoint path inside the suite's checkpoint directory."""
    subject = f"{library}-{backend}" if backend else library
    return directory / subject / env_id / case_name


def planned_case(args: Any, case: Any, *, name: str, filename: str, source: Path, data_order: str, size: Any) -> dict[str, Any]:
    return {
        "operation": name, "case_file": filename, "library": case.library, "backend": case.backend,
        "order": case.order, "rung": getattr(case, "rung", None), "size": size,
        "data_path": str(source), "data_order": data_order,
        "threads": args.threads, "iterations_requested": args.iterations, "timeout_seconds": args.case_timeout_seconds,
        "fresh_input_per_call": not args.no_fresh_input,
    }


def run_code_hash(source: Path) -> str:
    return os.environ.get("FASTMOB_BENCH_CODE_HASH") or metadata.measurement_code_hash((source.resolve().relative_to(metadata.REPO_ROOT),))


def smoke_resume_interrupt(output_dir: Path, completed_cases: int) -> None:
    count = os.environ.get("FASTMOB_BENCH_SMOKE_INTERRUPT_AFTER")
    if count and completed_cases == int(count) and smoke_root(output_dir) is not None:
        os.kill(os.getpid(), signal.SIGKILL)


@cache
def _input_sha256(path: Path, signature: tuple[int, int, int]) -> str:
    return datasets.file_sha256(path)


def input_sha256(data_file: Path) -> str | None:
    try:
        stat = data_file.stat()
    except FileNotFoundError:
        return None
    return _input_sha256(data_file, (stat.st_ino, stat.st_size, stat.st_mtime_ns))


def checkpoint_identity(args: Any, data_file: Path, data_order: str, code_hash: str) -> dict[str, Any]:
    return {
        "data_file": data_file.name,
        "data_file_sha256": input_sha256(data_file),
        "data_order": data_order,
        "code_hash": code_hash,
        "iterations_requested": args.iterations,
        "timeout_seconds": args.case_timeout_seconds,
        "threads": args.threads,
        "fresh_input_per_call": not args.no_fresh_input,
    }


def read_checkpoint(path: Path) -> dict[str, Any] | None:
    try:
        old = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return old if isinstance(old, dict) else None


def checkpoint_state(old: dict[str, Any] | None, expected: dict[str, Any], phase: str) -> str:
    """Return missing, stale, current (pending), or settled for the requested phase."""
    if old is None:
        return "missing"
    if any(key not in old or key not in expected or old[key] != expected[key] for key in CHECKPOINT_IDENTITY_FIELDS):
        return "stale"
    method = old.get("memory_method")
    if phase != "speed" and method not in CURRENT_MEMORY_METHODS | {None, "pending", "unavailable"}:
        return "stale"
    status = old.get("status")
    if status == "error" and old.get("speed_attempts", 0) < 2:
        return "current"
    if status not in {"ok", "timeout", "skipped", "error"}:
        return "current"
    if phase == "speed" or status != "ok":
        return "settled"
    modes = old.get("memory_status")
    attempts = old.get("memory_attempts", {})
    if isinstance(modes, dict):
        settled = all(memory_mode_settled(modes.get(mode), attempts.get(mode, 0)) for mode in MEMORY_MODES)
    else:
        settled = method in CURRENT_MEMORY_METHODS
    return "settled" if settled else "current"


def memory_mode_settled(status: str | None, attempts: int) -> bool:
    return status in {"ok", "timeout", "skipped", "n/a"} or (status in {"error", "unavailable"} and attempts >= 2)


def run_case_phases(
    path: Path, identity: dict[str, Any], phase: str, *,
    old: dict[str, Any] | None, speed: Callable[[], dict[str, Any]], memory: Callable[[str], dict[str, Any]],
) -> dict[str, Any] | None:
    """Persist speed and each independent memory attempt as soon as they complete."""
    result = old
    speed_settled = checkpoint_state(old, identity, "speed") == "settled"
    if phase in {"speed", "all"} and not speed_settled:
        attempts = old.get("speed_attempts", 0) if old else 0
        result = {
            **speed(), **identity, "speed_attempts": attempts + 1, "phases_done": ["speed"],
            "memory_status": {mode: "pending" for mode in MEMORY_MODES},
            "memory_attempts": {}, "memory_modes": {},
            "measured_with_fastmob_env_id": os.environ.get("FASTMOB_BENCH_FASTMOB_ENV_ID"),
        }
        if result["status"] != "ok":
            result["memory_status"] = dict.fromkeys(MEMORY_MODES, "n/a")
        atomic_write_json(result, path)
        speed_settled = checkpoint_state(result, identity, "speed") == "settled"
    if phase == "speed" or result is None or not speed_settled or result.get("status") != "ok":
        return result

    modes = result.setdefault("memory_modes", {})
    attempts = result.setdefault("memory_attempts", {})
    statuses = result.get("memory_status")
    if not isinstance(statuses, dict):
        statuses = result["memory_status"] = dict.fromkeys(MEMORY_MODES, "pending")
    for mode in MEMORY_MODES:
        if memory_mode_settled(statuses.get(mode), attempts.get(mode, 0)):
            continue
        run = memory(mode)
        reading = run.get("child", {}).get("memory") or {}
        status = run.get("status")
        if status == "ok" and reading.get("method") not in CURRENT_MEMORY_METHODS:
            status = "unavailable"
        if status == "skipped" and not run.get("censored_by_rung"):
            status = "error"
        if status not in {"ok", "timeout", "error", "unavailable", "skipped"}:
            status = "error"
        attempts[mode] = attempts.get(mode, 0) + 1
        statuses[mode] = status
        modes[mode] = {**reading, "status": status, "reason": run.get("reason")}
        for field in ("censored_by_rung", "pair_first", "pair_position", "wall_elapsed_seconds"):
            if field in run:
                modes[mode][field] = run[field]
        if mode == "steady":
            result.update(
                memory_method=reading.get("method") or "unavailable",
                memory_reason=run.get("reason"), operation_memory_mb=reading.get("delta_mb"),
                operation_rss_delta_mb=reading.get("delta_mb"), gross_max_rss_mb=reading.get("peak_rss_mb"),
                load_baseline_rss_mb=reading.get("rss_before_mb"),
            )
        if all(memory_mode_settled(statuses.get(name), attempts.get(name, 0)) for name in MEMORY_MODES):
            result["phases_done"] = ["speed", "memory"]
        atomic_write_json(result, path)
    return result


def supersede_checkpoint(path: Path, directory: Path) -> Path:
    """Archive an obsolete checkpoint under the same suite, retaining its relative path."""
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    destination = directory.parent / "superseded" / timestamp / path.relative_to(directory)
    destination.parent.mkdir(parents=True, exist_ok=True)
    path.rename(destination)
    return destination
