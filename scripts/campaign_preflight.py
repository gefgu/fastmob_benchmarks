"""Read-only host, environment, and input checks for the Wave 1 driver."""

from __future__ import annotations

import os
import re
import shutil
import sys
import time
from pathlib import Path

from benchmarks._common import datasets, env, metadata
from benchmarks._common.output import atomic_write_json

COMPARISONS = ("humobi", "movingpandas", "ptrail", "pymove", "skmob", "trackintel", "tracktable", "transbigdata")
# Inputs whose size sets the RAM and disk requirement (the campaign reads or copies these in full).
RESOURCE_INPUTS = ("geolife_sorted_full.csv", "geolife_unsorted_full.csv", "brightkite_users_full.csv")
# The largest peak gross RSS in the published Wave 1 export (PTRAIL outlier_hampel on the 1.15 GB GeoLife
# file, 10.8 GiB) is 9.9 times the largest input. The factor doubles that. The correctness pass and the
# ladder build are not separately measured.
RAM_PER_LARGEST_INPUT_BYTE = 20
# A margin for the ladder copies, checkpoints and correctness outputs, not a measurement.
DISK_PER_INPUT_BYTE = 10
LOAD_SECONDS = 60
CPU_LIMIT_PERCENT = 5


class PreflightError(RuntimeError):
    pass


