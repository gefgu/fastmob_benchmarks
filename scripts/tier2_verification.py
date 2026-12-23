#!/usr/bin/env python3
"""Run the existing correctness pass on the tier-2 operations that the campaign's V0 gate skipped.

The campaign verifies only tier-1 operations (scripts/campaign.py), so every comparison on a tier-2 operation is
exported as "unverified". This script calls the unchanged ``benchmarks.correctness.run.run_correctness`` on the
tier-2 operations of both suites, with all their comparison libraries, on the same 10,000-row check inputs and
orders as V0. Nothing is timed. Verdicts are written to results/tier2_verification/correctness/<host>/<fastmob_env>/
and are stamped with the campaign's ledger code hash (no measured code changes, as for scripts/pymove_supplement.py).

    FASTMOB_ALLOW_KERNEL_DRIFT=1 FASTMOB_ALLOW_GOVERNOR_DRIFT=1 FASTMOB_RESUME_OLD_ROOT=<old root> \
        python scripts/tier2_verification.py
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

import pymove_supplement as ps  # noqa: E402
from benchmarks._common import datasets  # noqa: E402
from benchmarks._common.campaign_lock import campaign_lock  # noqa: E402
from scripts import campaign  # noqa: E402


class Tier2(ps.Supplement):
    def __init__(self, args: argparse.Namespace):
        super().__init__(args)
        self.state = self.root / "tier2_verification"

    def correctness(self) -> None:
        from benchmarks.correctness.run import run_correctness

        ops = {suite: list(self.plan["suites"][suite]["tier2"]) for suite in ("preprocessing", "measures")}
        report = run_correctness(ops, self.campaign.ladder, self.environments, self.state, self.host, self.code_hash)
        counts: dict[str, int] = {}
        for verdict in report["verdicts"]:
            counts[verdict["correctness"]] = counts.get(verdict["correctness"], 0) + 1
        print(json.dumps({"status": report["status"], "verdicts": len(report["verdicts"]), "counts": counts}, indent=1))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=REPO / "results")
    parser.add_argument("--plan-file", type=Path, default=campaign.PLAN_FILE)
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR)
    parser.add_argument("--published", type=Path, default=REPO / "published")
    args = parser.parse_args()
    args.all_ops = False
    tier2 = Tier2(args)
    with campaign_lock():
        tier2.prepare(preflight=True)
        tier2.correctness()
    return 0


if __name__ == "__main__":
    sys.exit(main())
