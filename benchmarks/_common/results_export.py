"""Flatten checkpoint JSONs into tidy CSVs and a ty-style summary (headline win counts, geometric-mean speedups, SVG bars).

Stdlib only. The checkpoints stay the source of truth (resume mechanism, git-ignored); the CSVs and ``RESULTS.md`` are what
gets published. Nothing here runs a benchmark or reads a dataset: it only reads result JSON.
"""

from __future__ import annotations

import json
import math
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from benchmarks._common.output import size_label, write_csv_rows

RUN_DIR_RE = re.compile(r"^py\d+_")  # <pyXYZ>_<cpu>_<N>c[_variant]
ORDER_LABELS = {"raw": "indexed", "sorted": "presorted", "indexed": "indexed", "presorted": "presorted"}
COLUMNS = [
    "suite", "operation", "library", "backend", "order", "size", "threads", "status", "average_seconds", "stdev_seconds",
    "minimum_seconds", "warmup_seconds", "iterations", "operation_memory_mb", "gross_rss_mb", "memory_method",
    "fresh_input_per_call", "output_rows", "output_columns", "output_checksum", "data_file", "data_sha256", "data_order",
    "host", "cpu_model", "logical_cores", "cpu_governor", "harness_commit", "library_version", "fastmob_version",
    "python_version", "reason", "run_dir",
]
SAMPLE_COLUMNS = ["suite", "operation", "library", "backend", "order", "size", "threads", "host", "iteration", "seconds"]
GROUP_KEY = ("suite", "operation", "size", "order", "threads", "host")


def _first(data: dict[str, Any], *keys: str) -> Any:
    for key in keys:
        if data.get(key) is not None:
            return data[key]
    return None


def _library_version(library: str, versions: dict[str, str]) -> str | None:
    aliases = {"skmob": ("scikit-mobility", "skmob"), "ptrail": ("ptrail", "PTRAIL")}
    for name in aliases.get(library, (library,)):
        if name in versions:
            return versions[name]
    return None


def suite_and_host(path: Path) -> tuple[str, str]:
    """Resolve the suite and host for flat and versioned checkpoint layouts."""
    checkpoint_dir = next((parent for parent in path.parents if parent.name == "checkpoints"), path.parent)
    run_dir = checkpoint_dir.parent
    if RUN_DIR_RE.match(run_dir.name):
        suite = run_dir.parent.parent.name if run_dir.parent.name == "results" else run_dir.parent.name
        return suite, run_dir.name
    if run_dir.parent.name in {"default", "threads1"} and RUN_DIR_RE.match(run_dir.parent.parent.name):
        return run_dir.name, run_dir.parent.parent.name
    return run_dir.name, ""


def flatten_checkpoint(path: Path, data: dict[str, Any]) -> dict[str, Any] | None:
    """One CSV row per checkpoint; ``None`` for files that are not a case result."""
    if not isinstance(data, dict) or "status" not in data or "library" not in data:
        return None
    suite, run_slug = suite_and_host(path)
    host_info = data.get("host") or {}
    provenance = data.get("provenance") or {}
    versions = provenance.get("versions") or {}
    digest = data.get("output_digest") or {}
    order = _first(data, "order", "input_order") or ""
    size = _first(data, "size", "n_pairs", "n")
    return {
        "suite": suite,
        "operation": _first(data, "name", "operation", "metric", "case") or path.stem,
        "library": data["library"],
        "backend": data.get("backend") or "",
        "order": ORDER_LABELS.get(str(order), str(order)),
        "size": size_label(size) if isinstance(size, int) else (size or ""),
        "threads": data.get("threads") or ("1" if run_slug.endswith("_threads1") else "default"),
        "status": data["status"],
        "average_seconds": data.get("average_seconds"),
        "stdev_seconds": data.get("stdev_seconds"),
        "minimum_seconds": data.get("minimum_seconds"),
        "warmup_seconds": data.get("warmup_seconds"),
        "iterations": _first(data, "iterations_completed", "iterations"),
        "operation_memory_mb": _first(data, "operation_memory_mb", "average_peak_memory_mb"),
        "gross_rss_mb": data.get("gross_max_rss_mb"),
        "memory_method": data.get("memory_method") or "",
        "fresh_input_per_call": data.get("fresh_input_per_call"),
        "output_rows": digest.get("rows"),
        "output_columns": digest.get("columns"),
        "output_checksum": digest.get("numeric_sum"),
        "data_file": data.get("data_file") or "",
        "data_sha256": data.get("data_file_sha256") or "",
        "data_order": data.get("data_order") or "",
        "host": run_slug.removesuffix("_threads1") or host_info.get("cpu_model") or "",
        "cpu_model": host_info.get("cpu_model") or "",
        "logical_cores": host_info.get("logical_cores"),
        "cpu_governor": host_info.get("cpu_governor") or "",
        "harness_commit": host_info.get("harness_commit") or provenance.get("harness_commit") or "",
        "library_version": _library_version(str(data["library"]), versions),
        "fastmob_version": versions.get("fastmob"),
        "python_version": provenance.get("python_version") or "",
        "reason": (data.get("reason") or "")[:200] if data["status"] != "ok" else "",
        "run_dir": run_slug,
    }


