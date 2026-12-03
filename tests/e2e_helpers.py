"""Shared helpers for the end-to-end runner tests (parent ``main([...])`` -> child processes -> checkpoint JSON)."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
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
    assert set(prov["thread_environment"]) == {
        "POLARS_MAX_THREADS", "RAYON_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
    }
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
