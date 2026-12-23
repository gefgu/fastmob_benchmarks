#!/usr/bin/env python3
"""Dump the raw outputs of selected comparison pairs on the 10,000-row check inputs, for owner review.

The correctness pass normalises outputs inside its child process and keeps only the normalised form, so pairs whose
output the generic normaliser cannot read leave no data to look at. This script runs the same child code path
(``benchmarks.correctness.run.run_subject``) with the normaliser replaced by a plain serialiser, for fastmob (pandas)
and for the comparison library, sorted input order. Nothing is timed and no measured code is changed.

    python scripts/equivalence_dump.py dump  suite:operation:library [...]
    (internal) python scripts/equivalence_dump.py child suite operation library order input out [--backend B]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))


def serialise(value, depth: int = 0):
    import numpy as np
    import pandas as pd

    if depth > 6:
        return {"t": "repr", "v": repr(value)[:200]}
    if hasattr(value, "to_pandas") and not isinstance(value, pd.DataFrame):
        value = value.to_pandas()
    if isinstance(value, pd.Series):
        value = value.to_frame(value.name if value.name is not None else "value")
    if isinstance(value, pd.DataFrame):
        frame = value.reset_index() if value.index.name is not None or isinstance(value.index, pd.MultiIndex) else value
        return {"t": "frame", "columns": [str(c) for c in frame.columns],
                "data": {str(c): frame[c].map(lambda x: x.item() if isinstance(x, np.generic) else x).astype(object).where(frame[c].notna(), None).map(
                    lambda x: x if isinstance(x, (int, float, str, bool, type(None))) else str(x)).tolist() for c in frame.columns}}
    if isinstance(value, dict):
        return {"t": "dict", "v": {str(k): serialise(v, depth + 1) for k, v in list(value.items())[:100000]}}
    if isinstance(value, (list, tuple)):
        return {"t": "list", "v": [serialise(v, depth + 1) for v in value[:100000]]}
    if isinstance(value, np.ndarray):
        return {"t": "list", "v": value.tolist()}
    if isinstance(value, (int, float, str, bool, type(None), np.generic)):
        return {"t": "scalar", "v": value.item() if isinstance(value, np.generic) else value}
    if hasattr(value, "df") and isinstance(getattr(value, "df"), pd.DataFrame):
        return serialise(value.df, depth + 1)
    return {"t": "repr", "v": repr(value)[:200], "type": type(value).__name__}


def child(args: argparse.Namespace) -> int:
    from benchmarks.correctness import run as cr

    out = Path(args.out)

    def dump(suite, operation, library, output, raw=None):
        out.write_text(json.dumps({"suite": suite, "operation": operation, "library": library, "output": serialise(output)}, default=str))
        return {"kind": "values", "values": {}}

    cr.normalize = dump  # type: ignore[assignment]
    result = cr.run_subject(args.suite, args.operation, args.library, args.backend, args.order, Path(args.input))
    print(json.dumps({"status": result.get("status"), "reason": result.get("reason")}))
    return 0


def dump_pairs(args: argparse.Namespace) -> int:
    import tier2_verification as t2
    from benchmarks._common import datasets
    from benchmarks.correctness.run import INPUTS

    namespace = argparse.Namespace(root=REPO / "results", plan_file=t2.campaign.PLAN_FILE, data_dir=datasets.DATA_DIR,
                                   published=REPO / "published", all_ops=False)
    supplement = t2.Tier2(namespace)
    supplement.prepare(preflight=False)  # nothing is timed here, so the CPU-load gate is not needed
    base = REPO / "results" / "equivalence_review" / "dumps"
    for spec in args.pairs:
        suite, operation, library = spec.split(":")
        dataset, rung = INPUTS[suite]
        source = datasets.resolve_ladder_input(supplement.campaign.ladder, dataset, rung, "sorted").path
        for subject, backend in (("fastmob", "pandas"), (library, None)):
            environment = supplement.environments[subject]
            target = base / suite / operation / f"{subject}-{backend or 'default'}.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            cmd = [str(environment["python"]), str(Path(__file__)), "child", suite, operation, subject, "sorted", str(source), str(target)]
            if backend:
                cmd += ["--backend", backend]
            run = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, timeout=1800, check=False)
            print(f"{suite}:{operation}:{subject}: rc={run.returncode} {run.stdout.strip()[-200:]} {run.stderr.strip()[-200:] if run.returncode else ''}", flush=True)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    piece = sub.add_parser("dump")
    piece.add_argument("pairs", nargs="+")
    piece = sub.add_parser("child")
    for name in ("suite", "operation", "library", "order", "input", "out"):
        piece.add_argument(name)
    piece.add_argument("--backend")
    args = parser.parse_args()
    return child(args) if args.command == "child" else dump_pairs(args)


if __name__ == "__main__":
    sys.exit(main())
