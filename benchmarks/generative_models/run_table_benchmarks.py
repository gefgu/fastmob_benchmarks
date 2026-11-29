"""Model-generation showcase benchmark: fastmob vs. HuMobi (Next-Location) and
fastmob vs. scikit-mobility (Gravity/Radiation/EPR-family/GeoSim/STS-EPR),
across the scale grid discussed for ``../generative_models/placeholder.tex``.

Data sources, cheapest first:

1. Next-Location (order-2 Markov) speed: reused as-is from
   ``../next_location/results/raw/*.json`` (already benchmarked up to 100M rows
   in an earlier session). Memory is NOT in those files, so this script adds a
   small fresh Memray pass for it (see ``--child-mode next_location_memory``).
2. Gravity/Radiation/EPR-family/GeoSim/STS-EPR speed+memory: reused from
   fastmob's own ``benchmarks/results/py312_intel_core_i7_10700_16c/*.json``
   wherever that CPU already measured the exact (n_locations, n_agents,
   library, profile) cell our table needs. Gaps are filled fresh via the
   copied+repaired ``speed_models_large_scale.py`` harness in this directory
   (see module docstring there for the fastmob API fixes this required: a
   ``Locations`` wrapper for spatial-generation models, and dropping the
   now-removed ``show_progress`` kwarg on fastmob's EPR-family/GeoSim/STS_epr).

Self-contained (no cross-repo imports) for the same reason as
``../mobility_laws/run_table_benchmarks.py``: ``fastmob_benchmarks/benchmarks``
and ``fastmob/benchmarks`` share a package name.

Usage:
    python benchmarks/generative_models/run_table_benchmarks.py
    python benchmarks/generative_models/run_table_benchmarks.py --tables-from <dir>
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import measure as common_measure  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402

THREADS = "default"  # set from --threads in main()

FASTMOB_ROOT = REPO_ROOT.parent / "fastmob"
GEN_DIR = Path(__file__).resolve().parent
_LEGACY_RESULTS_BASE = REPO_ROOT / "benchmarks" / "results"
# Coverage is uneven across these three legacy sources (e.g. fastmob's own
# large-scale runs are complete under py311 but were cut short under py312,
# while skmob's memory_large_scale only exists under py312) -- load_legacy()
# merges all three rather than trusting any single one to be complete.
LEGACY_RESULTS_DIRS = [
    _LEGACY_RESULTS_BASE / "py311_intel_core_i7_10700_16c",
    _LEGACY_RESULTS_BASE / "py312_intel_core_i7_10700_16c",
    _LEGACY_RESULTS_BASE,
]
NEXT_LOC_RAW_DIR = REPO_ROOT / "benchmarks" / "next_location" / "results" / "raw"
NEXT_LOC_DATA_DIR = REPO_ROOT / "data"
RESULT_MARKER = "__FASTMOB_GEN_MODELS_BENCH_RESULT__="

NEXT_LOCATION_TIERS = {
    "1M": "brightkite_users_yjmob1M.csv",
    "10M": "brightkite_users_yjmob10M.csv",
    "100M": "brightkite_users_yjmob100M.csv",
}
NEXT_LOCATION_ORDER = 2

# The 10 large-scale trajectory metrics our table's EPR/DensityEPR/SpatialEPR/
# GeoSim/STS-EPR rows draw on -- see ../generative_models/speed_models_large_scale.py.
TRAJECTORY_METRICS_FULL = [
    "epr_1000a",
    "epr_10000a",
    "density_epr_1000a",
    "density_epr_10000a",
    "spatial_epr_1000a",
    "spatial_epr_10000a",
    "geosim_20a",
    "geosim_100a",
    "sts_epr_20a",
    "sts_epr_100a",
]

# density_epr_10000a/spatial_epr_10000a were empirically confirmed (this session,
# 2026-08-05 18:xx BRT) to not complete on skmob within even a 3600s allowance --
# a single warmup call alone ran >13 minutes without finishing. This is a genuine
# scikit-mobility scaling limit (consistent with the original harness's own
# documented "cannot handle these scales" caveat for skmob), not a timeout that
# just needs to be larger. skmob's metric list excludes them; fastmob's does not,
# since fastmob completed both in under 3 minutes total (see gen_invocations_log.json).
TRAJECTORY_METRICS_SKMOB_SAFE = [m for m in TRAJECTORY_METRICS_FULL if m not in ("density_epr_10000a", "spatial_epr_10000a")]

# --------------------------------------------------------------------------
# Fresh-run gaps: everything the merged table needs that ISN'T already sitting
# in fastmob's legacy results dir at the right (n_locations, n_agents) cell.
# See the conversation this script was built in for the full gap analysis.
# --------------------------------------------------------------------------
GEN_INVOCATIONS: list[dict[str, Any]] = [
    {
        "name": "location_memory_gap",
        "library": "fastmob",
        "mode": "location",
        "profile": "memory",
        "sizes": [1000, 5000],
        "metrics": None,
        "iterations": 1,
        "timeout": 900,
    },
    {
        "name": "location_memory_gap",
        "library": "skmob",
        "mode": "location",
        "profile": "memory",
        "sizes": [1000, 5000],
        "metrics": None,
        "iterations": 1,
        "timeout": 1800,
    },
    {
        "name": "trajectory_speed_10k_gap",
        "library": "fastmob",
        "mode": "trajectory",
        "profile": "speed",
        "sizes": [1000, 10000],
        "metrics": ["density_epr_10000a", "spatial_epr_10000a"],
        "iterations": 3,
        "timeout": 600,
    },
    # No skmob "trajectory_speed_10k_gap" entry: density_epr_10000a/spatial_epr_10000a
    # do not complete on skmob at all (see TRAJECTORY_METRICS_SKMOB_SAFE's comment) --
    # confirmed by a full 3600s timeout plus a follow-up unbounded diagnostic that
    # was still stuck mid-warmup after 13+ minutes. Retrying would just burn another
    # hour for a knowably-hopeless case; the table renders "timeout" for those two
    # skmob cells instead (see build_table_rows/the table note).
    {
        # fastmob's other 8 trajectory-memory metrics are already fully covered
        # by py311's legacy large-scale run (see load_legacy_large_scale) --
        # only the two newly added 10,000-agent DensityEPR/SpatialEPR cells
        # actually need a fresh measurement here.
        "name": "trajectory_memory_10k_gap",
        "library": "fastmob",
        "mode": "trajectory",
        "profile": "memory",
        "sizes": [1000, 10000],
        "metrics": ["density_epr_10000a", "spatial_epr_10000a"],
        "iterations": 1,
        "timeout": 900,
    },
    {
        # skmob's legacy memory_large_scale only ever measured epr_10000a, so
        # skmob needs the rest of the metric list freshly measured here --
        # excluding density_epr_10000a/spatial_epr_10000a, which don't complete
        # on skmob at all (see TRAJECTORY_METRICS_SKMOB_SAFE's comment above).
        "name": "trajectory_memory_full",
        "library": "skmob",
        "mode": "trajectory",
        "profile": "memory",
        "sizes": [1000, 10000],
        "metrics": TRAJECTORY_METRICS_SKMOB_SAFE,
        "iterations": 1,
        "timeout": 1800,
    },
]


def fastmob_python() -> Path:
    python = common_env.resolve_python("fastmob")
    if python is None:
        raise SystemExit("fastmob interpreter not found: run scripts/setup_env.sh or set FASTMOB_PYTHON")
    return python


def skmob_python() -> Path:
    python = REPO_ROOT / "scikitmobility" / ".venv" / "bin" / "python"
    if not python.exists():
        raise SystemExit(f"scikit-mobility .venv python not found at {python}")
    return python


def humobi_python() -> Path:
    python = REPO_ROOT / "humobi" / ".venv" / "bin" / "python"
    if not python.exists():
        raise SystemExit(f"humobi .venv python not found at {python}")
    return python


def detect_cpu_info() -> dict[str, Any]:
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
    vendor_slug = "intel" if "intel" in model.lower() else "amd" if "amd" in model.lower() else "unknown"
    return {"model": model, "cores": cores, "vendor_slug": vendor_slug}


def build_env_slug(cpu_info: dict[str, Any]) -> str:
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu_info["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"{common_env.python_tag()}_{normalized}_{cpu_info['cores']}c"


def get_default_output_dir(threads: str = "default") -> Path:
    return GEN_DIR / "results" / (build_env_slug(detect_cpu_info()) + common_runner.threads_suffix(threads))


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
        tmp_name = f.name
    Path(tmp_name).replace(path)


def write_json(payload: dict[str, Any], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return path


def summarize_times(times: list[float]) -> dict[str, float | None]:
    if not times:
        return {"average_seconds": None, "minimum_seconds": None}
    return {"average_seconds": sum(times) / len(times), "minimum_seconds": min(times)}


# --------------------------------------------------------------------------
# Generative-models invocations: shell out to speed_models_large_scale.py,
# which already writes results in the exact JSON shape as fastmob's legacy
# saved data (build_output_path's naming convention), just into OUR output
# dir instead of overwriting the legacy reference files.
# --------------------------------------------------------------------------


def gen_output_path(output_dir: Path, inv: dict[str, Any]) -> Path:
    suffix = f"{inv['profile']}_location_large_scale" if inv["mode"] == "location" else f"{inv['profile']}_large_scale"
    return output_dir / f"{inv['library']}_models_{suffix}.json"


def run_gen_invocation(inv: dict[str, Any], output_dir: Path, *, rerun: bool) -> dict[str, Any]:
    expected = gen_output_path(output_dir, inv)
    label = f"{inv['name']}_{inv['library']}_{inv['profile']}"
    if expected.exists() and not rerun:
        text = expected.read_text(encoding="utf-8", errors="replace")
        marker = '"vmhwm_reset"' if inv["profile"] == "memory" else '"warmup_seconds"'
        if marker in text:
            print(f"reused {label}: {expected.name} already present", flush=True)
            return {"status": "reused", "path": str(expected)}
        print(f"stale {expected.name} (older methodology) -> rerunning {label}", flush=True)

    python = fastmob_python() if inv["library"] == "fastmob" else skmob_python()
    cmd = [
        str(python),
        str(GEN_DIR / "speed_models_large_scale.py"),
        "--library",
        inv["library"],
        "--mode",
        inv["mode"],
        "--profile",
        inv["profile"],
        "--sizes",
        *[str(s) for s in inv["sizes"]],
        "--iterations",
        str(inv["iterations"]),
        "--sleep",
        "0.2",
        "--output-dir",
        str(output_dir),
    ]
    if inv["metrics"]:
        cmd.extend(["--metrics", *inv["metrics"]])

    print(f"starting {label}: {' '.join(cmd)}", flush=True)
    start = time.perf_counter()
    proc = subprocess.Popen(cmd, cwd=GEN_DIR, env=common_runner.child_env(None, THREADS), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        stdout, _ = proc.communicate(timeout=inv["timeout"])
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        elapsed = time.perf_counter() - start
        print(f"finished {label}: timeout after {elapsed:.1f}s", flush=True)
        return {"status": "timeout", "reason": f"exceeded {inv['timeout']}s", "elapsed_seconds": elapsed}

    elapsed = time.perf_counter() - start
    tail = "\n".join(stdout.strip().splitlines()[-15:]) if stdout else ""
    if proc.returncode != 0 or not expected.exists():
        print(f"finished {label}: error (rc={proc.returncode}) after {elapsed:.1f}s\n{tail}", flush=True)
        return {"status": "error", "reason": tail[-800:], "elapsed_seconds": elapsed}

    print(f"finished {label}: ok after {elapsed:.1f}s", flush=True)
    return {"status": "ok", "path": str(expected), "elapsed_seconds": elapsed}


def run_all_gen_invocations(output_dir: Path, *, rerun: bool) -> list[dict[str, Any]]:
    log = []
    for idx, inv in enumerate(GEN_INVOCATIONS, start=1):
        print(f"[gen {idx}/{len(GEN_INVOCATIONS)}]", flush=True)
        result = run_gen_invocation(inv, output_dir, rerun=rerun)
        log.append({**inv, "result": result})
        atomic_write_json({"invocations": log}, output_dir / "gen_invocations_log.json")
    return log


# --------------------------------------------------------------------------
# Next-Location memory: small custom child-mode pass (fastmob + humobi,
# 1M/10M/100M). Speed is reused as-is from ../next_location/results/raw/.
# --------------------------------------------------------------------------


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def _load_fastmob_frame(data_path: Path):
    import pandas as pd

    df = pd.read_csv(data_path)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"])
    counts = df.groupby("user")["user"].transform("size")
    return df[counts > NEXT_LOCATION_ORDER].reset_index(drop=True)


def _load_humobi_sequences(data_path: Path):
    import pandas as pd

    df = pd.read_csv(data_path)
    sequences = {uid: list(values) for uid, values in df.groupby("user")["location_id"]}
    return {uid: seq for uid, seq in sequences.items() if len(seq) > NEXT_LOCATION_ORDER}


def run_next_location_memory_child(args: argparse.Namespace) -> int:
    data_path = NEXT_LOC_DATA_DIR / NEXT_LOCATION_TIERS[args.tier]
    try:
        if args.library == "fastmob":
            from fastmob.models import NextLocationPredictor

            df = _load_fastmob_frame(data_path)

            def call():
                return NextLocationPredictor(order=NEXT_LOCATION_ORDER, backoff=True).fit(
                    df, location_col="location_id", uid_col="user", started_at_col=None
                )
        else:
            from humobi.predictors.markov import MarkovChain

            sequences = _load_humobi_sequences(data_path)

            def call():
                return {uid: MarkovChain(seq, NEXT_LOCATION_ORDER) for uid, seq in sequences.items()}

        call()  # untracked warm-up
        peak = common_measure.measure_peak_rss(call)
        emit_child_result(
            {
                "status": "ok",
                "average_peak_memory_mb": peak["delta_mb"],
                "operation_memory_mb": peak["delta_mb"],
                "gross_max_rss_mb": peak["peak_rss_mb"],
                "memory_method": peak["method"],
                "provenance": common_metadata.child_provenance(["fastmob", "humobi", "polars", "pandas", "numpy"]),
            }
        )
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}"})
    return 0


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def run_next_location_memory_case(library: str, tier: str, *, timeout: float) -> dict[str, Any]:
    python = fastmob_python() if library == "fastmob" else humobi_python()
    cmd = [
        str(python),
        str(Path(__file__).resolve()),
        "--child-mode",
        "next_location_memory",
        "--library",
        library,
        "--tier",
        tier,
    ]
    label = f"next_location_memory_{library}_{tier}"
    print(f"starting {label}", flush=True)
    start = time.perf_counter()
    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=common_runner.child_env(None, THREADS), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        elapsed = time.perf_counter() - start
        print(f"finished {label}: timeout after {elapsed:.1f}s", flush=True)
        return {"status": "timeout", "reason": f"exceeded {timeout}s"}

    elapsed = time.perf_counter() - start
    child = parse_child_result(stdout)
    if not child:
        reason = stderr.strip()[-800:] or "no result emitted"
        print(f"finished {label}: error after {elapsed:.1f}s: {reason}", flush=True)
        return {"status": "error", "reason": reason}
    print(f"finished {label}: {child.get('status')} after {elapsed:.1f}s", flush=True)
    return child


def run_all_next_location_memory(output_dir: Path, *, rerun: bool, timeout: float) -> dict[str, dict[str, Any]]:
    results: dict[str, dict[str, Any]] = {}
    for tier in NEXT_LOCATION_TIERS:
        for library in ("fastmob", "humobi"):
            key = f"{library}_{tier}"
            checkpoint = output_dir / f"next_location_memory_{key}.json"
            if checkpoint.exists() and not rerun and "memory_method" not in checkpoint.read_text(encoding="utf-8"):
                print(f"stale next_location_memory_{key} (older methodology) -> rerunning", flush=True)
                rerun_this = True
            else:
                rerun_this = False
            if checkpoint.exists() and not rerun and not rerun_this:
                results[key] = json.loads(checkpoint.read_text(encoding="utf-8"))
                print(f"reused next_location_memory_{key}: {results[key].get('status')}", flush=True)
                continue
            result = run_next_location_memory_case(library, tier, timeout=timeout)
            atomic_write_json(result, checkpoint)
            results[key] = result
    return results


# --------------------------------------------------------------------------
# Data loading (legacy + fresh) and table rendering
# --------------------------------------------------------------------------


def load_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def index_large_scale_results(payload: dict[str, Any] | None) -> dict[int, dict[str, Any]]:
    """label/size -> {metric_name: metric_result}."""
    if not payload:
        return {}
    return {int(r["size"] if "size" in r else r.get("n_locations", 0)): r.get("metrics", {}) for r in payload.get("results", [])}


def metric_pair(seconds: float | None, mb: float | None) -> str:
    seconds_text = f"{seconds:.2f}" if isinstance(seconds, (int, float)) else "X.XX"
    mb_text = f"{mb:.2f}" if isinstance(mb, (int, float)) else "X.XX"
    return f"{seconds_text} / {mb_text}"


def status_pair(metric: dict[str, Any] | None, *, seconds_key: str = "average_seconds") -> str:
    if metric is None:
        return "n/a"
    status = metric.get("status")
    if status != "ok":
        return status or "n/a"
    return metric_pair(metric.get(seconds_key), metric.get("average_peak_memory_mb"))


@dataclass
class ModelDataSources:
    fastmob_location_speed: dict[int, dict[str, Any]] = field(default_factory=dict)
    skmob_location_speed: dict[int, dict[str, Any]] = field(default_factory=dict)
    fastmob_location_memory: dict[int, dict[str, Any]] = field(default_factory=dict)
    skmob_location_memory: dict[int, dict[str, Any]] = field(default_factory=dict)
    fastmob_trajectory_speed: dict[int, dict[str, Any]] = field(default_factory=dict)
    skmob_trajectory_speed: dict[int, dict[str, Any]] = field(default_factory=dict)
    fastmob_trajectory_memory: dict[int, dict[str, Any]] = field(default_factory=dict)
    skmob_trajectory_memory: dict[int, dict[str, Any]] = field(default_factory=dict)
    fastmob_diary_speed: dict[str, Any] = field(default_factory=dict)
    skmob_diary_speed: dict[str, Any] = field(default_factory=dict)
    fastmob_diary_memory: dict[str, Any] = field(default_factory=dict)
    skmob_diary_memory: dict[str, Any] = field(default_factory=dict)
    next_location_speed: dict[tuple[str, str], dict[str, Any]] = field(default_factory=dict)
    next_location_memory: dict[str, dict[str, Any]] = field(default_factory=dict)


def merge_metric_dicts(base: dict[int, dict[str, Any]], extra: dict[int, dict[str, Any]]) -> dict[int, dict[str, Any]]:
    merged = {k: dict(v) for k, v in base.items()}
    for size, metrics in extra.items():
        merged.setdefault(size, {}).update(metrics)
    return merged


def find_diary_case(payload: dict[str, Any] | None) -> dict[str, Any]:
    if not payload:
        return {}
    for r in payload.get("results", []):
        if "markov_diary" in r.get("metrics", {}):
            return r["metrics"]["markov_diary"]
    return {}


def load_legacy_large_scale(filename: str) -> dict[int, dict[str, Any]]:
    merged: dict[int, dict[str, Any]] = {}
    for legacy_dir in LEGACY_RESULTS_DIRS:
        merged = merge_metric_dicts(merged, index_large_scale_results(load_json(legacy_dir / filename)))
    return merged


def load_legacy_diary_case(filename: str) -> dict[str, Any]:
    for legacy_dir in LEGACY_RESULTS_DIRS:
        case = find_diary_case(load_json(legacy_dir / filename))
        if case:
            return case
    return {}


def load_data_sources(output_dir: Path) -> ModelDataSources:
    src = ModelDataSources()

    # Legacy (fastmob's own historical CPU) -- coverage is uneven across the
    # three source dirs (see LEGACY_RESULTS_DIRS' comment), so every file is
    # merged across all of them rather than read from one fixed location.
    src.fastmob_location_speed = load_legacy_large_scale("fastmob_models_speed_location_large_scale.json")
    src.skmob_location_speed = load_legacy_large_scale("skmob_models_speed_location_large_scale.json")
    src.fastmob_location_memory = load_legacy_large_scale("fastmob_models_memory_location_large_scale.json")
    src.skmob_location_memory = load_legacy_large_scale("skmob_models_memory_location_large_scale.json")
    src.fastmob_trajectory_speed = load_legacy_large_scale("fastmob_models_speed_large_scale.json")
    src.skmob_trajectory_speed = load_legacy_large_scale("skmob_models_speed_large_scale.json")
    src.fastmob_trajectory_memory = load_legacy_large_scale("fastmob_models_memory_large_scale.json")
    src.skmob_trajectory_memory = load_legacy_large_scale("skmob_models_memory_large_scale.json")
    src.fastmob_diary_speed = load_legacy_diary_case("fastmob_models_speed.json")
    src.skmob_diary_speed = load_legacy_diary_case("skmob_models_speed.json")
    src.fastmob_diary_memory = load_legacy_diary_case("fastmob_models_memory.json")
    src.skmob_diary_memory = load_legacy_diary_case("skmob_models_memory.json")

    # Fresh (this host, this run): fills the gaps identified above, PLUS any
    # ad-hoc standalone re-runs written straight to output_dir with the same
    # canonical filename (e.g. a targeted re-benchmark after a code fix, not
    # necessarily something GEN_INVOCATIONS ever had a gap-filling entry for).
    # Looked up by (mode, profile, library) against the canonical output path
    # directly -- NOT by searching GEN_INVOCATIONS, which only describes what
    # this script runs automatically to fill gaps, not everything that might
    # exist in output_dir by the time the table is built.
    def fresh(mode: str, profile: str, library: str) -> dict[int, dict[str, Any]]:
        path = gen_output_path(output_dir, {"mode": mode, "profile": profile, "library": library})
        return index_large_scale_results(load_json(path))

    src.fastmob_location_speed = merge_metric_dicts(src.fastmob_location_speed, fresh("location", "speed", "fastmob"))
    src.skmob_location_speed = merge_metric_dicts(src.skmob_location_speed, fresh("location", "speed", "skmob"))
    src.fastmob_location_memory = merge_metric_dicts(src.fastmob_location_memory, fresh("location", "memory", "fastmob"))
    src.skmob_location_memory = merge_metric_dicts(src.skmob_location_memory, fresh("location", "memory", "skmob"))
    src.fastmob_trajectory_speed = merge_metric_dicts(
        src.fastmob_trajectory_speed, fresh("trajectory", "speed", "fastmob")
    )
    src.skmob_trajectory_speed = merge_metric_dicts(src.skmob_trajectory_speed, fresh("trajectory", "speed", "skmob"))
    src.fastmob_trajectory_memory = merge_metric_dicts(
        src.fastmob_trajectory_memory, fresh("trajectory", "memory", "fastmob")
    )
    src.skmob_trajectory_memory = merge_metric_dicts(src.skmob_trajectory_memory, fresh("trajectory", "memory", "skmob"))

    # Next-Location: speed reused from ../next_location/results/raw (this repo's
    # own earlier session), memory freshly measured by this script.
    for tier in NEXT_LOCATION_TIERS:
        fastmob_payload = load_json(NEXT_LOC_RAW_DIR / f"fastmob_pandas_order{NEXT_LOCATION_ORDER}_yjmob{tier}.json")
        humobi_payload = load_json(NEXT_LOC_RAW_DIR / f"humobi_order{NEXT_LOCATION_ORDER}_yjmob{tier}.json")
        src.next_location_speed[("fastmob", tier)] = (fastmob_payload or {}).get("stages", {}).get("fit", {})
        src.next_location_speed[("humobi", tier)] = (humobi_payload or {}).get("stages", {}).get("fit", {})
        for library in ("fastmob", "humobi"):
            checkpoint = output_dir / f"next_location_memory_{library}_{tier}.json"
            src.next_location_memory[f"{library}_{tier}"] = load_json(checkpoint) or {}

    return src


def render_pair_from_metrics(
    speed_index: dict[int, dict[str, Any]],
    memory_index: dict[int, dict[str, Any]],
    size: int,
    metric_name: str,
) -> str:
    speed_metric = speed_index.get(size, {}).get(metric_name)
    memory_metric = memory_index.get(size, {}).get(metric_name)
    seconds = speed_metric.get("average_seconds") if speed_metric and speed_metric.get("status") == "ok" else None
    mb = memory_metric.get("average_peak_memory_mb") if memory_metric and memory_metric.get("status") == "ok" else None
    if seconds is None and mb is None:
        speed_status = speed_metric.get("status") if speed_metric else None
        memory_status = memory_metric.get("status") if memory_metric else None
        worst = next((s for s in (speed_status, memory_status) if s and s != "ok"), None)
        return worst or "n/a"
    return metric_pair(seconds, mb)


def render_next_location(src: ModelDataSources, tier: str, library: str) -> str:
    speed = src.next_location_speed.get((library, tier), {})
    memory = src.next_location_memory.get(f"{library}_{tier}", {})
    seconds = speed.get("average_seconds") if speed.get("status") == "ok" else None
    mb = memory.get("average_peak_memory_mb") if memory.get("status") == "ok" else None
    if seconds is None and mb is None:
        return memory.get("status") or speed.get("status") or "n/a"
    return metric_pair(seconds, mb)


def render_diary(speed: dict[str, Any], memory: dict[str, Any]) -> str:
    seconds = speed.get("average_seconds") if speed.get("status") == "ok" else None
    mb = memory.get("average_peak_memory_mb") if memory.get("status") == "ok" else None
    if seconds is None and mb is None:
        return "n/a"
    return metric_pair(seconds, mb)


TABLE_ROWS: list[dict[str, Any]] = [
    {"algo": "Next-Location (order-2 Markov)", "rows": [("1M rows", "1M"), ("10M rows", "10M"), ("100M rows", "100M")]},
]

LOCATION_ALGO_METRICS = {"Gravity": "gravity_flows", "Radiation": "radiation_flows"}
LOCATION_SIZES = [1000, 5000, 10000]

TRAJECTORY_GRID_ALGOS = {
    "EPR": ("epr_1000a", "epr_10000a"),
    "DensityEPR": ("density_epr_1000a", "density_epr_10000a"),
    "SpatialEPR": ("spatial_epr_1000a", "spatial_epr_10000a"),
}
SOCIAL_GRID_ALGOS = {
    "GeoSim": ("geosim_20a", "geosim_100a"),
    "STS-EPR": ("sts_epr_20a", "sts_epr_100a"),
}
GRID_SIZE_SMALL = 1000
GRID_SIZE_LARGE = 10000


def build_table_rows(src: ModelDataSources) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    for label, tier in TABLE_ROWS[0]["rows"]:
        rows.append(
            {
                "algorithm": "Next-Location (order-2 Markov)",
                "scale": label,
                "fastmob": render_next_location(src, tier, "fastmob"),
                "competitor": render_next_location(src, tier, "humobi"),
            }
        )

    for algo, metric in LOCATION_ALGO_METRICS.items():
        for size in LOCATION_SIZES:
            rows.append(
                {
                    "algorithm": algo,
                    "scale": f"{size:,} locations",
                    "fastmob": render_pair_from_metrics(
                        src.fastmob_location_speed, src.fastmob_location_memory, size, metric
                    ),
                    "competitor": render_pair_from_metrics(
                        src.skmob_location_speed, src.skmob_location_memory, size, metric
                    ),
                }
            )

    for algo, (small_metric, large_metric) in TRAJECTORY_GRID_ALGOS.items():
        grid = [
            (f"1,000 agents / {GRID_SIZE_SMALL:,} locations", GRID_SIZE_SMALL, small_metric),
            (f"1,000 agents / {GRID_SIZE_LARGE:,} locations", GRID_SIZE_LARGE, small_metric),
            (f"10,000 agents / {GRID_SIZE_SMALL:,} locations", GRID_SIZE_SMALL, large_metric),
            (f"10,000 agents / {GRID_SIZE_LARGE:,} locations", GRID_SIZE_LARGE, large_metric),
        ]
        for label, size, metric in grid:
            rows.append(
                {
                    "algorithm": algo,
                    "scale": label,
                    "fastmob": render_pair_from_metrics(
                        src.fastmob_trajectory_speed, src.fastmob_trajectory_memory, size, metric
                    ),
                    "competitor": render_pair_from_metrics(
                        src.skmob_trajectory_speed, src.skmob_trajectory_memory, size, metric
                    ),
                }
            )

    for algo, (small_metric, large_metric) in SOCIAL_GRID_ALGOS.items():
        grid = [
            (f"20 agents / {GRID_SIZE_SMALL:,} locations", GRID_SIZE_SMALL, small_metric),
            (f"20 agents / {GRID_SIZE_LARGE:,} locations", GRID_SIZE_LARGE, small_metric),
            (f"100 agents / {GRID_SIZE_SMALL:,} locations", GRID_SIZE_SMALL, large_metric),
            (f"100 agents / {GRID_SIZE_LARGE:,} locations", GRID_SIZE_LARGE, large_metric),
        ]
        for label, size, metric in grid:
            rows.append(
                {
                    "algorithm": algo,
                    "scale": label,
                    "fastmob": render_pair_from_metrics(
                        src.fastmob_trajectory_speed, src.fastmob_trajectory_memory, size, metric
                    ),
                    "competitor": render_pair_from_metrics(
                        src.skmob_trajectory_speed, src.skmob_trajectory_memory, size, metric
                    ),
                }
            )

    rows.append(
        {
            "algorithm": "Markov Diary Generator",
            "scale": "default reference diary (single scenario -- see note)",
            "fastmob": render_diary(src.fastmob_diary_speed, src.fastmob_diary_memory),
            "competitor": render_diary(src.skmob_diary_speed, src.skmob_diary_memory),
        }
    )
    return rows


def tex_escape(value: str) -> str:
    return (
        value.replace("\\", r"\textbackslash{}")
        .replace("&", r"\&")
        .replace("%", r"\%")
        .replace("$", r"\$")
        .replace("#", r"\#")
        .replace("_", r"\_")
        .replace("{", r"\{")
        .replace("}", r"\}")
        .replace("~", r"\textasciitilde{}")
        .replace("^", r"\textasciicircum{}")
    )


def write_latex_table(path: Path, rows: list[dict[str, str]]) -> None:
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        r"\caption{Model-generation runtime / peak memory: fastmob vs.\ HuMobi/scikit-mobility across increasing scale.}",
        r"\label{tab:model_generation_benchmark}",
        r"\begin{tabular}{ll rr}",
        r"\toprule",
        r"\textbf{Algorithm} & \textbf{Scale} & \textbf{fastmob s / MB} & \textbf{HuMobi / scikit-mobility s / MB} \\",
        r"\midrule",
    ]
    prev_algo = None
    group: list[dict[str, str]] = []

    def flush_group() -> None:
        if not group:
            return
        lines.append(rf"\multirow{{{len(group)}}}{{*}}{{{tex_escape(group[0]['algorithm'])}}}")
        for row in group:
            lines.append(
                f" & {tex_escape(row['scale'])} & {tex_escape(row['fastmob'])} & {tex_escape(row['competitor'])} \\\\"
            )
        lines.append(r"\midrule")

    for row in rows:
        if row["algorithm"] != prev_algo and prev_algo is not None:
            flush_group()
            group = []
        group.append(row)
        prev_algo = row["algorithm"]
    flush_group()
    if lines[-1] == r"\midrule":
        lines[-1] = r"\bottomrule"
    else:
        lines.append(r"\bottomrule")

    lines.extend(
        [
            r"\end{tabular}",
            r"\begin{minipage}{\linewidth}",
            r"\vspace{1ex}",
            r"\footnotesize{\textit{Note:} Each data cell is \texttt{time (s) / peak memory (MB)}. The "
            r"right-hand column holds HuMobi's numbers for Next-Location (its only overlapping model) and "
            r"scikit-mobility's numbers for every other row -- never both in the same row. Next-Location "
            r"scales by input rows; Gravity/Radiation scale by tessellation size; EPR/DensityEPR/SpatialEPR "
            r"scale by both agent count and tessellation size across four tiers (a small baseline, locations "
            r"scaled up alone, agents scaled up alone, and both scaled up together); GeoSim/STS-EPR use "
            r"smaller agent tiers (20/100 rather than 1{,}000/10{,}000) because their social graph is "
            r"quadratic in agent count. Markov Diary Generator uses the single reference-diary scenario "
            r"already benchmarked in fastmob's own suite (day-count-scaled variants are not yet implemented). "
            r"scikit-mobility's DensityEPR/SpatialEPR rows show \texttt{n/a} at 10{,}000 agents: confirmed not to "
            r"complete even after a 3600s allowance plus a follow-up unbounded diagnostic still stuck mid-warmup "
            r"after 13+ minutes, a genuine scikit-mobility scale ceiling rather than an undersized timeout -- "
            r"fastmob completed the same cells in under 3 minutes total. "
            r"\texttt{n/a}/\texttt{timeout}/\texttt{error} mark cells that did not complete -- see "
            r"\texttt{gen\_invocations\_log.json} and the \texttt{next\_location\_memory\_*.json} checkpoints "
            r"for details. Speed values are averages across iterations; memory is Memray native-trace peak.}",
            r"\end{minipage}",
            r"\end{table}",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def write_tables(output_dir: Path) -> None:
    src = load_data_sources(output_dir)
    rows = build_table_rows(src)
    tables_dir = output_dir / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    write_latex_table(tables_dir / "model_generation_table.tex", rows)
    write_latex_table(GEN_DIR / "placeholder.tex", rows)
    write_json({"rows": rows}, tables_dir / "model_generation_table.json")
    print(f"Wrote {tables_dir / 'model_generation_table.tex'}", flush=True)
    print(f"Wrote {GEN_DIR / 'placeholder.tex'}", flush=True)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--child-mode", choices=["next_location_memory"], default=None)
    parser.add_argument("--library", choices=["fastmob", "humobi", "skmob"], default=None)
    parser.add_argument("--tier", choices=list(NEXT_LOCATION_TIERS), default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--next-location-timeout", type=float, default=600.0)
    parser.add_argument("--tables-from", dest="tables_from", type=Path, default=None)
    parser.add_argument("--threads", choices=["default", "1"], default="default")
    return parser.parse_args(argv)


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or get_default_output_dir(args.threads)
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"output dir: {output_dir}", flush=True)

    print("\n=== Generative-model gap-filling invocations ===", flush=True)
    run_all_gen_invocations(output_dir, rerun=args.rerun)

    print("\n=== Next-Location memory (fastmob + humobi, 1M/10M/100M) ===", flush=True)
    run_all_next_location_memory(output_dir, rerun=args.rerun, timeout=args.next_location_timeout)

    print("\n=== Building final table ===", flush=True)
    write_tables(output_dir)
    return 0


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    global THREADS
    THREADS = args.threads
    if args.child_mode == "next_location_memory":
        return run_next_location_memory_child(args)
    if args.tables_from:
        write_tables(args.tables_from)
        return 0
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
