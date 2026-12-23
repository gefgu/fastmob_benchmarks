#!/usr/bin/env python3
"""Fill two gaps of the model-generation table on fastmob 0.3.4, one case per process, one at a time.

1. Gravity and Radiation at 10,000 locations for fastmob and scikit-mobility (speed and memory).
2. scikit-mobility trajectory models measured per (metric, grid size) instead of in one process, so a slow metric
   times out alone (1,800 s) and does not hide the others.

Each case runs ``benchmarks/generative_models/speed_models_large_scale.py`` into its own folder under
``<results>/gaps/`` and the result entries are merged into the main ``<results>/<lib>_models_<profile>[_location]_large_scale.json``
(the files the table is built from). Cases already merged or already recorded are skipped, so the script is resumable.
Run under the shared benchmark lock:

    python3 benchmarks/_common/campaign_lock.py -- .venv/bin/python scripts/generation_gaps.py [--only location|trajectory]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common.campaign_lock import lock_fds  # noqa: E402
from benchmarks._common.output import atomic_write_json  # noqa: E402

GEN = REPO / "benchmarks" / "generative_models"
RESULTS = GEN / "results" / "rerun_0_3_4"
PYTHON = {"fastmob": REPO / ".venv" / "bin" / "python", "skmob": REPO / ".venvs" / "skmob" / "bin" / "python"}
TIMEOUT = 1800
LOCATION_METRICS = ["gravity_flows", "gravity_probabilities", "radiation_flows", "radiation_probabilities"]
SKMOB_TRAJECTORY_METRICS = ["epr_1000a", "epr_10000a", "density_epr_1000a", "spatial_epr_1000a",
                            "geosim_20a", "geosim_100a", "sts_epr_20a", "sts_epr_100a"]


def cases(only: str | None) -> list[dict]:
    out = []
    if only in (None, "location"):
        for library in ("fastmob", "skmob"):
            for profile, iterations in (("speed", 3), ("memory", 1)):
                if library == "fastmob":
                    out.append({"id": f"location_10000_{library}_{profile}", "library": library, "mode": "location", "profile": profile,
                                "sizes": [10000], "metrics": None, "iterations": iterations})
                else:  # one process per model, so a slow model times out alone
                    for metric in LOCATION_METRICS:
                        out.append({"id": f"location_10000_{library}_{profile}_{metric}", "library": library, "mode": "location",
                                    "profile": profile, "sizes": [10000], "metrics": [metric], "iterations": iterations})
    if only in (None, "trajectory"):
        for profile in ("speed", "memory"):
            for size in (1000, 10000):
                for metric in SKMOB_TRAJECTORY_METRICS:
                    out.append({"id": f"trajectory_{size}_skmob_{profile}_{metric}", "library": "skmob", "mode": "trajectory",
                                "profile": profile, "sizes": [size], "metrics": [metric], "iterations": 1})
    return out


def main_file(case: dict) -> Path:
    suffix = f"{case['profile']}_location_large_scale" if case["mode"] == "location" else f"{case['profile']}_large_scale"
    return RESULTS / f"{case['library']}_models_{suffix}.json"


def state_path() -> Path:
    return RESULTS / "gaps" / "state.json"


def load_state() -> dict:
    return json.loads(state_path().read_text()) if state_path().exists() else {}


def merge(case: dict, new: dict) -> None:
    target = main_file(case)
    current = json.loads(target.read_text()) if target.exists() else {"metadata": new.get("metadata", {}), "results": []}
    key = lambda r: r.get("n_locations", r.get("size"))  # noqa: E731
    by_key = {key(r): r for r in current["results"]}
    for entry in new["results"]:
        have = by_key.get(key(entry))
        if have is None:
            current["results"].append(entry)
            by_key[key(entry)] = entry
        else:
            for name, value in entry.get("metrics", {}).items():
                if have.setdefault("metrics", {}).get(name, {}).get("status") != "ok":
                    have["metrics"][name] = value
    current["results"].sort(key=lambda r: key(r) or 0)
    atomic_write_json(current, target)


def run_case(case: dict, state: dict) -> None:
    if case["id"] in state:
        print(f"skip {case['id']}: {state[case['id']]['status']}", flush=True)
        return
    out_dir = RESULTS / "gaps" / case["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    cmd = [str(PYTHON[case["library"]]), str(GEN / "speed_models_large_scale.py"), "--library", case["library"],
           "--mode", case["mode"], "--profile", case["profile"], "--sizes", *map(str, case["sizes"]),
           "--iterations", str(case["iterations"]), "--sleep", "0.2", "--output-dir", str(out_dir)]
    if case["metrics"]:
        cmd += ["--metrics", *case["metrics"]]
    print(f"starting {case['id']}", flush=True)
    start = time.perf_counter_ns()
    proc = subprocess.Popen(cmd, cwd=GEN, env=common_runner.child_env(None, "default"), stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, pass_fds=lock_fds())
    try:
        stdout, _ = proc.communicate(timeout=TIMEOUT)
        status = "ok" if proc.returncode == 0 else "error"
    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, _ = proc.communicate()
        status = "timeout"
    elapsed = (time.perf_counter_ns() - start) / 1e9
    produced = out_dir / main_file(case).name
    record = {"status": status, "elapsed_seconds": round(elapsed, 1), "command": cmd[1:], "iterations": case["iterations"]}
    if status == "ok" and produced.exists():
        merge(case, json.loads(produced.read_text()))
    else:
        record["tail"] = "\n".join((stdout or "").strip().splitlines()[-8:])[-600:]
        reason = f"exceeded {TIMEOUT} s" if status == "timeout" else "process failed (see state tail)"
        size = case["sizes"][0]
        names = case["metrics"] or LOCATION_METRICS
        failed = {name: {"status": status, "reason": reason} for name in names}
        if case["mode"] == "location":
            entry = {"benchmark_group": "location_models", "label": f"{size} locations", "n_agents": None, "n_locations": size, "metrics": failed}
        else:
            entry = {"label": f"{size // 1000}k", "locations": size, "size": size, "metrics": failed}
        merge(case, {"metadata": {}, "results": [entry]})
        record["merged_as"] = status
    state[case["id"]] = record
    atomic_write_json(state, state_path())
    print(f"finished {case['id']}: {status} after {elapsed:.1f}s", flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", choices=["location", "trajectory"])
    args = parser.parse_args()
    (RESULTS / "gaps").mkdir(parents=True, exist_ok=True)
    state = load_state()
    for case in cases(args.only):
        run_case(case, state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
