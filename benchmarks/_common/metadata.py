"""Run-provenance collection: CPU, threads, versions, commits (stdlib-only)."""

from __future__ import annotations

import importlib.metadata as importlib_metadata
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
THREAD_ENV_VARS = ("POLARS_MAX_THREADS", "RAYON_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")


def git_commit(path: Path) -> str | None:
    try:
        out = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=10, check=False)
        dirty = subprocess.run(["git", "-C", str(path), "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True, timeout=10, check=False)
    except (OSError, subprocess.SubprocessError):
        return None
    if out.returncode != 0:
        return None
    return out.stdout.strip() + ("+dirty" if dirty.stdout.strip() else "")


def physical_cores() -> int | None:
    """Distinct (physical id, core id) pairs from /proc/cpuinfo."""
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    pairs, phys, core = set(), None, None
    for line in text.splitlines() + [""]:
        if not line.strip():
            if core is not None:
                pairs.add((phys, core))
            phys = core = None
        elif line.startswith("physical id"):
            phys = line.split(":", 1)[1].strip()
        elif line.startswith("core id"):
            core = line.split(":", 1)[1].strip()
    return len(pairs) or None


def cpu_governor() -> str | None:
    try:
        return Path("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor").read_text().strip()
    except OSError:
        return None


def thread_environment() -> dict[str, str | None]:
    return {name: os.environ.get(name) for name in THREAD_ENV_VARS}


def package_versions(names: list[str]) -> dict[str, str | None]:
    versions: dict[str, str | None] = {}
    for name in names:
        try:
            versions[name] = importlib_metadata.version(name)
        except importlib_metadata.PackageNotFoundError:
            versions[name] = None
    return versions


def editable_source_commit(name: str) -> str | None:
    """Git commit of an editable/path install (PEP 610 ``direct_url.json``), if any."""
    try:
        dist = importlib_metadata.distribution(name)
        raw = dist.read_text("direct_url.json")
        if not raw:
            return None
        url = json.loads(raw).get("url", "")
        if url.startswith("file://"):
            return git_commit(Path(url[len("file://"):]))
    except (importlib_metadata.PackageNotFoundError, ValueError, OSError):
        pass
    return None


def child_provenance(package_names: list[str]) -> dict[str, Any]:
    """What a benchmark child knows about the interpreter it actually runs in."""
    return {
        "python_version": sys.version.split()[0],
        "python_executable": sys.executable,
        "versions": package_versions(package_names),
        "source_commits": {n: c for n in package_names if (c := editable_source_commit(n))},
        "thread_environment": thread_environment(),
    }


def host_provenance(cpu_model: str | None = None) -> dict[str, Any]:
    """Host-level facts recorded once per run payload."""
    return {
        "platform": platform.platform(),
        "cpu_model": cpu_model,
        "logical_cores": os.cpu_count(),
        "physical_cores": physical_cores(),
        "cpu_governor": cpu_governor(),
        "harness_commit": git_commit(REPO_ROOT),
        "thread_environment": thread_environment(),
    }


