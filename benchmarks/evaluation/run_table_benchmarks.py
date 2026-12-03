"""Evaluation-measure benchmarks, fastmob vs scikit-mobility (METHODOLOGY.md protocol: mean time, peak-RSS increase).

Nine metrics (common part of commuters / links / commuters-distance, R2, RMSE, NRMSE, information gain,
Kullback-Leibler divergence, max error) on seeded synthetic inputs of ``--sizes`` values. One fresh child process per
(library, metric, size) via ``benchmarks/_common/runner.py``: a timing pass then a separate memory pass.

Inputs: the six regression/information metrics take two float arrays in both libraries. The three CPC variants take
flow/trip tables in fastmob (``FlowDataFrame`` / ``Trips``) and two flow / distance arrays in scikit-mobility (which has
no table type), so the CPC rows compare each library's own native input. The fastmob table wrappers do not survive
``copy.deepcopy``, so those three cases reuse one input object (pure functions; ``fresh_input_per_call: false``). Synthetic only; the YJMob100K CPC profiling script that
used to live here was removed (see ``docs/coverage_matrix.md``).
"""

from __future__ import annotations

import argparse
import json
import sys
import warnings
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint  # noqa: E402
from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import fmt as common_fmt  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import output as common_output  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common.sysinfo import build_env_slug, detect_cpu_info  # noqa: E402

RESULT_MARKER = "__FASTMOB_EVALUATION_BENCH_RESULT__="
LIBRARIES = ("fastmob", "skmob")
DEFAULT_SIZES = (1_000, 10_000, 100_000, 1_000_000, 4_000_000)
DEFAULT_SEED = 20260608
METRICS = (
    ("common_part_of_commuters", "flow_pair"),
    ("common_part_of_links", "flow_pair"),
    ("common_part_of_commuters_distance", "trips_pair"),
    ("r_squared", "array_pair"),
    ("rmse", "array_pair"),
    ("nrmse", "array_pair"),
    ("information_gain", "array_pair"),
    ("kullback_leibler_divergence", "array_pair"),
    ("max_error", "array_pair"),
)
MODULES = {"fastmob": "fastmob.measures.evaluation", "skmob": "skmob.measures.evaluation"}


@dataclass(frozen=True)
class Case:
    library: str
    metric: str
    size: int

    @property
    def input_kind(self) -> str:
        return dict(METRICS)[self.metric]

    @property
    def label(self) -> str:
        return f"evaluation_{self.library}_{self.metric}_{common_output.size_label(self.size)}"

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def make_arrays(size: int, seed: int, kind: str = "array_pair") -> tuple[Any, Any]:
    import numpy as np

    rng = np.random.default_rng(seed + size + (17 if kind == "distance_pair" else 0))
    if kind == "distance_pair":
        observed = rng.gamma(shape=2.0, scale=8.0, size=size) + 0.001
        return observed, observed * rng.lognormal(mean=0.0, sigma=0.15, size=size)
    observed = rng.lognormal(mean=2.0, sigma=0.8, size=size) + 0.001
    predicted = np.maximum(observed * rng.normal(loc=1.0, scale=0.08, size=size), 0.001)
    return observed, predicted


def make_input(case: Case, seed: int) -> Any:
    """The metric's input pair in the form ``case.library`` accepts."""
    import numpy as np

    observed, predicted = make_arrays(case.size, seed)
    if case.library == "skmob" and case.input_kind == "trips_pair":
        return make_arrays(case.size, seed, "distance_pair")
    if case.input_kind == "array_pair" or case.library == "skmob":
        return observed, predicted
    import pandas as pd

    locations = np.arange(case.size, dtype=np.int64)
    if case.input_kind == "flow_pair":
        from fastmob.core.flow_dataframe import FlowDataFrame

        flow = {"origin": locations, "destination": np.roll(locations, -1), "flow": np.maximum(observed, 0.001)}
        return FlowDataFrame(flow), FlowDataFrame({**flow, "flow": flow["flow"] * 1.01})
    from fastmob.core.trips_dataframe import Trips

    distance, _ = make_arrays(case.size, seed, "distance_pair")
    started = pd.date_range("2020-01-01", periods=case.size, freq="s")
    trips = pd.DataFrame(
        {
            "trip_id": locations, "started_at": started, "finished_at": started + pd.Timedelta(seconds=1),
            "origin_location_id": locations, "destination_location_id": np.roll(locations, -1), "distance_km": distance,
        }
    )
    return Trips(trips), Trips(trips.copy())


