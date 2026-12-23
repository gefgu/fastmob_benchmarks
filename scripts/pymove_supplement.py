#!/usr/bin/env python3
"""Run the PyMove supplement next to a finished Wave 1 campaign, without touching the campaign's ledger.

PyMove is not part of the frozen plan (``benchmarks/campaign_plan.json``), so ``scripts/campaign.py`` never
schedules it and, once the runner files carry the PyMove patch, refuses to resume (measurement code drift).
This driver replays the *default-thread* units of the campaign with the exact arguments
``Campaign.arguments`` would use, restricted to ``--case-libraries pymove``, and writes into the campaign's own
checkpoint directories so ``scripts/export_results.py`` pairs PyMove with the fastmob rows already there.

    python scripts/pymove_supplement.py check                 # invariance + environment checks, no measurement
    python scripts/pymove_supplement.py plan  [--all-ops]     # print the commands and case counts
    python scripts/pymove_supplement.py correctness [--all-ops]
    python scripts/pymove_supplement.py run   [--all-ops] [--unit A1/d/speed]
    python scripts/pymove_supplement.py export

Rows are stamped with the campaign's ledger ``code_hash`` (``FASTMOB_BENCH_CODE_HASH``) so the exporter groups
them with the fastmob rows of the same rung. That is only honest because ``check`` proves the patch leaves the
case plan of every other library byte-identical; the stamp, the live hash and the patch digests are recorded
in ``<root>/pymove_supplement/supplement.json``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from benchmarks._common import datasets, metadata, runner  # noqa: E402
from benchmarks._common.campaign_lock import campaign_lock, lock_fds  # noqa: E402
from benchmarks._common.output import atomic_write_json  # noqa: E402
from scripts import campaign, campaign_preflight  # noqa: E402

LIBRARY = "pymove"
# Equivalent (or near-equivalent) pairings run by default; the non-equivalent ones are slow (quadratic in the
# number of detected segments) and only informative about speed, so they are opt-in.
CORE_OPS = {
    "preprocessing": ["filter", "segment_observation_gap"],
    "measures": ["jump_lengths", "waiting_times", "distance_straight_line", "maximum_distance"],
}
EXTRA_OPS = {"preprocessing": ["segment_stop", "stay_locations", "compress"], "measures": []}
# Default-thread units only: PyMove is single-threaded (cpu_ratio ~ 1), so the exporter reuses these rows for
# threads=1 (``threads1_reused``) because the ledger's multi_threaded_libraries does not list it.
UNITS = [u for u in campaign.UNITS if u.threads == "default"]


def selected_ops(suite: str, tier_ops: list[str], include_all: bool) -> list[str]:
    wanted = CORE_OPS[suite] + (EXTRA_OPS[suite] if include_all else [])
    return [op for op in tier_ops if op in wanted]


class Supplement:
    def __init__(self, args: argparse.Namespace):
        self.args = args
        self.root = args.root.resolve()
        self.campaign = campaign.Campaign(args.plan_file, self.root, args.data_dir.resolve())
        self.ledger = self.campaign.ledger
        self.plan = self.campaign.plan
        self.state = self.root / "pymove_supplement"
        runs = self.root / "runs"
        hosts = sorted(path.name for path in runs.iterdir() if (path / "default").is_dir())
        if len(hosts) != 1:
            raise SystemExit(f"expected exactly one host under {runs}, found {hosts}")
        self.host = hosts[0]
        self.code_hash = self.ledger["code_hash"]
        self.fastmob_env = self.ledger["env_ids"]["fastmob"]

    # ---- command construction -------------------------------------------------------------------------------
    def command(self, unit: campaign.Unit, *, planned_only_pymove: bool) -> tuple[list[str], Path]:
        argv, run_dir = self.campaign.arguments(unit, self.host)
        suite = campaign.STAGES[unit.stage][0]
        tier = campaign.STAGES[unit.stage][2]
        flag = "--operations" if suite == "preprocessing" else "--names"
        cut = argv.index(flag)
        operations = selected_ops(suite, self.plan["suites"][suite][tier], self.args.all_ops)
        argv = argv[: cut]
        if planned_only_pymove:
            if not operations:
                return [], run_dir
            argv += [flag, *operations, "--case-libraries", LIBRARY]
            output = self.state / "runs" / suite  # summary JSON/tables only; checkpoints go to the campaign dir
            argv[argv.index("--output-dir") + 1] = str(output)
            argv += ["--checkpoint-dir", str(run_dir / "checkpoints")]
        else:  # the unmodified plan, used to prove the patch changes nothing for the other libraries
            argv += [flag, *self.plan["suites"][suite][tier]]
        return argv, run_dir

    def environment(self) -> dict[str, str]:
        return {**os.environ, "FASTMOB_BENCH_CODE_HASH": self.code_hash, "FASTMOB_BENCH_FASTMOB_ENV_ID": self.fastmob_env}

    # ---- checks ---------------------------------------------------------------------------------------------
    def check(self) -> dict:
        report = {"units": {}, "problems": []}
        live = metadata.measurement_code_hash(tuple(campaign.RUNNERS.values()), REPO)
        report["ledger_code_hash"], report["live_code_hash"] = self.code_hash, live
        for unit in UNITS:
            argv, _ = self.command(unit, planned_only_pymove=False)
            listed = json.loads(subprocess.run([*argv, "--list-cases"], cwd=REPO, capture_output=True, text=True, check=True).stdout)
            # data_path is compared by file name: a relocated campaign (FASTMOB_RESUME_OLD_ROOT) keeps its old root in the ledger.
            fields = ("operation", "case_file", "library", "backend", "order", "rung", "size", "threads")
            key = lambda case: ({name: case[name] for name in fields}, Path(case["data_path"]).name)  # noqa: E731
            planned = [key(case) for case in self.ledger["units"][unit.name]["cases"]]
            identical = [key(case) for case in listed] == planned
            if not identical:
                report["problems"].append(f"{unit.name}: patched runner plans different cases than the ledger")
            wanted, _ = self.command(unit, planned_only_pymove=True)
            count = 0
            if wanted:
                count = len(json.loads(subprocess.run([*wanted, "--list-cases"], cwd=REPO, capture_output=True, text=True, check=True).stdout))
            report["units"][unit.name] = {"default_plan_identical": identical, "pymove_cases": count}
        env = metadata.preflight_environment(LIBRARY)
        if env["env_id"] != self.ledger["env_ids"][LIBRARY]:
            report["problems"].append(f"pymove environment id {env['env_id']} differs from the ledger {self.ledger['env_ids'][LIBRARY]}")
        return report

    # ---- execution ------------------------------------------------------------------------------------------
    def run_unit(self, unit: campaign.Unit) -> None:
        argv, run_dir = self.command(unit, planned_only_pymove=True)
        if not argv:
            print(f"{unit.name}: no PyMove operations in this stage")
            return
        data_lock = self.data_lock()
        cases = self.campaign.case_plan(argv, run_dir, data_lock, self.code_hash, self.environments)
        log = self.state / "logs" / (unit.name.replace("/", "_") + ".log")
        for attempt in range(2):
            counts = campaign.checkpoint_counts(cases, unit.phase)
            print(f"{unit.name}: {counts['settled']}/{counts['expected']} settled (attempt {attempt + 1})", flush=True)
            if campaign.unit_done(counts):
                break
            if campaign.run_command(argv, self.environment(), log):
                raise SystemExit(f"{unit.name}: runner failed, see {log}")
        counts = campaign.checkpoint_counts(cases, unit.phase)
        self.record(unit.name, counts)
        if not campaign.unit_done(counts):
            raise SystemExit(f"{unit.name}: cases remain unsettled {counts}")

    def data_lock(self) -> dict:
        """The campaign's data lock, remapped like ``Campaign.data_lock`` after a move (read-only: the ledger is not saved)."""
        lock = json.loads(self.campaign.lock_path.read_text())
        old_root = os.environ.get("FASTMOB_RESUME_OLD_ROOT")
        if old_root:
            previous = Path(old_root)
            lock["files"] = {
                str(REPO / Path(name).relative_to(previous)) if Path(name).is_relative_to(previous) else name: row
                for name, row in lock["files"].items()
            }
        campaign.verify_data_lock(lock, self.campaign.plan_sha)
        return lock

    def record(self, unit: str, counts: dict) -> None:
        path = self.state / "supplement.json"
        data = json.loads(path.read_text()) if path.exists() else {
            "note": "PyMove supplement run after the frozen Wave 1 campaign; rows carry the ledger code_hash.",
            "ledger_code_hash": self.code_hash,
            "live_code_hash": metadata.measurement_code_hash(tuple(campaign.RUNNERS.values()), REPO),
            "fastmob_env_id": self.fastmob_env, "pymove_env_id": self.ledger["env_ids"][LIBRARY], "units": {},
        }
        data["units"][unit] = counts
        atomic_write_json(data, path)

    def correctness(self) -> None:
        from benchmarks.correctness.run import run_correctness
        from benchmarks.measures import run_table_benchmarks as ms
        from benchmarks.preprocessing import run_table_benchmarks as pp

        ops = {suite: selected_ops(suite, [*self.plan["suites"][suite]["tier1"], *self.plan["suites"][suite]["tier2"]], self.args.all_ops)
               for suite in CORE_OPS}
        # Verdicts for PyMove only: every other library of an operation is left out so no stale "fail" is written.
        pp.comparison_libraries = lambda operation: [LIBRARY]  # type: ignore[assignment]
        ms.comparison_libraries = lambda operation: [LIBRARY]  # type: ignore[assignment]
        ladder = self.campaign.ladder
        report = run_correctness(ops, ladder, self.environments, self.state, self.host, self.code_hash)
        print(json.dumps({"status": report["status"], "verdicts": [(v["operation"], v["backend"], v["order"], v["correctness"], v["reason"]) for v in report["verdicts"]]}, indent=1))

    def export(self) -> None:
        command = ["bash", str(REPO / "scripts/reproduce.sh"), "export", str(self.root), "--out", str(self.args.published)]
        raise SystemExit(subprocess.run(command, cwd=REPO, check=False).returncode)

    def prepare(self, *, preflight: bool) -> None:
        facts, self.environments = campaign_preflight.preflight(
            self.root, self.plan["fastmob_version"], data_dir=self.campaign.data_dir, check_manifest=False,
            previous_host=self.ledger.get("host_baseline"), previous_envs=self.ledger.get("env_ids"),
        ) if preflight else (None, campaign_preflight.environment_facts(self.plan["fastmob_version"])[0])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPO / "results")
    parser.add_argument("--plan-file", type=Path, default=campaign.PLAN_FILE)
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR)
    parser.add_argument("--published", type=Path, default=REPO / "published")
    parser.add_argument("--all-ops", action="store_true", help="also run the non-equivalent segment_stop, stay_locations, compress")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "plan", "correctness", "run", "export"):
        piece = sub.add_parser(name)
        if name == "run":
            piece.add_argument("--unit", choices=[u.name for u in UNITS])
    args = parser.parse_args(argv)
    supplement = Supplement(args)
    if args.command == "check":
        supplement.prepare(preflight=False)
        report = supplement.check()
        print(json.dumps(report, indent=2))
        return 1 if report["problems"] else 0
    if args.command == "plan":
        supplement.prepare(preflight=False)
        for unit in UNITS:
            argv_, _ = supplement.command(unit, planned_only_pymove=True)
            print(unit.name, " ".join(argv_) or "(no PyMove operations)")
        return 0
    if args.command == "export":
        supplement.export()
    with campaign_lock():
        supplement.prepare(preflight=True)
        if args.command == "correctness":
            supplement.correctness()
        else:
            for unit in UNITS:
                if args.unit in {None, unit.name}:
                    supplement.run_unit(unit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