def memory_available(proc: Path = Path("/proc")) -> int:
    for line in (proc / "meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) * 1024
    raise PreflightError("MemAvailable is absent from /proc/meminfo")


def proc_snapshot(proc: Path) -> dict[tuple[int, int], tuple[int, int, str]]:
    result = {}
    for path in proc.glob("[0-9]*/stat"):
        try:
            line = path.read_text()
            pid, _, name_and_stats = line.partition(" (")
            name, _, stats = name_and_stats.rpartition(") ")
            fields = stats.split()
            result[int(pid), int(fields[19])] = (int(fields[11]) + int(fields[12]), int(fields[1]), name)
        except (OSError, ValueError, IndexError):
            continue
    return result


def sample_cpu_load(
    seconds: int = LOAD_SECONDS, proc: Path = Path("/proc"), owner_pid: int | None = None,
) -> list[dict]:
    owner_pid = owner_pid or os.getpid()
    previous = proc_snapshot(proc)
    consumed = {}
    start = time.monotonic()
    for _ in range(seconds):
        time.sleep(1)
        current = proc_snapshot(proc)
        excluded = {owner_pid}
        while True:
            descendants = {pid for (pid, _), (_, parent, _) in current.items() if parent in excluded}
            if descendants <= excluded:
                break
            excluded.update(descendants)
        for key, (ticks, _, name) in current.items():
            if key[0] in excluded:
                continue
            earlier = previous.get(key, (0, 0, ""))[0]
            total = consumed.get(key, (0, ""))[0] + max(0, ticks - earlier)
            consumed[key] = (total, name)
        previous = current
    wall_ticks = (time.monotonic() - start) * os.sysconf("SC_CLK_TCK")
    return sorted(
        [{"pid": pid, "command": name, "cpu_percent": round(100 * ticks / wall_ticks, 3)}
         for (pid, _), (ticks, name) in consumed.items() if ticks or "vllm" in name.casefold() or "enginecore" in name.casefold()],
        key=lambda row: (-row["cpu_percent"], row["pid"]),
    )


def split_foreign_load(sample: list[dict], ignored: set[str]) -> tuple[list[dict], list[dict]]:
    """Split processes above the CPU limit into those that fail the gate and those the owner named as ignorable."""
    over = [row for row in sample if row["cpu_percent"] > CPU_LIMIT_PERCENT]
    named = lambda row: any(row["command"].startswith(name[:-1]) if name.endswith("*") else row["command"] == name for name in ignored)
    return [row for row in over if not named(row)], [row for row in over if named(row)]


def _cpu_model(proc: Path = Path("/proc")) -> str | None:
    match = re.search(r"^model name\s*:\s*(.+)$", (proc / "cpuinfo").read_text(), re.MULTILINE)
    return match[1] if match else None


def environment_facts(fastmob_version: str, repo: Path = datasets.REPO_ROOT) -> tuple[dict, dict]:
    metadata.interpreter_inventory.cache_clear()
    facts, errors = {}, {}
    for library in ("fastmob", *COMPARISONS):
        pins = None if library == "fastmob" else repo / "benchmarks" / "environments" / f"{library}.txt"
        marker = repo / ".venvs" / library / ".complete"
        try:
            row = metadata.preflight_environment(library)
            facts[library] = {**row, "pins": str(pins) if pins else None,
                              "build_complete": marker.is_file() if pins else None}
            if pins:
                if not marker.is_file():
                    raise ValueError(f"environment setup marker absent: {marker}")
                metadata.verify_environment_pins(pins, row["python_version"], tuple(row["versions"].items()))
            elif row["versions"].get("fastmob") != fastmob_version:
                raise ValueError(f"expected fastmob {fastmob_version}, got {row['versions'].get('fastmob')}")
        except (ValueError, OSError) as exc:
            errors[library] = str(exc)
        except Exception as exc:
            errors[library] = f"{type(exc).__name__}: {exc}"
    return facts, errors


def verify_full_manifest(data_dir: Path) -> None:
    missing = [str(path) for path in (*datasets.expected_files("full", data_dir=data_dir), *datasets.expected_repo_files("full"))
               if not path.is_file()]
    if missing:
        raise PreflightError("full manifest inputs missing: " + ", ".join(missing))
    for entry in datasets.sources(manual=False):
        source = data_dir / "raw" / entry["filename"]
        if not source.is_file():
            raise PreflightError(f"manifest download missing: {source}")
        if datasets.file_sha256(source) != entry["sha256"]:
            raise PreflightError(f"manifest download checksum mismatch: {source}")


def resource_requirements(data_dir: Path) -> dict[str, int]:
    """RAM and disk bytes required for the inputs present under ``data_dir``."""
    sizes = [path.stat().st_size for name in RESOURCE_INPUTS if (path := data_dir / name).is_file()]
    if not sizes:
        raise PreflightError(f"cannot size the resource requirement: no campaign input in {data_dir}")
    return {
        "memory_required_bytes": max(sizes) * RAM_PER_LARGEST_INPUT_BYTE,
        "disk_required_bytes": sum(sizes) * DISK_PER_INPUT_BYTE,
    }


def preflight(
    root: Path, fastmob_version: str, *, data_dir: Path, check_manifest: bool = False,
    previous_host: dict | None = None, previous_envs: dict | None = None,
) -> tuple[dict, dict]:
    state = root / "campaign_state"
    state.mkdir(parents=True, exist_ok=True)
    facts = {
        **metadata.host_provenance(_cpu_model()), "host_slug": env.host_slug(),
        "kernel": os.uname().release, "memory_available_bytes": memory_available(),
        "disk_available_bytes": shutil.disk_usage(root).free,
    }
    governors = facts["cpu_governors"]
    facts["cpu_governor_performance"] = bool(governors) and set(governors.values()) == {"performance"}
    atomic_write_json(facts, state / "host_facts.json")
    allow_kernel_drift = os.environ.get("FASTMOB_ALLOW_KERNEL_DRIFT") == "1"
    if not facts["cpu_governor_performance"]:
        print(f"Warning: CPU governors are {sorted(set(map(str, governors.values())))}, not 'performance'. "
              "They are recorded with the results.", file=sys.stderr)
    if previous_host and previous_host.get("cpu_governors") != governors:
        print("Warning: CPU governors changed since the first unit; timings may differ from prior units.", file=sys.stderr)

    environment, errors = environment_facts(fastmob_version)
    atomic_write_json({"environments": environment, "errors": errors}, state / "envs.json")
    problems = [f"{library}: {reason}" for library, reason in errors.items()]
    try:
        facts.update(resource_requirements(data_dir))
    except PreflightError as exc:
        problems.append(str(exc))
    else:
        for kind, label in (("memory", "available RAM"), ("disk", "free disk")):
            need, have = facts[f"{kind}_required_bytes"], facts[f"{kind}_available_bytes"]
            if have < need:
                problems.append(f"preflight requires {need / 1e9:.1f} GB of {label}, found {have / 1e9:.1f} GB")
    facts["clear_refs"] = metadata.clear_refs_available()
    if not facts["clear_refs"]:
        problems.append("/proc/self/clear_refs is unavailable")

    init_name = Path("/proc/1/comm").read_text().strip()
    facts["process_namespace_init"] = init_name
    if init_name.startswith("codex-linux"):
        problems.append("host-wide process visibility is unavailable in this sandbox")
    else:
        policy_fields = ["host_slug", "turbo", "smt"]
        if not allow_kernel_drift:
            policy_fields.append("kernel")
        elif previous_host and previous_host.get("kernel") != facts["kernel"]:
            print(f"Warning: kernel changed from {previous_host.get('kernel')} to {facts['kernel']}.", file=sys.stderr)
        if previous_host and any(previous_host.get(field) != facts.get(field) for field in policy_fields):
            problems.append("host identity or CPU policy changed since the first unit")
        facts["load_sample_seconds"] = LOAD_SECONDS
        facts["load_sample"] = sample_cpu_load()
        ignored = {name for name in os.environ.get("FASTMOB_IGNORE_FOREIGN_COMMANDS", "").split(",") if name}
        heavy, facts["ignored_foreign_load"] = split_foreign_load(facts["load_sample"], ignored)
        if facts["ignored_foreign_load"]:
            print("Warning: ignoring foreign load from " + ", ".join(
                f"{row['command']} ({row['cpu_percent']:.1f}%)" for row in facts["ignored_foreign_load"]), file=sys.stderr)
        if heavy:
            problems.append("foreign processes exceeded 5% CPU: " + ", ".join(
                f"{row['command']} (pid {row['pid']}, {row['cpu_percent']:.2f}%)" for row in heavy
            ))
    atomic_write_json(facts, state / "host_facts.json")
    if previous_envs and {lib: row["env_id"] for lib, row in environment.items()} != previous_envs:
        problems.append("interpreter environment IDs changed since the first unit")
    if check_manifest:
        try:
            verify_full_manifest(data_dir)
        except PreflightError as exc:
            problems.append(str(exc))
    if problems:
        raise PreflightError("\n".join(problems))
    return facts, environment
