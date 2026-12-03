"""Shared helpers for the end-to-end runner tests (parent ``main([...])`` -> child processes -> checkpoint JSON)."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from itertools import count
from pathlib import Path
from types import SimpleNamespace
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Fields every two-pass checkpoint must carry (METHODOLOGY.md sections 3, 4, 7, 8).
PROTOCOL_FIELDS = (
    "status", "average_seconds", "stdev_seconds", "minimum_seconds", "warmup_seconds", "times_seconds",
    "iterations_completed", "output_digest", "operation_memory_mb", "gross_max_rss_mb", "load_baseline_rss_mb",
    "memory_method", "provenance", "threads", "fresh_input_per_call",
)


def stub_clock(monkeypatch, module):
    """Replace only the runner's clock with deterministic ticks."""
    ticks = count(step=100_000_000)
    timer = SimpleNamespace(**vars(module.time))
    timer.perf_counter_ns = lambda: next(ticks)
    timer.monotonic = lambda: next(ticks) / 1e9
    monkeypatch.setattr(module, "time", timer)


def stub_peak_rss(monkeypatch, module):
    def fake_peak(call):
        call()
        return {"method": "vmhwm_reset", "rss_before_mb": 40.0, "peak_rss_mb": 48.0, "delta_mb": 8.0}

    monkeypatch.setattr(module, "measure_peak_rss", fake_peak)


def stub_two_pass(monkeypatch, *, rows: int, fresh_input: bool, **extras: Any):
    """Feed synthetic timing and memory records through a runner's parent path."""
    from benchmarks._common import runner

    def fake(build_cmd, marker, *, env=None, **kwargs):
        argv = build_cmd("run")
        iterations = int(argv[argv.index("--iterations") + 1])
        thread_env = {key: (env or {}).get(key) for key in runner.THREAD_LIMIT_ENV}
        child = {
            "rows": rows, "average_seconds": 0.5, "stdev_seconds": 0.0, "minimum_seconds": 0.5,
            "warmup_seconds": 0.5, "iterations_completed": iterations, "times_seconds": [0.5] * iterations,
            "output_digest": {"kind": "table", "rows": rows}, "fresh_input_per_call": fresh_input,
            "provenance": {"python_version": "fixture", "versions": {"fastmob": "1"}, "thread_environment": thread_env},
            **extras,
        }
        memory = {"method": "vmhwm_reset", "rss_before_mb": 40.0, "peak_rss_mb": 48.0, "delta_mb": 8.0}
        return {"status": "ok", "child": child}, {"status": "ok", "child": {"memory": memory}}

    monkeypatch.setattr(runner, "two_pass", fake)


def load_module(relative: str, name: str):
    """Import a runner script by path under a private module name (the scripts are not packages)."""
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def read_checkpoints(directory: Path) -> dict[str, dict[str, Any]]:
    return {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in sorted(Path(directory).rglob("*.json"))}


def assert_protocol_checkpoint(ck: dict[str, Any], *, iterations: int = 1, threads: str = "default", memory: bool = True) -> None:
    """One ``status: ok`` checkpoint written by the current two-pass protocol."""
    from benchmarks._common.runner import THREAD_LIMIT_ENV

    missing = [field for field in PROTOCOL_FIELDS if field not in ck]
    assert not missing, f"checkpoint lacks {missing}: {sorted(ck)}"
    assert ck["status"] == "ok", (ck.get("reason"), (ck.get("stderr") or "")[-400:])
    assert ck["iterations_completed"] == iterations == len(ck["times_seconds"])
    assert ck["average_seconds"] > 0
    assert ck["average_seconds"] == sum(ck["times_seconds"]) / len(ck["times_seconds"])  # the mean, never the minimum
    assert ck["minimum_seconds"] <= ck["average_seconds"]
    assert ck["warmup_seconds"] is not None and ck["warmup_seconds"] >= 0
    assert ck["threads"] == threads
    digest = ck["output_digest"]
    assert isinstance(digest, dict) and digest.get("kind") is not None, digest
    prov = ck["provenance"]
    assert prov["python_version"] and prov["versions"], prov
    assert set(prov["thread_environment"]) == set(THREAD_LIMIT_ENV)
    if threads == "1":
        assert set(prov["thread_environment"].values()) == {"1"}
    if memory:
        assert ck["memory_method"] == "vmhwm_reset", ck["memory_method"]  # "unavailable" would mean no kernel reset
        assert isinstance(ck["operation_memory_mb"], (int, float)) and ck["operation_memory_mb"] >= 0
        assert ck["gross_max_rss_mb"] >= ck["load_baseline_rss_mb"] > 0


def table_text(directory: Path, suffixes=(".tex", ".csv")) -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted(Path(directory).rglob("*")) if p.suffix in suffixes)


def assert_no_full_sentinel(text: str) -> None:
    """No raw ``-1`` size (the ``FULL_SIZE`` sentinel) may leak into a table or caption."""
    assert text.strip(), "no table text"
    assert not re.search(r"(^|[^\d.])-1(\s|\\|,|$)", text, re.MULTILINE), text
    assert "at -1" not in text
