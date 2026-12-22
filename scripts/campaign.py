#!/usr/bin/env python3
"""Run the gated, resumable Wave 1 benchmark campaign."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import signal
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import product
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from benchmarks._common import datasets, metadata, results_export, runner  # noqa: E402
from benchmarks._common.campaign_lock import LockUnavailable, campaign_lock, lock_fds  # noqa: E402
from benchmarks._common.output import atomic_write_json, smoke_root  # noqa: E402
from benchmarks.correctness.rules import CANONICAL  # noqa: E402
from scripts import campaign_paths, campaign_preflight  # noqa: E402
from scripts.build_user_ladder import WAVE1_DATASETS, build_user_ladder  # noqa: E402

PLAN_FILE = REPO / "benchmarks/campaign_plan.json"
RUNNERS = {name: Path("benchmarks") / name / "run_table_benchmarks.py" for name in ("preprocessing", "measures")}
STAGES = {
    "A1": ("preprocessing", "geolife", "tier1"),
    "A2": ("preprocessing", "geolife", "tier2"),
    "B1": ("measures", "brightkite", "tier1"),
    "B2": ("measures", "brightkite", "tier2"),
}
SMOKE_RUNGS = {"geolife": ["gsmoke", "gprobe1M"], "brightkite": ["bsmoke", "bprobe1M"]}
PROBES = [
    {"operation": "compress", "library": "fastmob", "backend": "pandas", "order": "sorted", "rung": "g60"},
    {"operation": "segment_stop", "library": "fastmob", "backend": "polars", "order": "raw", "rung": "g60"},
    {"operation": "filter", "library": "skmob", "backend": None, "order": "raw", "rung": "g5"},
]


class CampaignError(RuntimeError):
    pass


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def frozen_plan(seed: int) -> dict:
    from benchmarks.measures import run_table_benchmarks as ms
    from benchmarks.preprocessing import run_table_benchmarks as pp

    tiers = {}
    for suite, specs, comparison_libraries in (
        ("preprocessing", pp.PREPROCESSING_METRICS, pp.comparison_libraries),
        ("measures", ms.ALL_METRICS, ms.comparison_libraries),
    ):
        operations = {spec.name: comparison_libraries(spec.name) for spec in specs}
        order = sorted(operations, key=lambda name: (-len(operations[name]), name))
        tier1 = [name for name in order if len(operations[name]) >= 2 or name in CANONICAL[suite]]
        tiers[suite] = {
            "tier1": tier1, "tier2": [name for name in order if name not in tier1], "comparison_libraries": operations,
        }
    return {
        "schema_version": 1, "wave": 1, "fastmob_version": "0.3.4", "seed": seed,
        "iterations": 5, "timeout_seconds": 1800, "suites": tiers,
        "stages": list(STAGES), "stability_probes": PROBES,
        "measured_rungs": {spec.name: [f"{spec.name[0]}{n}" for n in spec.user_rungs] for spec in WAVE1_DATASETS},
        "smoke_rungs": SMOKE_RUNGS,
    }


def freeze(path: Path, seed: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        json.dump(frozen_plan(seed), handle, indent=2, sort_keys=True)
        handle.write("\n")


@dataclass(frozen=True)
class Unit:
    stage: str
    threads: str
    phase: str

    @property
    def name(self) -> str:
        return f"{self.stage}/{'d' if self.threads == 'default' else 't1'}/{'mem' if self.phase == 'memory' else 'speed'}"


UNITS = [Unit(stage, threads, phase) for threads, phase, stage in product(("default", "1"), ("speed", "memory"), STAGES)]


def _json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def file_signature(path: Path) -> dict:
    stat = path.stat()
    return {"size": stat.st_size, "mtime_ns": stat.st_mtime_ns, "inode": stat.st_ino}


def write_data_lock(ladder: Path, path: Path, plan_sha: str, bases: list[tuple[str, Path]] | None = None) -> dict:
    """Hash every ladder input and record it. An existing lock is verified by ``Campaign.data_lock``."""
    paths = {ladder.resolve(): datasets.file_sha256(ladder)}
    for dataset, entry in datasets.read_ladder(ladder)["datasets"].items():
        for rung in entry["rungs"]:
            for order in ("raw", "sorted"):
                source = datasets.resolve_ladder_input(ladder, dataset, rung, order)
                paths[source.path] = source.sha256
    files = {}
    for source, expected in sorted(paths.items()):
        signature = file_signature(source)
        if datasets.file_sha256(source) != expected or file_signature(source) != signature:
            raise CampaignError(f"ladder input checksum changed: {source}")
        files[str(source)] = {**signature, "sha256": expected}
    result = {"plan_sha256": plan_sha, "files": files}
    atomic_write_json(campaign_paths.encode(result, bases or []), path)
    return result


def lock_digest(lock: dict, bases: list[tuple[str, Path]]) -> str:
    """Location-independent identity of a data lock: the inputs and their contents.

    ``ladder.json`` stores paths relative to the checkout, so it is identified without them.
    """
    rows = []
    for name, row in lock["files"].items():
        sha = row["sha256"]
        if Path(name).name == "ladder.json":
            ladder = _json(Path(name))
            for dataset in ladder["datasets"].values():
                for rung in dataset["rungs"].values():
                    for order in ("raw", "sorted"):
                        rung[order].pop("path")
            sha = hashlib.sha256(json.dumps(ladder, sort_keys=True).encode()).hexdigest()
        rows.append((campaign_paths.encode(name, bases), sha))
    return hashlib.sha256(json.dumps([lock["plan_sha256"], sorted(rows)]).encode()).hexdigest()


def verify_data_lock(lock: dict, plan_sha: str, *, rehash: bool = False) -> None:
    if lock["plan_sha256"] != plan_sha:
        raise CampaignError("data lock belongs to another plan")
    for filename, row in lock["files"].items():
        path = Path(filename)
        signature = {key: row[key] for key in ("size", "mtime_ns", "inode")}
        if file_signature(path) != signature or (rehash and datasets.file_sha256(path) != row["sha256"]):
            raise CampaignError(f"locked input changed: {path}")


def checked_measurement_hash() -> str:
    sources = metadata.measurement_code_files(tuple(RUNNERS.values()), REPO)
    output = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", *map(str, sources)],
        cwd=REPO, capture_output=True, text=True, check=True,
    )
    if output.stdout.strip():
        raise CampaignError("measurement sources must be clean:\n" + output.stdout)
    return metadata.measurement_code_hash(tuple(RUNNERS.values()), REPO)


def checkpoint_counts(cases: list[dict], phase: str) -> dict:
    statuses = Counter()
    settled = 0
    for case in cases:
        old = runner.read_checkpoint(Path(case["checkpoint"]))
        state = runner.checkpoint_state(old, case, phase)
        settled += state == "settled"
        statuses[old.get("status", state) if old else state] += 1
    return {"expected": len(cases), "settled": settled, "statuses": dict(statuses)}


def unit_done(counts: dict) -> bool:
    return counts["expected"] > 0 and counts["expected"] == counts["settled"]


def run_command(command: list[str], env: dict, log: Path) -> int:
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as handle:
        handle.write(f"\n[{now()}] launching {command!r}\n")
        handle.flush()
        return subprocess.run(
            command, cwd=REPO, env=env, stdout=handle, stderr=subprocess.STDOUT, pass_fds=lock_fds(), check=False,
        ).returncode


class Campaign:
    def __init__(self, plan_file: Path, root: Path, data_dir: Path, *, smoke: bool = False):
        self.root, self.data_dir, self.smoke = root.resolve(), data_dir.resolve(), smoke
        relative = self.root.relative_to(REPO) if self.root.is_relative_to(REPO) else None
        if self.root.is_relative_to((REPO / "data").resolve()) or self.root.is_relative_to(self.data_dir):
            raise CampaignError("campaign output must be outside the source data directories")
        if relative and relative.parts[:1] == ("benchmarks",) and "results" in relative.parts:
            raise CampaignError("campaign output must be outside legacy benchmark result directories")
        if smoke != (smoke_root(root) is not None and smoke_root(self.root) is not None) or (not smoke and smoke_root(root)):
            raise CampaignError("G0 requires results_smoke, and other runs refuse results_smoke")
        self.state = self.root / "campaign_state"
        self.ladder = self.root / "ladder" / "ladder.json"
        self.lock_path = self.state / "data.lock"
        self.ledger_path = self.state / "ledger.json"
        self.plan = _json(plan_file)
        self.plan_sha = datasets.file_sha256(plan_file)
        if self.plan["schema_version"] != 1 or self.plan["wave"] != 1 or self.plan["iterations"] != 5 or self.plan["timeout_seconds"] != 1800:
            raise CampaignError("frozen plan protocol does not match Wave 1")
        # Order matters: the root and the data directory can both sit inside the repository.
        self.bases = [("root", self.root), ("data", self.data_dir), ("repo", REPO)]
        if self.ledger_path.exists():
            self.ledger = self.decode(_json(self.ledger_path))
            if self.ledger.get("plan_sha256") != self.plan_sha:
                raise CampaignError("frozen plan SHA does not match the campaign ledger")
        else:
            self.ledger = {"plan_sha256": self.plan_sha, "units": {}, "gates": {}, "accepted_drift": []}

    def decode(self, value: dict) -> dict:
        return campaign_paths.decode(value, self.bases, os.environ.get("FASTMOB_RESUME_OLD_ROOT"), REPO)

    def save(self) -> None:
        atomic_write_json(campaign_paths.encode(self.ledger, self.bases), self.ledger_path)

    def migrate(self) -> None:
        """Rewrite an existing ledger with relative paths. Call only while holding the campaign lock."""
        if self.ledger_path.exists():
            self.save()

    def build_ladder(self) -> Path:
        result = build_user_ladder(self.data_dir, self.ladder.parent, self.plan["seed"])
        return result

    def data_lock(self) -> dict:
        recorded = self.ledger.get("data_lock_sha256")
        if not self.lock_path.exists():
            lock = write_data_lock(self.ladder, self.lock_path, self.plan_sha, self.bases)
            if recorded not in (None, lock_digest(lock, self.bases)):
                raise CampaignError("data lock SHA does not match the campaign ledger")
        else:
            raw_sha = datasets.file_sha256(self.lock_path)
            lock = self.decode(_json(self.lock_path))
            if lock["plan_sha256"] != self.plan_sha:
                raise CampaignError("data lock belongs to another plan")
            # Ledgers from older code recorded the lock file's own hash.
            if recorded not in (None, raw_sha, lock_digest(lock, self.bases)):
                raise CampaignError("data lock SHA does not match the campaign ledger")
            for name, row in lock["files"].items():
                path = Path(name)
                if path.name != "ladder.json" and datasets.file_sha256(path) != row["sha256"]:
                    raise CampaignError(f"locked input changed: {path}")
                # A copied checkout has new inodes and mtimes; the contents were just verified.
                row.update(file_signature(path))
                if path.name == "ladder.json":
                    row["sha256"] = datasets.file_sha256(path)
            atomic_write_json(campaign_paths.encode(lock, self.bases), self.lock_path)
        self.ledger["data_lock_sha256"] = lock_digest(lock, self.bases)
        self.save()
        return lock

    def preflight(self, *, full: bool = False) -> tuple[dict, dict]:
        facts, envs = campaign_preflight.preflight(
            self.root, self.plan["fastmob_version"], data_dir=self.data_dir, check_manifest=full,
            previous_host=self.ledger.get("host_baseline"), previous_envs=self.ledger.get("env_ids"),
        )
        self.ledger.setdefault("host_baseline", facts)
        self.ledger.setdefault("env_ids", {library: row["env_id"] for library, row in envs.items()})
        self.save()
        return facts, envs

    def measurement_hash(self, accept_drift: str | None) -> str:
        digest = checked_measurement_hash()
        old = self.ledger.get("code_hash")
        if old and digest != old:
            if not accept_drift:
                raise CampaignError("measurement code changed. Resolve drift before resuming")
            entry = {"old": old, "new": digest, "reason": accept_drift, "timestamp": now(), "previous_gates": self.ledger["gates"]}
            self.ledger["accepted_drift"].append(entry)
            self.ledger["gates"] = {}
            print(f"Accepted measurement code drift. {accept_drift}", flush=True)
        self.ledger["code_hash"] = digest
        self.save()
        return digest

    def arguments(self, unit: Unit, host: str) -> tuple[list[str], Path]:
        suite, dataset, tier = STAGES[unit.stage]
        run_dir = self.root / "runs" / host / ("default" if unit.threads == "default" else "threads1") / suite
        rungs = self.plan["smoke_rungs" if self.smoke else "measured_rungs"][dataset]
        command = [
            sys.executable, str(REPO / RUNNERS[suite]), "--output-dir", str(run_dir), "--phase", unit.phase,
            "--threads", unit.threads, "--iterations", str(self.plan["iterations"]),
            "--case-timeout-seconds", str(self.plan["timeout_seconds"]), "--order", "both",
            "--pair-seed", str(self.plan["seed"]), "--ladder", str(self.ladder), "--rungs", *rungs,
        ]
        if suite == "preprocessing":
            command.extend(["--data-path", str(self.data_dir / "geolife_sorted_full.csv"), "--operations"])
        else:
            command.append("--names")
        command.extend(self.plan["suites"][suite][tier])
        if unit.threads == "1" and not self.smoke:
            multithreaded = self.ledger.get("multi_threaded_libraries")
            if multithreaded is None:
                raise CampaignError("default speed must settle before the threads=1 pass")
            # The list is campaign-wide; each runner rejects libraries it does not wrap.
            compared = self.plan["suites"][suite]["comparison_libraries"].values()
            available = {"fastmob"}.union(*compared)
            command.extend(["--case-libraries", *(name for name in multithreaded if name in available)])
        return command, run_dir

    def case_plan(self, command: list[str], run_dir: Path, data_lock: dict, code_hash: str, environments: dict) -> list[dict]:
        response = subprocess.run(
            [*command, "--list-cases"], cwd=REPO, capture_output=True, text=True, check=True, pass_fds=lock_fds(),
        )
        cases = json.loads(response.stdout)
        for case in cases:
            env_id = environments[case["library"]]["env_id"]
            path = runner.checkpoint_path(run_dir / "checkpoints", case["library"], case["backend"], env_id, case["case_file"])
            sha = data_lock["files"].get(str(Path(case["data_path"]).resolve()), {}).get("sha256")
            if sha is None:
                raise CampaignError(f"planned input is outside the data lock: {case['data_path']}")
            case.update(code_hash=code_hash, data_file_sha256=sha, env_id=env_id, checkpoint=str(path))
        return cases

    def status(self) -> dict:
        status = {}
        for unit in UNITS:
            old = self.ledger["units"].get(unit.name, {})
            cases = old.get("cases", [])
            counts = checkpoint_counts(cases, unit.phase)
            state = old.get("status", "pending")
            if unit_done(counts) and state not in {"failed", "partial"}:
                state = "done"
            elif state == "done":
                state = "partial"
            if cases and cases[0]["code_hash"] != self.ledger.get("code_hash"):
                state = "partial"
            status[unit.name] = {"status": state, **counts,
                                 **{key: old[key] for key in ("started", "finished", "reason") if key in old}}
        return {"root": str(self.root), "plan_sha256": self.plan_sha, "gates": self.ledger["gates"], "units": status}

    def run_unit(self, unit: Unit, cases: list[dict], command: list[str], environments: dict, code_hash: str) -> None:
        counts = checkpoint_counts(cases, unit.phase)
        entry = {"status": "running", "started": now(), "cases": cases, **counts}
        self.ledger["units"][unit.name] = entry
        self.save()
        if not cases:
            raise CampaignError(f"{unit.name}: runner listed zero cases")
        log = self.state / "logs" / (unit.name.replace("/", "_") + ".log")
        env = {**os.environ, "FASTMOB_BENCH_CODE_HASH": code_hash,
               "FASTMOB_BENCH_FASTMOB_ENV_ID": environments["fastmob"]["env_id"]}
        env.pop("FASTMOB_BENCH_SMOKE_INTERRUPT_AFTER", None)
        preserved = {}
        resume = self.ledger.get("smoke_resume")
        if self.smoke and not resume and counts["settled"] == 0 and unit.phase == "speed":
            resume = self.ledger["smoke_resume"] = {"unit": unit.name, "status": "interrupting"}
            self.save()
        if resume and resume["status"] == "interrupting" and resume["unit"] == unit.name:
            if counts["settled"] < 3:
                rc = run_command(command, {**env, "FASTMOB_BENCH_SMOKE_INTERRUPT_AFTER": "3"}, log)
                if rc != -signal.SIGKILL:
                    raise CampaignError(f"{unit.name}: planned G0 kill did not occur. See {log}")
            for case in cases:
                path = Path(case["checkpoint"])
                if path.exists():
                    preserved[path] = datasets.file_sha256(path)
            if len(preserved) != 3:
                raise CampaignError(f"{unit.name}: G0 kill preserved {len(preserved)} checkpoints, expected 3")
            self.ledger["smoke_resume"] = {"unit": unit.name, "checkpoints": {str(p): sha for p, sha in preserved.items()}, "status": "pending"}
            self.save()
        elif resume and resume["status"] == "pending" and resume["unit"] == unit.name:
            preserved = {Path(p): sha for p, sha in resume["checkpoints"].items()}
        for _ in range(2):
            counts = checkpoint_counts(cases, unit.phase)
            if unit_done(counts):
                break
            rc = run_command(command, env, log)
            if rc:
                entry.update(status="partial", reason=f"runner exited {rc}. See {log}", **checkpoint_counts(cases, unit.phase))
                self.save()
                raise CampaignError(entry["reason"])
        counts = checkpoint_counts(cases, unit.phase)
        if preserved:
            if any(datasets.file_sha256(path) != sha for path, sha in preserved.items()):
                raise CampaignError(f"{unit.name}: G0 resume changed a settled checkpoint")
            self.ledger["smoke_resume"]["status"] = "pass"
        reason = self.smoke_failure(cases, unit.phase) if self.smoke else None
        if not unit_done(counts) or reason:
            entry.update(status="failed", reason=reason or "cases remain unsettled after retry", finished=now(), **counts)
            self.save()
            raise CampaignError(f"{unit.name}: {entry['reason']}. See {log}")
        entry.update(status="done", finished=now(), **counts)
        self.save()
        print(f"{unit.name} done. {counts['settled']}/{counts['expected']} cases settled.", flush=True)

    @staticmethod
    def smoke_failure(cases: list[dict], phase: str) -> str | None:
        for case in cases:
            row = runner.read_checkpoint(Path(case["checkpoint"])) or {}
            statuses = row.get("memory_status", {})
            if (row.get("status") == "error" or (row.get("status") == "skipped" and not row.get("reason"))
                    or (phase == "memory" and any(value in {"error", "unavailable"} for value in statuses.values()))):
                return f"{case['case_file']} ({case['library']}) ended with {row.get('reason') or statuses}"
        return None

    def multithreaded(self) -> None:
        libraries = {"fastmob"}
        for stage in STAGES:
            entry = self.ledger["units"].get(f"{stage}/d/speed", {})
            if entry.get("status") != "done":
                raise CampaignError("all default speed units must settle before classifying libraries")
            for case in entry["cases"]:
                row = runner.read_checkpoint(Path(case["checkpoint"])) or {}
                if row.get("status") != "ok":
                    continue
                ratio = row.get("cpu_ratio")
                if ratio is None:
                    raise CampaignError(f"CPU accounting is missing for completed case {case['checkpoint']}")
                if ratio >= 1.5:
                    libraries.add(row["library"])
        self.ledger["multi_threaded_libraries"] = sorted(libraries)
        self.save()

    def require_gate(self, name: str) -> dict:
        gate = self.ledger["gates"].get(name) or {}
        if gate.get("status") != "pass" and not (name in {"G2-initial", "G2-final", "G1-final"} and gate.get("status") == "owner waived"):
            raise CampaignError(f"{name} gate has not passed")
        return gate

    def store_gate(self, name: str, result: dict) -> None:
        self.ledger["gates"][name] = {**result, "timestamp": now()}
        self.save()
        if result["status"] != "pass":
            raise CampaignError(f"{name} gate failed. See {self.ledger_path}")

    def correctness(self, environments: dict, facts: dict, code_hash: str) -> None:
        from benchmarks.correctness.run import run_correctness

        self.require_gate("G0")
        previous = self.ledger["gates"].get("V0")
        if previous:
            self.require_gate("V0")
            return
        tiers = {suite: entry["tier1"] for suite, entry in self.plan["suites"].items()}
        report = run_correctness(tiers, self.ladder, environments, self.root, facts["host_slug"], code_hash)
        self.store_gate("V0", {
            "status": report["status"], "verdicts": dict(Counter(row["correctness"] for row in report["verdicts"])),
            "failures": [row for row in report["invariance"] if not row["passed"]],
        })

    def export(self, output: Path) -> None:
        if run_command(
            ["bash", str(REPO / "scripts/reproduce.sh"), "export", str(self.root), "--out", str(output)],
            dict(os.environ), self.state / "logs/export.log",
        ):
            raise CampaignError(f"export failed. See {self.state / 'logs/export.log'}")

    def review(self, name: str, *, final: bool) -> None:
        previous = self.ledger["gates"].get(name)
        if previous:
            self.require_gate(name)
            return
        output = self.state / "review" / name
        self.export(output)
        rows, _ = results_export.collect([self.root])
        pairs = results_export.comparisons(rows, results_export.collect_verdicts([self.root]))
        flagged = []
        for pair in pairs:
            if not pair["digest_disagreement"] or pair["correctness"] != "pass":
                continue
            # Matched events allow up to 1% count drift. Beyond that, G1 requires investigation.
            candidates = [row for row in rows if all(row[key] == pair[key] for key in results_export.GROUP_KEY)]
            fast = next(row for row in candidates if row["env_id"] == pair["fastmob_env_id"] and row["backend"] == pair["fastmob_backend"])
            other = next(row for row in candidates if row["env_id"] == pair["library_env_id"] and row["comparison_mode"] == pair["comparison_mode"])
            relative = 0.01 if pair["suite"] == "preprocessing" else 0
            if abs(fast["output_rows"] - other["output_rows"]) > relative * fast["output_rows"]:
                flagged.append({"operation": pair["operation"], "library": pair["library"], "rung": pair["rung"],
                                "reason": "output count disagrees with a V0-passing pair"})
        if final:
            keyed = {}
            for row in rows:
                if row["library"] == "fastmob" and row["status"] == "ok" and row["average_seconds"] is not None:
                    key = tuple(row[key] for key in ("suite", "operation", "rung", "size", "host", "code_hash", "threads", "env_id", "backend"))
                    keyed.setdefault(key, {})[row["order"]] = row
            for key, pair in keyed.items():
                sorted_row, indexed_row = pair.get("presorted"), pair.get("indexed")
                if (sorted_row and indexed_row and sorted_row["presorted_kwarg"]
                        and sorted_row["average_seconds"] > indexed_row["average_seconds"] * 1.2):
                    flagged.append({"case": key, "reason": "Presorted exceeded Indexed time by more than 20%"})
        self.store_gate(name, {
            "status": "fail" if flagged else "pass", "flagged": flagged, "export": str(output),
            "correctness_exclusions": dict(Counter(pair["correctness"] for pair in pairs if pair["correctness"] != "pass")),
            "digest_disagreements": sum(pair["digest_disagreement"] for pair in pairs),
            "censored": dict(Counter((row["status"] for row in rows if row["status"] == "timeout" or row["censored_by_rung"]))),
            "not_single_threaded": sum(row["not_single_threaded"] for row in rows),
        })

    def probe(self, name: str, facts: dict, environments: dict, code_hash: str) -> None:
        from benchmarks.preprocessing import run_table_benchmarks as pp

        previous = self.ledger["gates"].get(name)
        if previous:
            self.require_gate(name)
            return
        source_unit = Unit("A1", "default", "speed")
        entry = self.ledger["units"].get(source_unit.name, {})
        if entry.get("status") != "done":
            raise CampaignError("G2 requires the A1 default speed checkpoints")
        argv, _ = self.arguments(source_unit, facts["host_slug"])
        options = pp.parse_args(argv[2:])
        probes, failed = [], False
        specs = self.ledger.get("g2_probe_amendment", {}).get("probes", self.plan["stability_probes"])
        for index, spec in enumerate(specs, 1):
            case = next((case for case in pp.build_cases(options) if all(getattr(case, k) == v for k, v in spec.items())), None)
            planned = next((case for case in entry["cases"] if all(case.get(k) == v for k, v in spec.items())), None)
            if not case or not planned:
                raise CampaignError(f"G2 probe has no planned A1 case: {spec}")
            original = runner.read_checkpoint(Path(planned["checkpoint"])) or {}
            mean = original.get("average_seconds")
            readings = []
            if original.get("status") != "ok" or not isinstance(mean, (int, float)) or mean < 1:
                failed = True
            else:
                for repeat in range(1, 4):
                    observation = pp.measure_case(case, options)
                    current = observation.get("average_seconds")
                    passed = observation["status"] == "ok" and current is not None and abs(current - mean) <= 0.05 * mean
                    failed |= not passed
                    readings.append({"mean": current, "status": observation["status"], "passed": passed})
                    atomic_write_json(
                        {**observation, "env_id": environments[case.library]["env_id"], "code_hash": code_hash},
                        self.root / "probes" / name / f"case{index}-repeat{repeat}.json",
                    )
            probes.append({"case": spec, "baseline_mean": mean, "repeat": readings})
        self.store_gate(name, {"status": "fail" if failed else "pass", "probes": probes})

    def amend_g2(self, reason: str) -> None:
        if not reason.strip() or self.ledger.get("g2_probe_amendment"):
            raise CampaignError("G2 amendment requires a reason and may only be recorded once")
        old = self.ledger["gates"].get("G2-initial")
        if not old or old.get("status") != "fail":
            raise CampaignError("G2 amendment requires a failed initial gate")
        specs = [
            {"backend": "pandas", "library": "fastmob", "operation": "compress", "order": "raw", "rung": "g182"},
            {"backend": "polars", "library": "fastmob", "operation": "compress", "order": "raw", "rung": "g182"},
            self.plan["stability_probes"][2],
        ]
        self.ledger["g2_probe_amendment"] = {"reason": reason, "timestamp": now(), "probes": specs, "previous_gate": old}
        del self.ledger["gates"]["G2-initial"]
        self.save()

    def waive_g1(self, reason: str) -> None:
        old = self.ledger["gates"].get("G1-final", {})
        if not reason.strip() or old.get("status") != "fail":
            raise CampaignError("G1 waiver requires a reason and a failed final gate")
        self.ledger["gates"]["G1-final"] = {"status": "owner waived", "reason": reason, "timestamp": now(), "failed_gate": old}
        self.save()

    def waive_g2(self, reason: str, *, final: bool = False) -> None:
        name = "G2-final" if final else "G2-initial"
        old = self.ledger["gates"].get(name, {})
        if not reason.strip() or old.get("status") != "fail":
            raise CampaignError(f"G2 waiver requires a reason and a failed {'final' if final else 'initial'} gate")
        self.ledger["gates"][name] = {"status": "owner waived", "reason": reason, "timestamp": now(), "failed_gate": old}
        self.save()

    def run_wave(self, *, published: Path, only: str | None, until: str | None, accept_drift: str | None) -> None:
        code_hash = self.measurement_hash(accept_drift)
        relocated = bool(os.environ.get("FASTMOB_RESUME_OLD_ROOT") and self.ledger.get("data_lock_sha256"))
        facts, environments = self.preflight(full=not relocated)
        self.build_ladder()
        locked = self.data_lock()
        if not self.smoke:
            gate = self.require_gate("G0")
            if gate["code_hash"] != code_hash or gate["env_ids"] != self.ledger["env_ids"]:
                raise CampaignError("G0 approval belongs to a different measurement code or environment")
            if [tuple(row) for row in gate["input_hashes"]] != self.input_hashes(locked):
                raise CampaignError("G0 approval belongs to a different set of locked inputs")
            self.correctness(environments, facts, code_hash)

        for unit in UNITS:
            if only and unit.name != only and self.ledger["units"].get(unit.name, {}).get("status") != "done":
                raise CampaignError(f"{only} cannot bypass incomplete earlier unit {unit.name}")
            argv, output = self.arguments(unit, facts["host_slug"])
            cases = self.case_plan(argv, output, locked, code_hash, environments)
            previous = self.ledger["units"].get(unit.name, {})
            if only != unit.name and previous.get("status") == "done" and unit_done(checkpoint_counts(cases, unit.phase)):
                self.after_unit(unit, facts, environments, code_hash, published, locked, just_ran=False)
            else:
                if only and only != unit.name:
                    raise CampaignError(f"{only} cannot bypass stale earlier unit {unit.name}")
                verify_data_lock(locked, self.plan_sha)
                self.preflight()
                self.run_unit(unit, cases, argv, environments, code_hash)
                self.after_unit(unit, facts, environments, code_hash, published, locked, just_ran=True)
            if unit.name in {only, until} and unit != UNITS[-1]:
                return
        if self.smoke:
            if self.ledger.get("smoke_resume", {}).get("status") != "pass":
                raise CampaignError("G0 kill-and-resume has not been verified")
            estimate = self.estimate()
            self.store_gate("G0", {
                "status": "pass", "code_hash": code_hash, "env_ids": self.ledger["env_ids"], "estimate": estimate,
                "input_hashes": self.input_hashes(locked),
            })
            print(json.dumps(estimate, indent=2))

    @staticmethod
    def input_hashes(data_lock: dict) -> list[tuple[str, str]]:
        return sorted((Path(name).name, file["sha256"]) for name, file in data_lock["files"].items() if Path(name).suffix == ".csv")

    def after_unit(
        self, unit: Unit, facts: dict, environments: dict, code_hash: str, published: Path, locked: dict, *, just_ran: bool,
    ) -> None:
        if self.smoke:
            return
        if unit.name == "A1/d/speed":
            self.review("G1-initial", final=False)
        if unit.name in {"A2/d/speed", UNITS[-1].name}:
            gate = "G2-initial" if unit.name == "A2/d/speed" else "G2-final"
            if gate not in self.ledger["gates"]:
                verify_data_lock(locked, self.plan_sha)
                self.preflight()
            self.probe(gate, facts, environments, code_hash)
        if unit.name == "B2/d/speed":
            self.multithreaded()
        if unit == UNITS[-1]:
            self.review("G1-final", final=True)
        if just_ran or not (published / "RESULTS.md").exists():
            self.export(published)

    def estimate(self) -> dict:
        result = {}
        ladder = datasets.read_ladder(self.ladder)["datasets"]
        limit = self.plan["timeout_seconds"]
        for unit in UNITS:
            entry = self.ledger["units"].get(unit.name, {})
            if entry.get("status") != "done":
                raise CampaignError(f"G0 estimate requires {unit.name} to be done")
            _, dataset, _ = STAGES[unit.stage]
            groups = {}
            for case in entry["cases"]:
                key = tuple(case[field] for field in ("operation", "library", "backend", "order"))
                groups.setdefault(key, []).append(case)
            counts = [ladder[dataset]["rungs"][rung]["rows"] for rung in self.plan["measured_rungs"][dataset]]
            estimate, pessimistic, hard_bound = 0.0, 0.0, 0
            modes = ("speed",) if unit.phase == "speed" else runner.MEMORY_MODES
            for group in groups.values():
                for mode in modes:
                    points = []
                    for case in group:
                        row = runner.read_checkpoint(Path(case["checkpoint"])) or {}
                        if mode == "speed":
                            duration = row.get("wall_elapsed_seconds") or row.get("elapsed_seconds")
                            status = row.get("status")
                        else:
                            reading = row.get("memory_modes", {}).get(mode, {})
                            duration, status = reading.get("wall_elapsed_seconds"), reading.get("status")
                        points.append((case["size"], duration if status == "ok" else None))
                    if len(group) == 1 and group[0]["size"] == "fixed_pair":
                        contribution = min(limit, points[0][1] or limit)
                        estimate += contribution
                        pessimistic += contribution
                        hard_bound += limit
                    else:
                        estimate += forecast(points, counts, limit)
                        pessimistic += forecast(points, counts, limit, exponent=3)
                        hard_bound += len(counts) * limit
            result[unit.name] = {"estimate_seconds": round(estimate), "pessimistic_seconds": round(pessimistic),
                                 "hard_bound_seconds": hard_bound}
        return result


def forecast(points: list[tuple], rungs: list[int], limit: int, *, exponent: float | None = None) -> float:
    if len(points) != 2 or any(not time or not isinstance(rows, int) or rows <= 0 for rows, time in points):
        return float(limit * len(rungs))
    (n1, t1), (n2, t2) = sorted(points)
    if n1 == n2:
        return float(limit * len(rungs))
    b = exponent if exponent is not None else max(1, math.log(t2 / t1) / math.log(n2 / n1))
    # Clamp in log-space before exponentiation so steep estimates cannot overflow.
    total = 0.0
    for n in rungs:
        log_time = math.log(t2) + b * math.log(n / n2)
        if log_time >= math.log(limit):
            return total + limit
        total += math.exp(log_time)
    return total


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO / "results")
    parser.add_argument("--smoke-root", type=Path, default=REPO / "results_smoke")
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR)
    parser.add_argument("--plan-file", type=Path, default=PLAN_FILE)
    parser.add_argument("--published", type=Path, default=REPO / "published")
    sub = parser.add_subparsers(dest="command", required=True)
    plan = sub.add_parser("plan")
    plan.add_argument("--freeze", action="store_true")
    plan.add_argument("--seed", type=int, default=42)
    amendment = sub.add_parser("amend-g2")
    amendment.add_argument("--reason", required=True)
    waiver = sub.add_parser("waive-g2")
    waiver.add_argument("--reason", required=True)
    waiver.add_argument("--final", action="store_true", help="waive the failed G2-final gate instead of G2-initial")
    g1_waiver = sub.add_parser("waive-g1")
    g1_waiver.add_argument("--reason", required=True)
    for command in ("ladder", "lock-data", "preflight", "status", "run", "smoke", "probe", "estimate"):
        piece = sub.add_parser(command)
        if command in {"run", "smoke"}:
            selection = piece.add_mutually_exclusive_group()
            selection.add_argument("--unit", choices=[unit.name for unit in UNITS])
            selection.add_argument("--until", choices=[unit.name for unit in UNITS])
            piece.add_argument("--accept-drift", metavar="REASON")
        elif command == "status":
            piece.add_argument("--smoke", action="store_true")
        elif command == "estimate":
            piece.add_argument("--accept", metavar="OWNER_APPROVAL")
        elif command == "probe":
            piece.add_argument("--final", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.command == "plan":
            if args.freeze:
                freeze(args.plan_file, args.seed)
            else:
                print(json.dumps(_json(args.plan_file), indent=2))
            return 0
        smoke = args.command == "smoke" or getattr(args, "smoke", False)
        root = args.smoke_root if smoke else args.root
        if args.command == "status":
            campaign = Campaign(args.plan_file, root, args.data_dir, smoke=smoke)
            print(json.dumps(campaign.status(), indent=2))
            return 0
        with campaign_lock():
            campaign = Campaign(args.plan_file, root, args.data_dir, smoke=smoke)
            campaign.migrate()
            if args.command == "waive-g1":
                campaign.waive_g1(args.reason)
            elif args.command == "waive-g2":
                campaign.waive_g2(args.reason, final=args.final)
            elif args.command == "amend-g2":
                campaign.amend_g2(args.reason)
            elif args.command == "ladder":
                print(campaign.build_ladder())
            elif args.command == "lock-data":
                print(json.dumps(campaign.data_lock(), indent=2))
            elif args.command == "preflight":
                campaign.measurement_hash(None)
                facts, envs = campaign.preflight(full=True)
                campaign.build_ladder()
                campaign.data_lock()
                print(json.dumps({"host": facts, "envs": envs}, indent=2))
            elif args.command in {"run", "smoke"}:
                campaign.run_wave(published=args.published.resolve(), only=args.unit, until=args.until, accept_drift=args.accept_drift)
            elif args.command == "estimate":
                source = Campaign(args.plan_file, args.smoke_root, args.data_dir, smoke=True)
                gate = source.require_gate("G0")
                print(json.dumps(gate["estimate"], indent=2))
                if args.accept:
                    if gate["code_hash"] != checked_measurement_hash():
                        raise CampaignError("G0 estimate was measured with different code")
                    campaign.store_gate("G0", {**gate, "owner_approval": args.accept})
            elif args.command == "probe":
                code_hash = campaign.measurement_hash(None)
                stage = UNITS[-1].name if args.final else "A2/d/speed"
                if campaign.ledger["units"].get(stage, {}).get("status") != "done":
                    raise CampaignError(f"probe requires {stage}")
                campaign.require_gate("G0")
                campaign.require_gate("V0")
                lock = campaign.data_lock()
                verify_data_lock(lock, campaign.plan_sha, rehash=True)
                facts, envs = campaign.preflight()
                campaign.probe("G2-final" if args.final else "G2-initial", facts, envs, code_hash)
        return 0
    except (CampaignError, campaign_preflight.PreflightError, LockUnavailable, OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
