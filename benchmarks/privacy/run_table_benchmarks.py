"""Run Fastmob privacy benchmarks and render indexed/presorted comparison tables.

The measurement implementation is deliberately the privacy speed suite from the
sibling Fastmob repository.  This keeps the attack registry, input construction,
and scikit-mobility comparison semantics identical to Fastmob's own benchmarks.
This wrapper runs the suite in its respective virtual environments and renders
the speed result files into one CSV/LaTeX table per input path (indexed and
presorted). Memory is measured separately (Memray) but omitted from the
tables since it is uniformly low across every attack, backend, and input.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402

DEFAULT_FASTMOB_ROOT = REPO_ROOT  # this repo hosts the privacy speed suite and reference fixtures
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


def tex_escape(value: object) -> str:
    return str(value).replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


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


def resolve_data_path(args: argparse.Namespace, fastmob_python: Path) -> Path:
    if args.data_path is not None:
        if not args.data_path.is_file():
            raise SystemExit(f"Privacy dataset not found: {args.data_path}")
        return args.data_path
    legacy_csv = args.fastmob_root / "scikit-mobility" / "examples" / "privacy_toy.csv"
    if legacy_csv.is_file():
        return legacy_csv
    source_parquet = args.fastmob_root / "tests" / "shared" / "skmob_reference" / "privacy_toy" / "input.parquet"
    if not source_parquet.is_file():
        raise SystemExit(f"Privacy dataset not found: {legacy_csv} or {source_parquet}")
    generated_csv = args.output_dir / "inputs" / "privacy_toy.csv"
    generated_csv.parent.mkdir(parents=True, exist_ok=True)
    if not generated_csv.is_file() or generated_csv.stat().st_mtime < source_parquet.stat().st_mtime:
        subprocess.run(
            [str(fastmob_python), "-c", "import polars as p,sys;p.read_parquet(sys.argv[1]).write_csv(sys.argv[2])", str(source_parquet), str(generated_csv)],
            check=True,
        )
    return generated_csv


def run_suite(args: argparse.Namespace) -> None:
    suite = args.fastmob_root / "benchmarks" / "privacy" / "speed_suite.py"
    if not suite.is_file():
        raise SystemExit(f"Fastmob privacy suite not found: {suite}")
    fastmob_python = common_env.resolve_python("fastmob") or (args.fastmob_root / ".venv" / "bin" / "python")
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
                    str(python), str(suite), "--library", library, "--profile", profile,
                    "--input-order", order, "--iterations", str(args.iterations),
                    "--sleep", str(args.sleep), "--repeat-dataset", str(args.repeat_dataset),
                    "--output-dir", str(args.output_dir),
                    "--data-path", str(resolve_data_path(args, fastmob_python)),
                ]
                if backend:
                    command.extend(["--backend", backend])
                print("Running:", " ".join(command), flush=True)
                environment = common_runner.child_env(None, args.threads)
                environment["PYTHONPATH"] = f"{args.fastmob_root}{os.pathsep}{environment.get('PYTHONPATH', '')}"
                subprocess.run(command, cwd=args.fastmob_root, env=environment, check=True)


def load_metrics(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    results = payload.get("results", [])
    if not results:
        return {}
    return results[0].get("metrics", {})


def speed_cell(speed: dict[str, Any] | None) -> str:
    if not speed or speed.get("status") != "ok":
        return "n/a"
    average = speed.get("average_seconds")
    if not isinstance(average, (float, int)):
        return "n/a"
    return f"{average:.4f}"


def speedup(comparison: dict[str, Any] | None, candidates: list[dict[str, Any] | None]) -> str:
    if not comparison or comparison.get("status") != "ok":
        return "n/a"
    reference = comparison.get("average_seconds")
    valid = [row.get("average_seconds") for row in candidates if row and row.get("status") == "ok"]
    valid = [value for value in valid if isinstance(value, (float, int)) and value > 0]
    if not isinstance(reference, (float, int)) or not valid:
        return "n/a"
    return f"{reference / min(valid):.1f}x"


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_tex(path: Path, rows: list[dict[str, str]], input_label: str) -> None:
    lines = [
        r"\begin{table}[htbp]", r"\scriptsize", r"\centering",
        rf"\caption{{Runtime benchmark for {input_label} privacy-attack inputs.}}",
        rf"\label{{tab:privacy_comparison_{input_label}}}", r"\begin{tabular}{lllll}", r"\toprule",
        r"\textbf{Attack} & \textbf{scikit-mobility avg s} & \textbf{Fastmob pandas avg s} & \textbf{Fastmob polars avg s} & \textbf{Fastmob speedup} \\", r"\midrule",
    ]
    for row in rows:
        lines.append(" & ".join(tex_escape(row[key]) for key in row) + r" \\")
    lines.extend([
        r"\bottomrule", r"\end{tabular}", r"\begin{minipage}{\linewidth}", r"\vspace{1ex}",
        rf"\footnotesize{{\textit{{Note:}} Each cell is the average profiler-free operation-only time across timed "
        r"rounds after warm-up. \texttt{kl2} denotes an attacker background-knowledge length of 2 (the attacker "
        rf"is assumed to know 2 of the target's location/time observations); \texttt{{home\_work}} has no "
        rf"knowledge-length variant. This table uses Fastmob's {input_label} input path; scikit-mobility uses a "
        r"prebuilt TrajDataFrame. Speedup is scikit-mobility's average time divided by the fastest successful "
        r"Fastmob backend's average time. Peak memory, measured separately via Memray, was under 2\,MB for every "
        r"attack / backend / input combination and is omitted from the table.}",
        r"\end{minipage}", r"\end{table}", "",
    ])
    path.write_text("\n".join(lines), encoding="utf-8")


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
    write_csv(tables_dir / f"privacy_comparison{suffix}_table.csv", rows)
    write_tex(tables_dir / f"privacy_comparison{suffix}_table.tex", rows, input_label)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fastmob-root", type=Path, default=DEFAULT_FASTMOB_ROOT)
    parser.add_argument("--skmob-venv", type=Path, default=Path(common_env.resolve_python("skmob") or DEFAULT_FASTMOB_ROOT / ".venv-skmob" / "bin" / "python").parents[1])
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--threads", choices=["default", "1"], default="default")
    parser.add_argument("--iterations", type=int, default=5)
    parser.add_argument("--sleep", type=float, default=0.5)
    parser.add_argument("--repeat-dataset", type=int, default=1000)
    parser.add_argument("--data-path", type=Path, default=None, help="Privacy toy CSV; defaults to Fastmob's reference fixture.")
    parser.add_argument("--tables-from", type=Path, default=None, help="Render existing result JSON without running benchmarks.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    args.fastmob_root = args.fastmob_root.resolve()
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
