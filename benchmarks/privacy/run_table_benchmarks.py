"""Run Fastmob privacy benchmarks and render indexed/presorted comparison tables.

The measurement engine is ``speed_suite.py`` in this directory (attack registry, input construction, and the
scikit-mobility comparison). This wrapper runs it once per library/backend/profile/input order in each library's own
virtual environment and renders the speed result files into one CSV/LaTeX table per input path (indexed and
presorted). Memory (separate single-call pass, METHODOLOGY.md section 4) is written to the result JSONs but omitted
from the tables.

Without ``--data-path`` the engine uses its built-in 23-row privacy toy (the scikit-mobility documentation example),
repeated ``--repeat-dataset`` times; no fixture or sibling checkout is needed.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint, lock_fds  # noqa: E402
from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import fmt as common_fmt  # noqa: E402
from benchmarks._common import output as common_output  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402

SUITE = Path(__file__).resolve().parent / "speed_suite.py"
ATTACKS = (
    "location_kl2",
    "location_sequence_kl2",
    "location_time_kl2",
    "unique_location_kl2",
    "location_frequency_kl2",
    "location_probability_kl2",
    "location_proportion_kl2",
    "home_work",
)


def host_output_dir(threads: str = "default") -> Path:
    return REPO_ROOT / "benchmarks" / "privacy" / "results" / common_env.host_slug("fastmob", threads)


def result_is_current(path: Path, profile: str) -> bool:
    """Engine outputs written before the protocol lack ``warmup_seconds`` / the ``vmhwm_reset`` memory method."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return ('"vmhwm_reset"' in text) if profile == "memory" else ('"warmup_seconds"' in text)


def result_name(library: str, profile: str, order: str, backend: str | None = None) -> str:
    order_part = "" if order == "raw" else "sorted_"
    if library == "fastmob":
        assert backend is not None
        return f"fastmob_privacy_{profile}_{order_part}{backend}.json"
    return f"skmob_privacy_{profile}_{order_part}prebuilt_tdf.json"


def run_suite(args: argparse.Namespace) -> None:
    fastmob_python = common_env.resolve_python("fastmob") or REPO_ROOT / ".venv" / "bin" / "python"
    skmob_python = args.skmob_venv / "bin" / "python"
    runs = (
        (fastmob_python, "fastmob", "pandas"),
        (fastmob_python, "fastmob", "polars"),
        (skmob_python, "skmob", None),
    )
    for python, library, backend in runs:
        if not python.is_file():
            raise SystemExit(f"Benchmark Python not found: {python}")
        for profile in ("speed", "memory"):
            for order in ("raw", "sorted"):
                result_path = args.output_dir / result_name(library, profile, order, backend)
                if result_path.is_file() and result_is_current(result_path, profile):
                    print(f"Reusing: {result_path}", flush=True)
                    continue
                if result_path.is_file():
                    print(f"Stale (older methodology), re-measuring: {result_path}", flush=True)
                command = [
                    str(python), str(SUITE), "--library", library, "--profile", profile,
                    "--input-order", order, "--iterations", str(args.iterations),
                    "--sleep", str(args.sleep), "--repeat-dataset", str(args.repeat_dataset),
                    "--output-dir", str(args.output_dir),
                ]
                if args.data_path is not None:
                    command.extend(["--data-path", str(args.data_path)])
                if backend:
                    command.extend(["--backend", backend])
                print("Running:", " ".join(command), flush=True)
                subprocess.run(command, cwd=REPO_ROOT, env=common_runner.child_env(None, args.threads), check=True, pass_fds=lock_fds())


