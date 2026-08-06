"""Run fastmob mobility-law fitting benchmarks against real YJMob100K data.

Mirrors ``../preprocessing_postprocessing/run_table_benchmarks.py``'s motif suite:
the same YJMob100K row-count size ladder (100k / 1M / 10M / 100M / full), pandas
and polars backends, one subprocess-isolated case per (law, size, backend), and
Memray native-trace peak memory. Self-contained (no cross-repo imports) since
``fastmob_benchmarks/benchmarks`` and ``fastmob/benchmarks`` are both named
``benchmarks`` and the fastmob one wins any accidental import resolution.

Benchmarks all three laws in ``fastmob.measures.fitting``:

- ``daily_lognormal``: ``fit_daily_location_lognormal`` on H3-tessellated visits.
- ``truncated_powerlaw``: ``fit_values_to_truncated_powerlaw`` on jump lengths.
- ``visitation_law``: ``fit_visitation_law`` on raw per-user pings.

Only the fit call itself is timed/profiled; input loading and any per-law prep
(H3 tessellation, jump-length extraction) happen once beforehand, matching the
"operation-only" convention used by every other benchmark in this repo.

Usage:
    export FASTMOB_YJMOB_DATA_PATH=/path/to/yjmob_wgs84_simple.parquet
    python benchmarks/mobility_laws/run_table_benchmarks.py
    python benchmarks/mobility_laws/run_table_benchmarks.py --tables-from <results.json>
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
FASTMOB_ROOT = REPO_ROOT.parent / "fastmob"
RESULT_MARKER = "__FASTMOB_MOBILITY_LAW_BENCH_RESULT__="

YJMOB_ENV_VAR = "FASTMOB_YJMOB_DATA_PATH"
DEFAULT_YJMOB_PATH = REPO_ROOT / "data" / "raw" / "yjmob_wgs84_simple.parquet"

LAWS = ("daily_lognormal", "truncated_powerlaw", "visitation_law")
LAW_LABELS = {
    "daily_lognormal": "fit_daily_location_lognormal",
    "truncated_powerlaw": "fit_values_to_truncated_powerlaw",
    "visitation_law": "fit_visitation_law",
}
BACKENDS = ("pandas", "polars")
DEFAULT_SIZES = (100_000, 1_000_000, 10_000_000, 100_000_000)
DEFAULT_H3_RESOLUTION = 9
FULL_SIZE = -1


class MissingYJMobDataError(FileNotFoundError):
    pass


# --------------------------------------------------------------------------
# Self-contained helpers (deliberately not imported from ../fastmob/benchmarks:
# both repos have a top-level ``benchmarks`` package with the same name, and
# Python's regular-package resolution silently picks whichever one is found
# first on sys.path, which is fragile across invocation environments).
# --------------------------------------------------------------------------


def size_label(size: int) -> str:
    if size >= 1_000_000 and size % 1_000_000 == 0:
        return f"{size // 1_000_000}M"
    if size >= 1_000 and size % 1_000 == 0:
        return f"{size // 1_000}k"
    return str(size)


def case_size_label(size: int) -> str:
    return "full" if size == FULL_SIZE else size_label(size)


def summarize_times(times: list[float]) -> dict[str, float | None]:
    if not times:
        return {"average_seconds": None, "minimum_seconds": None}
    return {"average_seconds": sum(times) / len(times), "minimum_seconds": min(times)}


def summarize_memory(peaks_mb: list[float]) -> dict[str, float | None]:
    if not peaks_mb:
        return {"average_peak_memory_mb": None, "minimum_peak_memory_mb": None, "maximum_peak_memory_mb": None}
    return {
        "average_peak_memory_mb": sum(peaks_mb) / len(peaks_mb),
        "minimum_peak_memory_mb": min(peaks_mb),
        "maximum_peak_memory_mb": max(peaks_mb),
    }


def write_json(payload: dict[str, Any], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return path


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
        tmp_name = f.name
    Path(tmp_name).replace(path)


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
    return f"py{sys.version_info.major}{sys.version_info.minor}_{normalized}_{cpu_info['cores']}c"


def get_default_output_dir() -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(detect_cpu_info())


def fastmob_python() -> Path:
    candidates = [os.environ.get("FASTMOB_BENCH_VENV"), str(FASTMOB_ROOT / ".venv")]
    for env in candidates:
        if not env:
            continue
        python = Path(env) / "bin" / "python"
        if python.exists():
            return python
    raise SystemExit(f"fastmob .venv python not found (looked under {FASTMOB_ROOT / '.venv'})")


def yjmob_data_path(args: argparse.Namespace) -> Path | None:
    path = args.yjmob_data_path or os.environ.get(YJMOB_ENV_VAR)
    if path:
        resolved = Path(path)
        return resolved if resolved.is_file() else None
    return DEFAULT_YJMOB_PATH if DEFAULT_YJMOB_PATH.is_file() else None


def yjmob_total_rows(data_path: Path) -> int:
    import polars as pl

    return int(pl.scan_parquet(data_path).select(pl.len()).collect().item())


# --------------------------------------------------------------------------
# Case model
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Case:
    law: str
    size: int
    backend: str

    @property
    def label(self) -> str:
        return f"{self.law}_{self.backend}_{case_size_label(self.size)}"

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def case_sizes(args: argparse.Namespace, data_path: Path) -> tuple[int, ...]:
    sizes = tuple(sorted({size for size in args.sizes if size > 0}))
    total_rows = yjmob_total_rows(data_path)
    if sizes and total_rows > max(sizes):
        return (*sizes, FULL_SIZE)
    return sizes


def build_cases(args: argparse.Namespace, data_path: Path) -> list[Case]:
    laws = args.laws or list(LAWS)
    backends = args.backends or list(BACKENDS)
    return [Case(law, size, backend) for size in case_sizes(args, data_path) for law in laws for backend in backends]


# --------------------------------------------------------------------------
# Child process: load + prepare + time + memray-profile one case
# --------------------------------------------------------------------------


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def load_yjmob_slice(data_path: Path, size: int, backend: str) -> Any:
    import polars as pl

    scan = pl.scan_parquet(data_path).select(["uid", "timestamp", "lat", "lon"])
    df = scan.collect() if size == FULL_SIZE else scan.head(size).collect()
    df = df.drop_nulls(subset=["uid", "timestamp", "lat", "lon"])
    return df.to_pandas() if backend == "pandas" else df


def prepare_law_call(law: str, raw_df: Any, h3_resolution: int) -> tuple[Any, dict[str, Any]]:
    """Return (fit_function, kwargs) with all per-law prep done outside the timed region."""
    if law == "daily_lognormal":
        from fastmob.measures.fitting import fit_daily_location_lognormal
        from fastmob.preprocessing import latlng_to_h3

        visits = latlng_to_h3(raw_df, resolution=h3_resolution, output_col="location_id")
        kwargs = {"user_id_col": "uid", "location_id_col": "location_id", "timestamp_col": "timestamp"}
        return lambda: fit_daily_location_lognormal(visits, **kwargs), {"rows": len(visits)}

    if law == "truncated_powerlaw":
        import numpy as np

        from fastmob.measures.fitting import fit_values_to_truncated_powerlaw
        from fastmob.measures.individual import jump_lengths

        jumps = jump_lengths(raw_df, merge=True, uid_col="uid", datetime_col="timestamp", lat_col="lat", lng_col="lon")
        jumps = np.asarray(jumps)
        jumps = jumps[jumps > 0]
        return lambda: fit_values_to_truncated_powerlaw(jumps, bins=100), {"rows": int(jumps.shape[0])}

    if law == "visitation_law":
        from fastmob.measures.fitting import fit_visitation_law

        kwargs = {"user_id_col": "uid", "timestamp_col": "timestamp", "lat_col": "lat", "lng_col": "lon"}
        return lambda: fit_visitation_law(raw_df, **kwargs), {"rows": len(raw_df)}

    raise ValueError(f"Unknown law: {law}")


def run_child(args: argparse.Namespace) -> int:
    data_path = yjmob_data_path(args)
    if data_path is None:
        emit_child_result({"status": "skipped", "reason": f"set {YJMOB_ENV_VAR} to a YJMob100K parquet", "rows": 0})
        return 0
    try:
        raw_df = load_yjmob_slice(data_path, args.size, args.backend)
        call, meta = prepare_law_call(args.law, raw_df, args.h3_resolution)

        call()  # untracked warm-up
        times: list[float] = []
        for _ in range(args.iterations):
            start = time.perf_counter()
            call()
            times.append(time.perf_counter() - start)

        import memray

        with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as f:
            memray_path = f.name
        os.unlink(memray_path)
        try:
            with memray.Tracker(memray_path, native_traces=False):
                call()
            reader = memray.FileReader(memray_path)
            peak_bytes = sum(r.size for r in reader.get_high_watermark_allocation_records(merge_threads=True))
            peak_memory_mb = peak_bytes / (1024 * 1024)
        finally:
            try:
                os.unlink(memray_path)
            except OSError:
                pass

        emit_child_result(
            {
                "status": "ok",
                "rows": meta["rows"],
                "times_seconds": times,
                "iterations_completed": len(times),
                "operation_memray_peak_mb": peak_memory_mb,
                **summarize_times(times),
            }
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}", "rows": 0, **summarize_times([])})
        return 0


# --------------------------------------------------------------------------
# Parent orchestration
# --------------------------------------------------------------------------


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def run_case_subprocess(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    cmd = [
        str(fastmob_python()),
        str(Path(__file__).resolve()),
        "--child-mode",
        "run",
        "--law",
        case.law,
        "--size",
        str(case.size),
        "--backend",
        case.backend,
        "--iterations",
        str(args.iterations),
        "--h3-resolution",
        str(args.h3_resolution),
    ]
    if args.yjmob_data_path:
        cmd.extend(["--yjmob-data-path", str(args.yjmob_data_path)])

    proc = subprocess.Popen(cmd, cwd=FASTMOB_ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        stdout, stderr = proc.communicate(timeout=args.case_timeout_seconds)
    except subprocess.TimeoutExpired:
        proc.kill()
        stdout, stderr = proc.communicate()
        return {"status": "timeout", "reason": f"exceeded {args.case_timeout_seconds:g}s", "rows": 0}

    child = parse_child_result(stdout)
    if not child:
        reason = stderr.strip()[-800:] or "no result emitted"
        return {"status": "error", "reason": reason, "rows": 0}
    return child


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    child = run_case_subprocess(case, args)
    result = {
        "law": case.law,
        "backend": case.backend,
        "size": case.size,
        "label": case_size_label(case.size),
        "rows": child.get("rows"),
        "status": child.get("status"),
        "reason": child.get("reason"),
        "average_seconds": child.get("average_seconds"),
        "minimum_seconds": child.get("minimum_seconds"),
        "iterations_completed": child.get("iterations_completed", 0),
        "times_seconds": child.get("times_seconds", []),
        "operation_memray_peak_mb": child.get("operation_memray_peak_mb"),
    }
    elapsed = result["minimum_seconds"]
    memory = result["operation_memray_peak_mb"]
    elapsed_text = f"{elapsed:.4f}s" if isinstance(elapsed, (int, float)) else "n/a"
    memory_text = f"{memory:.2f}MB" if isinstance(memory, (int, float)) else "n/a"
    print(f"finished {case.label}: {result['status']} time={elapsed_text} memory={memory_text}", flush=True)
    return result


def run_suite(args: argparse.Namespace) -> int:
    data_path = yjmob_data_path(args)
    if data_path is None:
        print(f"skipped: set {YJMOB_ENV_VAR} or --yjmob-data-path to a YJMob100K parquet")
        return 0

    output_dir = args.output_dir or get_default_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)

    cases = build_cases(args, data_path)
    print(f"{len(cases)} cases; checkpoint dir: {checkpoint_dir}", flush=True)

    results = []
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / case.checkpoint_name
        if checkpoint_path.exists() and not args.rerun:
            result = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            print(f"[{idx}/{len(cases)}]", flush=True)
            result = measure_case(case, args)
            atomic_write_json(result, checkpoint_path)
        results.append(result)
        payload = build_payload(args, data_path, results)
        write_json(payload, output_dir / "mobility_laws_benchmarks_partial.json")
        write_tables(payload, output_dir / "tables_partial")

    payload = build_payload(args, data_path, results)
    json_path = output_dir / "mobility_laws_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, data_path: Path, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "mobility_laws",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": sys.version,
            "platform": platform.platform(),
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],
            "yjmob_data_path": str(data_path),
            "sizes": args.sizes,
            "iterations": args.iterations,
            "h3_resolution": args.h3_resolution,
            "memory_method": "memray_native_trace_peak",
        },
        "results": results,
    }


# --------------------------------------------------------------------------
# Table rendering
# --------------------------------------------------------------------------


def tex_escape(value: Any) -> str:
    text = str(value)
    return (
        text.replace("\\", r"\textbackslash{}")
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


def fmt_pair(row: dict[str, Any] | None) -> str:
    if row is None:
        return "n/a"
    if row.get("status") != "ok":
        return row.get("status") or "n/a"
    seconds = row.get("minimum_seconds")
    memory = row.get("operation_memray_peak_mb")
    seconds_text = f"{float(seconds):.4f}" if isinstance(seconds, (int, float)) else "n/a"
    memory_text = f"{float(memory):.2f}" if isinstance(memory, (int, float)) else "n/a"
    return f"{seconds_text} / {memory_text}"


def row_map(rows: list[dict[str, Any]]) -> dict[tuple[str, str, int], dict[str, Any]]:
    return {(r["law"], r["backend"], int(r["size"])): r for r in rows}


def write_csv_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_latex_table(
    path: Path, *, caption: str, label: str, columns: list[tuple[str, str]], rows: list[dict[str, Any]], note: str
) -> None:
    align = "l" * len(columns)
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        rf"\caption{{{tex_escape(caption)}}}",
        rf"\label{{{label}}}",
        rf"\begin{{tabular}}{{{align}}}",
        r"\toprule",
        " & ".join(rf"\textbf{{{header}}}" for _, header in columns) + r" \\",
        r"\midrule",
    ]
    for row in rows:
        lines.append(" & ".join(tex_escape(row[key]) for key, _ in columns) + r" \\")
    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabular}",
            r"\begin{minipage}{\linewidth}",
            r"\vspace{1ex}",
            rf"\footnotesize{{\textit{{Note:}} {tex_escape(note)}}}",
            r"\end{minipage}",
            r"\end{table}",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    rows = payload.get("results", [])
    if not rows:
        return
    tables_dir.mkdir(parents=True, exist_ok=True)
    by_key = row_map(rows)
    sizes = sorted({int(r["size"]) for r in rows}, key=lambda value: (value == FULL_SIZE, value))
    table_rows = []
    for law in LAWS:
        for size in sizes:
            pandas_row = by_key.get((law, "pandas", size))
            polars_row = by_key.get((law, "polars", size))
            if pandas_row is None and polars_row is None:
                continue
            table_rows.append(
                {
                    "law": LAW_LABELS[law],
                    "size": case_size_label(size),
                    "fastmob_pandas": fmt_pair(pandas_row),
                    "fastmob_polars": fmt_pair(polars_row),
                }
            )
    write_csv_rows(tables_dir / "mobility_laws_table.csv", table_rows)
    write_latex_table(
        tables_dir / "mobility_laws_table.tex",
        caption="Runtime and memory benchmark for the three mobility-law fits on YJMob-backed inputs.",
        label="tab:mobility_laws_benchmark",
        columns=[
            ("law", "Law"),
            ("size", "Size"),
            ("fastmob_pandas", "Fastmob pandas s / MB"),
            ("fastmob_polars", "Fastmob polars s / MB"),
        ],
        rows=table_rows,
        note=(
            "Memory is measured via a separate Memray native-trace invocation. Timings are "
            "profiler-free operation-only perf_counter measurements after input construction "
            "and any per-law preparation (H3 tessellation for daily_lognormal, jump-length "
            "extraction for truncated_powerlaw); only the fit call itself is timed."
        ),
    )


def regenerate_tables(args: argparse.Namespace) -> int:
    payload = json.loads(args.results_json.read_text(encoding="utf-8"))
    write_tables(payload, args.output_dir or args.results_json.parent / "tables")
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--child-mode", choices=["run"], default=None)
    parser.add_argument("--law", choices=LAWS, default=LAWS[0])
    parser.add_argument("--backend", choices=BACKENDS, default=BACKENDS[0])
    parser.add_argument("--size", type=int, default=1_000_000)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(DEFAULT_SIZES))
    parser.add_argument("--laws", choices=LAWS, nargs="+", default=None)
    parser.add_argument("--backends", choices=BACKENDS, nargs="+", default=None)
    parser.add_argument("--h3-resolution", type=int, default=DEFAULT_H3_RESOLUTION)
    parser.add_argument("--yjmob-data-path", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--case-timeout-seconds", type=float, default=1800.0)
    parser.add_argument("--tables-from", dest="results_json", type=Path, default=None)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.child_mode:
        return run_child(args)
    if args.results_json:
        return regenerate_tables(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
