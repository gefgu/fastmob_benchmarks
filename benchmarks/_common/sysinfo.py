"""Host description used for result-directory labels (stdlib only). See also ``metadata.host_provenance``."""

from __future__ import annotations

import os
import platform
import re
from pathlib import Path
from typing import Any

from benchmarks._common import env


def detect_cpu_info() -> dict[str, Any]:
    """``{"model", "cores" (logical), "vendor_slug"}`` from /proc/cpuinfo, with a portable fallback."""
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {"model": platform.machine() or "unknown", "cores": os.cpu_count() or 1, "vendor_slug": "unknown"}
    model = ""
    for line in text.splitlines():
        if re.match(r"model name\s*:", line, re.IGNORECASE):
            model = line.split(":", 1)[1].strip()
            break
    if not model:
        model = platform.machine() or "unknown"
    cores = text.count("\nprocessor\t:") + (1 if text.startswith("processor\t:") else 0) or (os.cpu_count() or 1)
    vendor = "intel" if "intel" in model.lower() else "amd" if "amd" in model.lower() else "unknown"
    return {"model": model, "cores": cores, "vendor_slug": vendor}


def cpu_slug(cpu_info: dict[str, Any]) -> str:
    """``intel_xeon_silver_4316_40c`` (no interpreter tag)."""
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu_info["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"{normalized}_{cpu_info['cores']}c"


def build_env_slug(cpu_info: dict[str, Any] | None = None, *, library: str = "fastmob", threads: str = "default") -> str:
    """``py313_intel_xeon_silver_4316_40c`` (+ ``_threads1``): the results-directory label for this host.

    The ``pyXYZ`` tag is the interpreter ``library`` is actually measured with (``env.python_tag``), not the driver's.
    """
    suffix = "" if threads == "default" else f"_threads{threads}"
    return f"{env.python_tag(library)}_{cpu_slug(cpu_info or detect_cpu_info())}{suffix}"