def load_metrics(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    results = payload.get("results", [])
    if not results:
        return {}
    return results[0].get("metrics", {})


def speed_cell(speed: dict[str, Any] | None) -> str:
    if not speed or speed.get("status") != "ok":
        return "n/a"
    return common_fmt.fmt_seconds(speed.get("average_seconds"))


def speedup(comparison: dict[str, Any] | None, candidates: list[dict[str, Any] | None]) -> str:
    if not comparison or comparison.get("status") != "ok":
        return "n/a"
    reference = comparison.get("average_seconds")
    valid = [row.get("average_seconds") for row in candidates if row and row.get("status") == "ok"]
    valid = [value for value in valid if isinstance(value, (float, int)) and value > 0]
    if not isinstance(reference, (float, int)) or not valid:
        return "n/a"
    return f"{reference / min(valid):.1f}x"


def write_tex(path: Path, rows: list[dict[str, str]], input_label: str) -> None:
    common_output.write_latex_table(
        path,
        caption=f"Runtime benchmark for {input_label} privacy-attack inputs.",
        label=f"tab:privacy_comparison_{input_label}",
        columns=[
            ("attack", "Attack"),
            ("skmob", "scikit-mobility avg s"),
            ("fastmob_pandas", "Fastmob pandas avg s"),
            ("fastmob_polars", "Fastmob polars avg s"),
            ("speedup", "Fastmob speedup"),
        ],
        rows=rows,
        note=(
            "Mean seconds over timed rounds after one warm-up; kl2 = attacker knowledge length 2; indexed = shuffled rows, presorted = sorted by (user, time). "
            "Speedup = scikit-mobility mean / fastest Fastmob backend mean."
        ),
    )


def render_order(results_dir: Path, tables_dir: Path, order: str, input_label: str) -> None:
    files = {
        key: load_metrics(results_dir / result_name(*key))
        for key in (
            ("skmob", "speed", order, None),
            ("fastmob", "speed", order, "pandas"),
            ("fastmob", "speed", order, "polars"),
        )
    }
    rows: list[dict[str, str]] = []
    for attack in ATTACKS:
        sk_speed = files[("skmob", "speed", order, None)].get(attack)
        pd_speed = files[("fastmob", "speed", order, "pandas")].get(attack)
        pl_speed = files[("fastmob", "speed", order, "polars")].get(attack)
        rows.append(
            {
                "attack": attack,
                "skmob": speed_cell(sk_speed),
                "fastmob_pandas": speed_cell(pd_speed),
                "fastmob_polars": speed_cell(pl_speed),
                "speedup": speedup(sk_speed, [pd_speed, pl_speed]),
            }
        )
    tables_dir.mkdir(parents=True, exist_ok=True)
    suffix = "" if order == "raw" else "_sorted"
    common_output.write_csv_rows(tables_dir / f"privacy_comparison{suffix}_table.csv", rows)
    write_tex(tables_dir / f"privacy_comparison{suffix}_table.tex", rows, input_label)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skmob-venv", type=Path, default=Path(common_env.resolve_python("skmob") or REPO_ROOT / ".venv-skmob" / "bin" / "python").parents[1])
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--threads", choices=["default", "1"], default="default")
    parser.add_argument("--iterations", type=int, default=5)
    parser.add_argument("--sleep", type=float, default=0.5)
    parser.add_argument("--repeat-dataset", type=int, default=1000)
    parser.add_argument("--data-path", type=Path, default=None, help="Privacy CSV (lat,lng,datetime,uid); default: the engine's built-in toy.")
    parser.add_argument("--tables-from", type=Path, default=None, help="Render existing result JSON without running benchmarks.")
    parser.add_argument("--list-cases", action="store_true", help="List planned cases and exit")
    return parser.parse_args(argv)


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        return common_runner.show_case_list([{"library": lib, "backend": backend, "operation": attack, "phase": profile, "order": order} for lib, backend in (("fastmob", "pandas"), ("fastmob", "polars"), ("skmob", None)) for profile in ("speed", "memory") for order in ("raw", "sorted") for attack in ATTACKS])
    if args.output_dir is None:
        args.output_dir = host_output_dir(args.threads)
    args.skmob_venv = args.skmob_venv.resolve()
    args.output_dir = args.output_dir.resolve()
    if args.data_path is not None:
        args.data_path = args.data_path.resolve()
    if args.tables_from is not None:
        args.tables_from = args.tables_from.resolve()
    results_dir = args.tables_from or args.output_dir
    if args.tables_from is None:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        run_suite(args)
    tables_dir = args.output_dir / "tables"
    render_order(results_dir, tables_dir, "raw", "indexed")
    render_order(results_dir, tables_dir, "sorted", "presorted")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