def collect(roots: list[Path]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Read flat and versioned checkpoints under ``roots``."""
    rows, samples = [], []
    for root in roots:
        try:
            paths = sorted(
                checkpoint
                for directory in Path(root).rglob("checkpoints")
                if directory.is_dir()
                for checkpoint in directory.rglob("*.json")
            )
        except OSError:  # unreadable subdirectory (e.g. root-owned Docker cache)
            continue
        for path in paths:
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            row = flatten_checkpoint(path, data)
            if row is None:
                continue
            rows.append(row)
            for i, seconds in enumerate(data.get("times_seconds") or [], start=1):
                samples.append({k: row[k] for k in ("suite", "operation", "library", "backend", "order", "size", "threads", "host")}
                               | {"iteration": i, "seconds": seconds})
    key = lambda r: (r["suite"], r["operation"], r["size"], r["order"], r["threads"], r["library"], r["backend"])  # noqa: E731
    rows.sort(key=key)
    samples.sort(key=lambda r: (r["suite"], r["operation"], r["size"], r["order"], r["threads"], r["library"], r["backend"], r["iteration"]))
    return rows, samples


def write_csvs(rows: list[dict[str, Any]], samples: list[dict[str, Any]], out_dir: Path) -> list[Path]:
    """``<out>/<host>/<suite>.csv`` (+ ``<suite>_samples.csv``); host-less rows go to ``<out>/unknown_host``."""
    written = []
    by_file: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        by_file[(row["host"] or "unknown_host", row["suite"])].append(row)
    sample_file: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in samples:
        sample_file[(row["host"] or "unknown_host", row["suite"])].append(row)
    for (host, suite), group in by_file.items():
        directory = Path(out_dir) / re.sub(r"[^A-Za-z0-9_.-]+", "_", host)
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{suite}.csv"
        _write(path, COLUMNS, group)
        written.append(path)
        if sample_file.get((host, suite)):
            sp = directory / f"{suite}_samples.csv"
            _write(sp, SAMPLE_COLUMNS, sample_file[(host, suite)])
            written.append(sp)
    return written


def _write(path: Path, columns: list[str], rows: list[dict[str, Any]]) -> None:
    write_csv_rows(path, [{c: ("" if r.get(c) is None else r[c]) for c in columns} for r in rows])


# ---------------------------------------------------------------------------------------------------------------------
# Summary statistics
# ---------------------------------------------------------------------------------------------------------------------


def _usable(row: dict[str, Any]) -> bool:
    return row["status"] == "ok" and isinstance(row["average_seconds"], (int, float)) and row["average_seconds"] > 0


def geomean(values: list[float]) -> float | None:
    values = [v for v in values if v > 0]
    return math.exp(sum(math.log(v) for v in values) / len(values)) if values else None


def comparisons(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One record per (case group, comparison library): fastmob's best backend versus that library.

    ``agrees`` is False when both outputs report a row count and the counts differ; such records are kept in the CSV-style
    detail but excluded from the headline numbers (a speedup against a different answer is not a speedup).
    """
    groups: dict[tuple, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        groups[tuple(row[k] for k in GROUP_KEY)].append(row)
    records = []
    for key, members in groups.items():
        fast = [r for r in members if r["library"] == "fastmob" and _usable(r)]
        if not fast:
            continue
        best = min(fast, key=lambda r: r["average_seconds"])
        for lib in sorted({r["library"] for r in members} - {"fastmob"}):
            cands = [r for r in members if r["library"] == lib and _usable(r)]
            if not cands:
                continue
            other = min(cands, key=lambda r: r["average_seconds"])
            mem_ratio = None
            m_f, m_o = best["operation_memory_mb"], other["operation_memory_mb"]
            if isinstance(m_f, (int, float)) and isinstance(m_o, (int, float)) and m_f > 0 and m_o > 0:
                mem_ratio = m_o / m_f
            rows_f, rows_o = best["output_rows"], other["output_rows"]
            records.append({
                **dict(zip(GROUP_KEY, key, strict=True)), "library": lib, "fastmob_backend": best["backend"],
                "fastmob_seconds": best["average_seconds"], "library_seconds": other["average_seconds"],
                "speedup": other["average_seconds"] / best["average_seconds"], "memory_ratio": mem_ratio,
                "agrees": not (rows_f is not None and rows_o is not None and rows_f != rows_o),
            })
    return records


def headline(records: list[dict[str, Any]]) -> dict[str, Any]:
    valid = [r for r in records if r["agrees"]]
    cases = {tuple(r[k] for k in GROUP_KEY) for r in valid}
    lost = {tuple(r[k] for k in GROUP_KEY) for r in valid if r["speedup"] < 1}
    per_library = {}
    for lib in sorted({r["library"] for r in valid}):
        sub = [r for r in valid if r["library"] == lib]
        per_library[lib] = {
            "cases": len(sub), "wins": sum(r["speedup"] > 1 for r in sub),
            "geomean_speedup": geomean([r["speedup"] for r in sub]),
            "geomean_memory_ratio": geomean([r["memory_ratio"] for r in sub if r["memory_ratio"]]),
            "min_speedup": min(r["speedup"] for r in sub), "max_speedup": max(r["speedup"] for r in sub),
        }
    return {"cases": len(cases), "fastest_cases": len(cases) - len(lost), "per_library": per_library,
            "excluded_disagreeing_output": len(records) - len(valid)}


# ---------------------------------------------------------------------------------------------------------------------
# SVG + Markdown
# ---------------------------------------------------------------------------------------------------------------------


def bar_svg(title: str, subtitle: str, bars: list[tuple[str, float]], unit: str = "x") -> str:
    """Horizontal bar chart on a log scale, 1x marked; dependency-free so it renders on GitHub."""
    width, left, row, top = 720, 190, 30, 64
    height = top + row * len(bars) + 28
    top_value = max([v for _, v in bars] + [2.0])
    span = math.log10(top_value * 1.25)
    scale = (width - left - 90) / span

    def x(value: float) -> float:
        return left + max(math.log10(max(value, 1.0)), 0) * scale

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        'font-family="system-ui,sans-serif" font-size="13">',
        '<rect width="100%" height="100%" fill="#fff"/>',
        f'<text x="16" y="24" font-size="16" font-weight="600">{_esc(title)}</text>',
        f'<text x="16" y="44" fill="#555">{_esc(subtitle)}</text>',
        f'<line x1="{x(1)}" y1="{top - 6}" x2="{x(1)}" y2="{top + row * len(bars)}" stroke="#999" stroke-dasharray="3 3"/>',
    ]
    for i, (label, value) in enumerate(bars):
        y = top + i * row
        parts.append(f'<text x="{left - 8}" y="{y + 18}" text-anchor="end">{_esc(label)}</text>')
        parts.append(f'<rect x="{left}" y="{y + 4}" width="{max(x(value) - left, 1.5):.1f}" height="18" rx="2" fill="#2f6fdb"/>')
        parts.append(f'<text x="{x(value) + 6:.1f}" y="{y + 18}">{value:.2f}{unit}</text>')
    parts.append(f'<text x="{x(1)}" y="{height - 8}" text-anchor="middle" fill="#777">1x = same speed (log scale)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def _esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _fmt(value: float | None, digits: int = 2) -> str:
    return "n/a" if value is None else f"{value:,.{digits}f}"


def results_markdown(rows: list[dict[str, Any]], records: list[dict[str, Any]], *, commit: str = "", charts: dict[str, str] | None = None) -> str:
    head = headline(records)
    hosts = sorted({(r["cpu_model"], r["logical_cores"], r["cpu_governor"]) for r in rows if r["cpu_model"]})
    versions = sorted({f'{r["library"]} {r["library_version"]}' for r in rows if r["library_version"]})
    out = ["# Benchmark results", ""]
    if not head["cases"]:
        return "\n".join(out + ["No case has both a fastmob result and a comparison-library result yet.", ""])
    out += [
        f"In these benchmarks, fastmob was the fastest library on **{head['fastest_cases']} of {head['cases']}** cases "
        "(a case is one operation at one size, input order and thread setting; fastmob's faster backend is used).", "",
    ]
    if charts and charts.get("overall"):
        out += [f"![Geometric-mean speedup per library]({charts['overall']})", ""]
    out += ["| Library | Cases | fastmob faster | Geomean speedup | Range | Geomean memory ratio |", "|---|---:|---:|---:|---:|---:|"]
    for lib, s in head["per_library"].items():
        out.append(f"| {lib} | {s['cases']} | {s['wins']} | {_fmt(s['geomean_speedup'])}x | "
                   f"{_fmt(s['min_speedup'])}x to {_fmt(s['max_speedup'])}x | {_fmt(s['geomean_memory_ratio'])}x |")
    out += ["", "Speedup = library mean seconds / fastmob mean seconds. Memory ratio = library / fastmob operation memory "
            "(cases where either side reports zero are left out of that column).", ""]
    if head["excluded_disagreeing_output"]:
        out += [f"{head['excluded_disagreeing_output']} comparisons were excluded because the two libraries returned a different "
                "number of output rows.", ""]
    out += ["## By suite", "", "| Suite | Library | Cases | Geomean speedup |", "|---|---|---:|---:|"]
    for suite in sorted({r["suite"] for r in records}):
        for lib in sorted({r["library"] for r in records if r["suite"] == suite}):
            sub = [r for r in records if r["suite"] == suite and r["library"] == lib and r["agrees"]]
            if sub:
                out.append(f"| {suite} | {lib} | {len(sub)} | {_fmt(geomean([r['speedup'] for r in sub]))}x |")
    out += ["", "<details><summary>Every compared case</summary>", "",
            "| Suite | Operation | Size | Order | Threads | Library | fastmob s | Library s | Speedup |", "|---|---|---|---|---|---|---:|---:|---:|"]
    for r in sorted(records, key=lambda r: (r["suite"], r["operation"], r["size"], r["order"], r["threads"], r["library"])):
        flag = "" if r["agrees"] else " *"
        out.append(f"| {r['suite']} | {r['operation']} | {r['size']} | {r['order']} | {r['threads']} | {r['library']} | "
                   f"{r['fastmob_seconds']:.4g} | {r['library_seconds']:.4g} | {r['speedup']:.2f}x{flag} |")
    out += ["", "`*` output row counts differ; not counted above.", "", "</details>", "", "## Setup", ""]
    for cpu, cores, governor in hosts:
        out.append(f"- Host: {cpu}, {cores} logical cores, governor `{governor or 'unknown'}`.")
    if versions:
        out.append(f"- Libraries: {', '.join(versions)}.")
    if not hosts:
        out += [f"- Host run directories: {', '.join(sorted({r['run_dir'] for r in rows if r['run_dir']})) or 'unknown'} (CPU model not recorded in these checkpoints)."]
    if commit:
        out.append(f"- Harness commit: `{commit}`.")
    out += ["- Protocol: [METHODOLOGY.md](METHODOLOGY.md) (fresh process per case, 1 warm-up, mean of N fresh-input iterations, "
            "peak-RSS delta in a separate pass).",
            "- Raw numbers: the CSV files next to this page (one row per case, plus every iteration in `*_samples.csv`).", ""]
    return "\n".join(out)
