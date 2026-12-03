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
SYS_CPU = Path("/sys/devices/system/cpu")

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


def read_environment_pins(path: Path) -> tuple[str, dict[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    version = re.fullmatch(r"# python (\d+\.\d+)", lines[0] if lines else "")
    if not version:
        raise ValueError(f"{path}: first line must specify '# python X.Y'")
    packages = {}
    for entry in lines[1:]:
        entry = entry.strip()
        if not entry or entry.startswith("#"):
            continue
        pin = re.fullmatch(r"([\w.-]+)==([^\s;]+)", entry)
        if not pin:
            raise ValueError(f"{path}: expected an exact pin, got {entry!r}")
        name = normalize_distribution(pin[1])
        if name in packages:
            raise ValueError(f"{path}: duplicate pin for {name}")
        packages[name] = pin[2]
    return version[1], packages


def verify_environment_pins(
    pins: Path, python_version: str, installed: tuple[tuple[str, str], ...],
) -> None:
    minor, packages = read_environment_pins(pins)
    if ".".join(python_version.split(".")[:2]) != minor:
        raise ValueError(f"{pins}: expected Python {minor}, got {python_version}")
    inventory = dict(installed)
    if len(inventory) != len(installed):
        raise ValueError(f"{pins}: the interpreter exposes conflicting distribution versions")
    missing = sorted(packages.keys() - inventory.keys())
    extra = sorted(inventory.keys() - packages.keys())
    drift = sorted(
        f"{name}: expected {packages[name]}, got {inventory[name]}"
        for name in packages.keys() & inventory.keys() if packages[name] != inventory[name]
    )
    if missing or extra or drift:
        raise ValueError(f"{pins}: missing={missing}, extra={extra}, version drift={drift}")


def preflight_environment(library: str, pins: Path | None = None) -> dict[str, Any]:
    from benchmarks._common.env import resolve_python

    python = resolve_python(library, warn=False)
    if python is None:
        raise ValueError(f"{library}: interpreter not found")
    python_version, installed = interpreter_inventory(python.absolute())
    if pins is not None:
        verify_environment_pins(pins, python_version, installed)
    distribution = "scikit-mobility" if library == "skmob" else library
    return {
        "python": str(python.absolute()), "python_version": python_version,
        "env_id": environment_id(distribution, python_version, installed),
        "versions": dict(installed), "pins": str(pins) if pins else None,
    }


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


def _sysfs_value(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8").strip()
    except OSError:
        return None


def cpu_governor() -> str | None:
    return _sysfs_value(SYS_CPU / "cpu0/cpufreq/scaling_governor")


def cpu_policy_facts(root: Path = SYS_CPU) -> dict[str, Any]:
    governors = {
        path.name: _sysfs_value(path / "cpufreq/scaling_governor")
        for path in sorted(root.glob("cpu[0-9]*")) if re.fullmatch(r"cpu\d+", path.name)
    }
    return {
        "cpu_governors": governors,
        "turbo": {
            "intel_pstate_no_turbo": _sysfs_value(root / "intel_pstate/no_turbo"),
            "cpufreq_boost": _sysfs_value(root / "cpufreq/boost"),
        },
        "smt": _sysfs_value(root / "smt/control"),
    }


def clear_refs_available(path: Path = Path("/proc/self/clear_refs")) -> bool:
    try:
        path.write_text("5", encoding="utf-8")
    except OSError:
        return False
    return True


def thread_environment() -> dict[str, str | None]:
    from benchmarks._common.runner import THREAD_LIMIT_ENV

    return {name: os.environ.get(name) for name in THREAD_LIMIT_ENV}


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
        **cpu_policy_facts(),
        "harness_commit": git_commit(REPO_ROOT),
        "thread_environment": thread_environment(),
    }


