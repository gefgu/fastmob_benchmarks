"""Run-provenance collection: CPU, threads, versions, commits (stdlib-only)."""

from __future__ import annotations

import hashlib
import importlib.metadata as importlib_metadata
import json
import os
import platform
import re
import subprocess
import sys
from functools import cache
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
THREAD_ENV_VARS = ("POLARS_MAX_THREADS", "RAYON_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")

ENVIRONMENT_QUERY = """
import importlib.metadata
import json
import sys

print(json.dumps({
    "python_version": sys.version.split()[0],
    "packages": [[dist.metadata["Name"], dist.version]
                 for dist in importlib.metadata.distributions() if dist.metadata["Name"]],
}))
"""


@cache
def interpreter_inventory(python: Path) -> tuple[str, tuple[tuple[str, str], ...]]:
    """Read the target environment without importing any subject library."""
    result = subprocess.run(
        [str(python), "-I", "-c", ENVIRONMENT_QUERY],
        capture_output=True, text=True, timeout=30, check=True,
    )
    inventory = json.loads(result.stdout)
    packages = tuple(sorted({
        (normalize_distribution(name), version) for name, version in inventory["packages"]
    }))
    return inventory["python_version"], packages


def normalize_distribution(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def environment_id(distribution: str, python_version: str, packages: tuple[tuple[str, str], ...]) -> str:
    """Identify one subject independently of the other campaign environments."""
    name = normalize_distribution(distribution)
    versions = dict(packages)
    version = versions.get(name)
    if version is None:
        raise ValueError(f"{name} is not installed in the selected environment")
    requirements = sorted(f"{package}=={value}" for package, value in packages)
    digest = hashlib.sha256("\n".join([python_version, *requirements]).encode()).hexdigest()[:8]
    return f"{name}-{version}+{digest}"


def subject_environment_id(library: str, python: Path) -> str:
    distribution = "scikit-mobility" if library == "skmob" else library
    return environment_id(distribution, *interpreter_inventory(python.absolute()))


def measurement_code_files(
    runners: tuple[Path, ...], root: Path = REPO_ROOT,
) -> tuple[Path, ...]:
    """Return the measurement sources relative to the repository root."""
    files = set(runners)
    for directory in ("benchmarks/_common", "benchmarks/correctness"):
        files.update(
            path.relative_to(root)
            for path in (root / directory).rglob("*")
            if path.is_file() and path.suffix in {".py", ".hpp", ".h", ".cpp", ".cc"}
            and path.name != "results_export.py"
            and not any(part == "tests" for part in path.relative_to(root).parts)
            and not path.name.startswith("test_")
        )
    return tuple(sorted(files))


def measurement_code_hash(runners: tuple[Path, ...], root: Path = REPO_ROOT) -> str:
    digest = hashlib.sha256()
    for path in measurement_code_files(runners, root):
        digest.update(path.as_posix().encode() + b"\0")
        digest.update(hashlib.sha256((root / path).read_bytes()).digest())
    return digest.hexdigest()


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