def metric_callable(case: Case) -> Any:
    import importlib

    return getattr(importlib.import_module(MODULES[case.library]), case.metric)


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.metric, args.size)
    try:
        func = metric_callable(case)
        pair = make_input(case, args.seed)

        def call(value: Any) -> Any:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                return func(*value)

        payload = common_runner.child_payload(
            args.child_mode, call, input_value=pair, iterations=args.iterations,
            fresh_input=not (args.no_fresh_input or case.library == "fastmob" and case.input_kind != "array_pair"),
            rows=case.size,
            packages=["fastmob", "scikit-mobility", "numpy", "pandas", "polars"],
            extra={"input_kind": case.input_kind},
        )
    except Exception as exc:  # noqa: BLE001
        payload = common_runner.error_payload(exc)
    emit_child_result(payload)
    return 0


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    python = common_env.resolve_python(case.library)
    base = {"operation": case.metric, "library": case.library, "size": case.size, "input_kind": case.input_kind}
    if python is None:
        return {**base, "status": "skipped", "reason": f"venv python not found for {case.library}"}

    def build_cmd(mode: str) -> list[str]:
        cmd = [
            str(python), str(Path(__file__).resolve()), "--child-mode", mode, "--library", case.library,
            "--metric", case.metric, "--size", str(case.size), "--iterations", str(args.iterations),
            "--seed", str(args.seed),
        ]
        return cmd + (["--no-fresh-input"] if args.no_fresh_input else [])

    run, mem = common_runner.two_pass(
        build_cmd, RESULT_MARKER, timeout=args.case_timeout_seconds,
        env=common_runner.child_env(python, args.threads), cwd=REPO_ROOT,
    )
    result = {**base, **common_runner.result_fields(run, mem, threads=args.threads, python=python)}
    print(f"finished {case.label}: {result['status']} avg={common_fmt.fmt_seconds(result['average_seconds'])}s", flush=True)
    return result


def build_cases(args: argparse.Namespace) -> list[Case]:
    wanted = set(args.metrics) if args.metrics else None
    return [
        Case(library, metric, size)
        for size in sorted(set(args.sizes))
        for metric, _ in METRICS
        if wanted is None or metric in wanted
        for library in args.libraries
    ]


def default_output_dir(threads: str) -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(threads=threads)


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "evaluation",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],
            "host": common_metadata.host_provenance(cpu["model"]),
            "sizes": sorted(set(args.sizes)),
            "iterations": args.iterations,
            "seed": args.seed,
            "input_source": "synthetic",
            "threads": args.threads,
            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
            "memory_method": common_runner.MEMORY_METHOD_NAME,
        },
        "results": results,
    }


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    rows_by_key = {(r["library"], r["operation"], int(r["size"])): r for r in payload["results"]}
    sizes = sorted({size for _, _, size in rows_by_key})
    rows = []
    for size in sizes:
        for metric, _ in METRICS:
            skmob, fastmob = rows_by_key.get(("skmob", metric, size)), rows_by_key.get(("fastmob", metric, size))
            if skmob is None and fastmob is None:
                continue
            rows.append(
                {
                    "size": common_output.size_label(size), "metric": metric,
                    "skmob": common_fmt.fmt_pair(skmob), "fastmob": common_fmt.fmt_pair(fastmob),
                    "speedup": common_fmt.fmt_speedup(skmob, fastmob),
                }
            )
    if not rows:
        return
    common_output.write_csv_rows(tables_dir / "evaluation_table.csv", rows)
    common_output.write_latex_table(
        tables_dir / "evaluation_table.tex",
        caption="Runtime and memory of evaluation measures on synthetic inputs.",
        label="tab:evaluation_benchmark",
        columns=[("size", "Values"), ("metric", "Measure"), ("skmob", "scikit-mobility s / MB"),
                 ("fastmob", "Fastmob s / MB"), ("speedup", "Speedup")],
        rows=rows,
        note="Cell format: mean seconds / peak-RSS increase in MB. Speedup = scikit-mobility mean / Fastmob mean.",
    )


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or default_output_dir(args.threads)
    checkpoint_dir = args.checkpoint_dir or output_dir / "checkpoints"
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    results = []
    for idx, case in enumerate(cases, start=1):
        path = checkpoint_dir / case.checkpoint_name
        old = json.loads(path.read_text(encoding="utf-8")) if path.exists() and not args.rerun else None
        if old is not None and old.get("status") in (args.rerun_statuses or ()):
            old = None
        if old is not None and common_runner.is_current_checkpoint(old, threads=args.threads):
            result = old
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            print(f"[{idx}/{len(cases)}]", flush=True)
            result = measure_case(case, args)
            common_output.atomic_write_json(result, path)
        results.append(result)
        write_tables(build_payload(args, results), output_dir / "tables_partial")
    payload = build_payload(args, results)
    common_output.write_json(payload, output_dir / "evaluation_benchmarks.json")
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {output_dir / 'evaluation_benchmarks.json'}", flush=True)
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--child-mode", choices=["run", "memory"], default=None)
    parser.add_argument("--library", choices=LIBRARIES, default="fastmob", help="(child) library of this case.")
    parser.add_argument("--metric", choices=[m for m, _ in METRICS], default=None, help="(child) metric of this case.")
    parser.add_argument("--size", type=int, default=1_000, help="(child) number of values of this case.")
    parser.add_argument("--sizes", type=int, nargs="+", default=list(DEFAULT_SIZES))
    parser.add_argument("--libraries", choices=LIBRARIES, nargs="+", default=list(LIBRARIES))
    parser.add_argument("--metrics", choices=[m for m, _ in METRICS], nargs="+", default=None)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    common_runner.add_protocol_args(parser)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true", help="Recompute cases even when a current checkpoint exists.")
    parser.add_argument("--rerun-statuses", choices=["ok", "skipped", "error", "timeout"], nargs="+", default=None,
                        help="Recompute only existing checkpoints with one of these statuses.")
    parser.add_argument("--case-timeout-seconds", type=float, default=1800.0)
    parser.add_argument("--list-cases", action="store_true", help="List planned cases and exit")
    return parser.parse_args(argv)


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        return common_runner.show_case_list(build_cases(args))
    if args.child_mode:
        return run_child(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
