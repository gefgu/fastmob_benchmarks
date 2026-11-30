"""Resolve which interpreter runs each library's benchmark child process."""

from __future__ import annotations

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# library -> environment variable stem (``$<STEM>_PYTHON`` overrides everything)
_LIBRARY_STEMS: dict[str, str] = {
    "fastmob": "FASTMOB",
    "skmob": "SKMOB",
    "movingpandas": "MOVINGPANDAS",
    "ptrail": "PTRAIL",
    "humobi": "HUMOBI",
    "trackintel": "TRACKINTEL",
    "transbigdata": "TRANSBIGDATA",
    "pymove": "PYMOVE",
    "tracktable": "TRACKTABLE",
    "sparkmobility": "SPARKMOBILITY",
}


def resolve_python(library: str, *, warn: bool = True) -> Path | None:
    """Return the interpreter for ``library`` or ``None`` when none exists.

    Order: ``$<LIB>_PYTHON`` (an interpreter path), then the in-repo environment:
    ``<repo>/.venv/bin/python`` for fastmob (created by ``scripts/setup_env.sh``) and
    ``<repo>/.venvs/<library>/bin/python`` for comparison libraries (created by
    ``scripts/setup_benchmark_env.sh``). ``warn`` is kept for call-site compatibility.
    """
    stem = _LIBRARY_STEMS.get(library, library.upper())
    explicit = os.environ.get(f"{stem}_PYTHON")
    if explicit and Path(explicit).exists():
        return Path(explicit)
    venv = REPO_ROOT / ".venv" if library == "fastmob" else REPO_ROOT / ".venvs" / library
    candidate = venv / "bin" / "python"
    return candidate if candidate.exists() else None


def python_tag(library: str = "fastmob") -> str:
    """``py313``-style tag of the interpreter ``library`` is actually measured with (not the driver's)."""
    import subprocess

    python = resolve_python(library, warn=False)
    if python is not None:
        try:
            out = subprocess.run(
                [str(python), "-c", "import sys; print(f'{sys.version_info[0]}{sys.version_info[1]}')"],
                capture_output=True, text=True, timeout=30, check=True,
            )
            return f"py{out.stdout.strip()}"
        except (OSError, subprocess.SubprocessError):
            pass
    return f"py{sys.version_info.major}{sys.version_info.minor}"


def host_slug(library: str = "fastmob", threads: str = "default") -> str:
    """``py313_intel_xeon_silver_4316_40c`` (+ ``_threads1``): the results-directory label for this host."""
    import re

    model, cores = "unknown", os.cpu_count() or 1
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            if re.match(r"model name\s*:", line, re.IGNORECASE):
                model = line.split(":", 1)[1].strip()
                break
        cores = text.count("\nprocessor\t:") + (1 if text.startswith("processor\t:") else 0) or cores
    except OSError:
        pass
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", model, flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    suffix = "" if threads == "default" else f"_threads{threads}"
    return f"{python_tag(library)}_{normalized}_{cores}c{suffix}"
