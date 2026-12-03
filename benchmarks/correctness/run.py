"""Execute one unmeasured tier-1 operation per subject, then compare its result."""

from __future__ import annotations

import argparse
import sys
from itertools import product
from pathlib import Path
from typing import Any

from benchmarks._common import datasets, measure, runner
from benchmarks._common.output import FULL_SIZE, atomic_write_json
from benchmarks.correctness.compare import Comparison, compare_outputs
from benchmarks.correctness.normalize import normalize
from benchmarks.correctness.rules import NOT_EQUIVALENT

INPUTS = {"preprocessing": ("geolife", "gcheck10k"), "measures": ("brightkite", "bcheck10k")}
ORDERS = ("raw", "sorted")
BACKENDS = ("pandas", "polars")
MARKER = "__FASTMOB_CORRECTNESS__="


def run_subject(suite: str, operation: str, library: str, backend: str | None, order: str, path: Path) -> dict:
    raw = None
    if suite == "preprocessing":
        from benchmarks.preprocessing import run_table_benchmarks as pp

        case = pp.Case(library, operation, FULL_SIZE, backend, order, "gcheck10k")
        input_value = pp.load_case_input(case, path)
        function, kwargs = pp.preprocessing_callable(case)
        output = pp.call_benchmark_func(function, input_value, kwargs)
    else:
        from benchmarks.measures import run_table_benchmarks as ms

        case = ms.Case(library, operation, backend, order, "bcheck10k")
        function, kwargs, input_value = ms.prepare_case_call(case, path, FULL_SIZE)
        output = ms.call_benchmark_func(function, input_value, kwargs)
        if library in {"tracktable", "transbigdata"} or operation == "visits_per_location":
            raw = ms.load_brightkite_pandas(path, FULL_SIZE)
    if (suite, operation, library) in NOT_EQUIVALENT:
        return {"status": "ok", "digest": measure.output_digest(output)}
    return {"status": "ok", "output": normalize(suite, operation, library, output, raw)}


def subject_child(
    suite: str, operation: str, library: str, backend: str | None, order: str,
    source: Path, environment: dict[str, Any],
) -> dict[str, Any]:
    python = Path(environment["python"])
    argv = [
        str(python), "-m", "benchmarks.correctness.run", suite, operation, library, order, str(source),
    ]
    if backend:
        argv.extend(["--backend", backend])
    run = runner.run_child_process(
        argv, MARKER, timeout=runner.DEFAULT_CHILD_TIMEOUT, cwd=datasets.REPO_ROOT,
        env=runner.child_env(python, "default"),
    )
    if run["status"] != "ok":
        return {"status": run["status"], "reason": run.get("reason") or (run.get("stderr") or "")[-500:]}
    return run["child"]


def compare_subjects(operation: str, reference: dict, candidate: dict) -> Comparison:
    for name, row in (("reference", reference), ("candidate", candidate)):
        if row.get("status") != "ok":
            return Comparison(False, f"{name} {row.get('status')}: {row.get('reason')}")
    return compare_outputs(operation, reference["output"], candidate["output"])


def verify_operation(
    suite: str, operation: str, libraries: list[str], environments: dict, sources: dict, out: Path,
) -> tuple[list[dict], list[dict]]:
    outputs = {}
    subjects = [("fastmob", backend) for backend in BACKENDS] + [(library, None) for library in libraries]
    for (library, backend), order in product(subjects, ORDERS):
        environment = environments.get(library)
        result = (
            subject_child(suite, operation, library, backend, order, sources[order].path, environment)
            if environment else {"status": "skipped", "reason": f"{library}: environment unavailable"}
        )
        subject = f"{library}-{backend}" if backend else library
        atomic_write_json(
            {**result, "env_id": (environment or {}).get("env_id"), "data_file_sha256": sources[order].sha256},
            out / "outputs" / suite / operation / f"{subject}-{order}.json",
        )
        outputs[library, backend, order] = result

    checks = []
    for backend in BACKENDS:
        result = compare_subjects(operation, outputs["fastmob", backend, "sorted"], outputs["fastmob", backend, "raw"])
        checks.append({"check": "order", "backend": backend, "passed": result.passed, "reason": result.reason})
    for order in ORDERS:
        result = compare_subjects(operation, outputs["fastmob", "pandas", order], outputs["fastmob", "polars", order])
        checks.append({"check": "backend", "order": order, "passed": result.passed, "reason": result.reason})

    verdicts = []
    for library in libraries:
        label = NOT_EQUIVALENT.get((suite, operation, library))
        for backend, order in product(BACKENDS, ORDERS):
            if label:
                status, reason = "not equivalent", label
            else:
                compared = compare_subjects(operation, outputs["fastmob", backend, order], outputs[library, None, order])
                status, reason = ("pass" if compared.passed else "fail"), compared.reason
            verdicts.append({
                "suite": suite, "operation": operation, "library": library,
                "env_id": environments.get(library, {}).get("env_id"),
                "backend": backend, "order": order, "correctness": status, "reason": reason,
            })
    for check in checks:
        check.update(suite=suite, operation=operation)
    return verdicts, checks


def run_correctness(
    tiers: dict[str, list[str]], ladder: Path, environments: dict, root: Path, host: str, code_hash: str,
) -> dict:
    from benchmarks.measures import run_table_benchmarks as ms
    from benchmarks.preprocessing import run_table_benchmarks as pp

    libraries = {"preprocessing": pp.comparison_libraries, "measures": ms.comparison_libraries}
    fastmob_env = environments["fastmob"]["env_id"]
    directory = root / "correctness" / host / fastmob_env
    values, checks = [], []
    for suite, (dataset, rung) in INPUTS.items():
        sources = {order: datasets.resolve_ladder_input(ladder, dataset, rung, order) for order in ORDERS}
        for operation in tiers[suite]:
            verdicts, invariance = verify_operation(suite, operation, libraries[suite](operation), environments, sources, directory)
            values.extend(verdicts)
            checks.extend(invariance)
    report = {
        "schema_version": 1, "host": host, "fastmob_env_id": fastmob_env, "code_hash": code_hash,
        "env_ids": {library: entry["env_id"] for library, entry in environments.items()},
        "status": "pass" if all(check["passed"] for check in checks) else "fail",
        "invariance": checks, "verdicts": values,
    }
    atomic_write_json(report, directory / "verdicts.json")
    return report


def main(argv: list[str] | None = None) -> int:
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=INPUTS)
    parser.add_argument("operation")
    parser.add_argument("library")
    parser.add_argument("order", choices=ORDERS)
    parser.add_argument("input", type=Path)
    parser.add_argument("--backend", choices=BACKENDS)
    args = parser.parse_args(argv)
    try:
        result = run_subject(args.suite, args.operation, args.library, args.backend, args.order, args.input)
    except Exception as exc:
        result = {"status": "error", "reason": f"{type(exc).__name__}: {exc}"}
    print(MARKER + json.dumps(result, allow_nan=False), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
