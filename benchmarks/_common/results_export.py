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
from benchmarks.correctness.rules import NOT_EQUIVALENT

RUN_DIR_RE = re.compile(r"^py\d+_")  # <pyXYZ>_<cpu>_<N>c[_variant]
ORDER_LABELS = {"raw": "indexed", "sorted": "presorted", "indexed": "indexed", "presorted": "presorted"}
COLUMNS = [
    "suite", "operation", "library", "backend", "comparison_mode", "env_id", "measured_with_fastmob_env_id",
    "order", "rung", "size", "threads", "status", "average_seconds", "stdev_seconds",
    "minimum_seconds", "maximum_seconds", "warmup_seconds", "iterations", "mean_ci95_lower_seconds", "mean_ci95_upper_seconds",
    "mean_ci_scope", "cpu_ratio", "threads1_reused", "not_single_threaded",
    "operation_memory_mb", "gross_rss_mb", "memory_method",
    "cold_status", "cold_memory_mb", "cold_memory_method", "cold_censored_by_rung",
    "steady_status", "steady_memory_mb", "steady_memory_method", "steady_censored_by_rung",
    "censored_by_rung", "correctness", "code_hash", "presorted_kwarg", "pair_first", "pair_position",
    "fresh_input_per_call", "output_rows", "output_columns", "output_checksum", "data_file", "data_sha256", "data_order",
    "host", "cpu_model", "logical_cores", "cpu_governor", "harness_commit", "library_version", "fastmob_version",
    "python_version", "reason", "run_dir",
]
SAMPLE_IDENTITY = ("suite", "operation", "library", "backend", "env_id", "code_hash", "order", "rung", "size", "threads", "host", "threads1_reused")
SAMPLE_COLUMNS = [*SAMPLE_IDENTITY, "iteration", "seconds"]
GROUP_KEY = ("suite", "operation", "rung", "size", "order", "threads", "host", "code_hash", "data_sha256")
SERIES_KEY = ("host", "code_hash", "threads", "order", "fastmob_env_id", "fastmob_backend", "library", "library_env_id", "comparison_mode")
MEMORY_MODES = ("cold", "steady")


def is_smoke_path(path: Path) -> bool:
    return "results_smoke" in path.absolute().parts or "results_smoke" in path.resolve().parts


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
    ci = data.get("mean_ci95_seconds") or (None, None)
    memory_modes = data.get("memory_modes") or {}
    order = _first(data, "order", "input_order") or ""
    size = _first(data, "size", "n_pairs", "n")
    return {
        "suite": suite,
        "operation": _first(data, "name", "operation", "metric", "case") or path.stem,
        "library": data["library"],
        "backend": data.get("backend") or "",
        "env_id": data.get("env_id") or "",
        "comparison_mode": data.get("comparison_mode") or data.get("backend") or "default",
        "measured_with_fastmob_env_id": data.get("measured_with_fastmob_env_id") or "",
        "order": ORDER_LABELS.get(str(order), str(order)),
        "rung": data.get("rung") or "",
        "size": size_label(size) if isinstance(size, int) else (size or ""),
        "size_rows": size if isinstance(size, int) else 0,
        "threads": data.get("threads") or ("1" if run_slug.endswith("_threads1") else "default"),
        "status": data["status"],
        "average_seconds": data.get("average_seconds"),
        "stdev_seconds": data.get("stdev_seconds"),
        "minimum_seconds": data.get("minimum_seconds"),
        "maximum_seconds": data.get("maximum_seconds"),
        "warmup_seconds": data.get("warmup_seconds"),
        "iterations": _first(data, "iterations_completed", "iterations"),
        "mean_ci95_lower_seconds": ci[0],
        "mean_ci95_upper_seconds": ci[1],
        "mean_ci_scope": data.get("mean_ci_scope"),
        "cpu_ratio": data.get("cpu_ratio"),
        "threads1_reused": bool(data.get("threads1_reused")),
        "not_single_threaded": bool(data.get("not_single_threaded")),
        "operation_memory_mb": _first(data, "operation_memory_mb", "average_peak_memory_mb"),
        "gross_rss_mb": data.get("gross_max_rss_mb"),
        "memory_method": data.get("memory_method") or "",
        **{
            f"{mode}_{column}": memory_modes.get(mode, {}).get(key)
            for mode in MEMORY_MODES
            for column, key in (("status", "status"), ("memory_mb", "delta_mb"), ("memory_method", "method"),
                                ("censored_by_rung", "censored_by_rung"))
        },
        "censored_by_rung": data.get("censored_by_rung"),
        "correctness": data.get("correctness"),
        "code_hash": data.get("code_hash") or "",
        "presorted_kwarg": data.get("presorted_kwarg"),
        "pair_first": data.get("pair_first"),
        "pair_position": data.get("pair_position"),
        "fresh_input_per_call": data.get("fresh_input_per_call"),
        "output_rows": digest.get("rows"),
        "output_kind": digest.get("kind"),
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


def _read_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _campaign_root(path: Path) -> Path | None:
    return next((parent.parent for parent in path.parents if parent.name == "runs"), None)


def collect(roots: list[Path]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Read flat and versioned checkpoints, excluding smoke and archived artifacts."""
    rows, samples = [], []
    seen: set[Path] = set()
    ledgers, hosts = {}, {}
    for root in roots:
        if is_smoke_path(root):
            continue
        paths = sorted(
            checkpoint
            for directory in root.rglob("checkpoints")
            if directory.is_dir() and not is_smoke_path(directory) and "superseded" not in directory.parts
            for checkpoint in directory.rglob("*.json")
        )
        for path in paths:
            canonical = path.resolve()
            if canonical in seen or is_smoke_path(canonical):
                continue
            seen.add(canonical)
            data = _read_json(path)
            campaign = _campaign_root(path)
            if campaign and campaign not in ledgers:
                ledgers[campaign] = _read_json(campaign / "campaign_state" / "ledger.json")
                hosts[campaign] = _read_json(campaign / "campaign_state" / "host_facts.json")
            if campaign and not data.get("host"):
                data["host"] = hosts[campaign]
            row = flatten_checkpoint(path, data)
            if row is None:
                continue
            multithreaded = ledgers.get(campaign, {}).get("multi_threaded_libraries")
            variants = [row]
            if (isinstance(multithreaded, list) and row["threads"] == "default" and row["library"] != "fastmob"
                    and row["library"] not in multithreaded):
                variants.append({**row, "threads": "1", "threads1_reused": True})
            for variant in variants:
                rows.append(variant)
                for i, seconds in enumerate(data.get("times_seconds") or [], start=1):
                    samples.append({k: variant[k] for k in SAMPLE_IDENTITY} | {"iteration": i, "seconds": seconds})

    def key(row):
        return tuple(row[k] for k in SAMPLE_IDENTITY if k != "threads1_reused")

    real = {key(row) for row in rows if not row["threads1_reused"]}
    rows = [row for row in rows if not row["threads1_reused"] or key(row) not in real]
    samples = [row for row in samples if not row["threads1_reused"] or key(row) not in real]
    return sorted(rows, key=key), sorted(samples, key=lambda row: (key(row), row["iteration"]))


def collect_verdicts(roots: list[Path]) -> dict[tuple, dict]:
    verdicts = {}
    for root in roots:
        for path in root.rglob("correctness/*/*/verdicts.json"):
            if is_smoke_path(path):
                continue
            report = _read_json(path)
            if report.get("status") != "pass":
                continue
            for row in report.get("verdicts", []):
                key = (
                    report["host"], report["code_hash"], report["fastmob_env_id"],
                    row["suite"], row["operation"], row["library"], row["env_id"], row["backend"],
                    ORDER_LABELS.get(row["order"], row["order"]),
                )
                verdicts[key] = row
    return verdicts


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
    return row["status"] == "ok" and _positive(row["average_seconds"])


def geomean(values: list[float]) -> float | None:
    values = [v for v in values if v > 0]
    return math.exp(sum(math.log(v) for v in values) / len(values)) if values else None


def _correctness(fast: dict, other: dict, verdicts: dict) -> tuple[str, str | None]:
    rule = (other["suite"], other["operation"], other["library"])
    if rule in NOT_EQUIVALENT:
        return "not equivalent", NOT_EQUIVALENT[rule]
    key = (
        fast["host"], fast["code_hash"], fast["env_id"], *rule, other["env_id"], fast["backend"], fast["order"],
    )
    verdict = verdicts.get(key, {})
    return verdict.get("correctness", "unverified"), verdict.get("reason")


def _positive(value: Any) -> bool:
    return isinstance(value, (int, float)) and math.isfinite(value) and value > 0


def comparisons(rows: list[dict[str, Any]], verdicts: dict | None = None) -> list[dict[str, Any]]:
    """Pair subjects with matching files, code and run settings at each rung."""
    verdicts = verdicts or {}
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[k] for k in GROUP_KEY)].append(row)
    records = []
    for key, members in groups.items():
        for fast in (row for row in members if row["library"] == "fastmob"):
            for other in (row for row in members if row["library"] != "fastmob"):
                correctness, reason = _correctness(fast, other, verdicts)
                exact = correctness == "pass" and _usable(fast) and _usable(other)
                output_differs = (
                    fast["output_kind"] == other["output_kind"] == "table"
                    and fast["output_rows"] is not None and other["output_rows"] is not None
                    and fast["output_rows"] != other["output_rows"]
                )
                record = {
                    **dict(zip(GROUP_KEY, key, strict=True)),
                    "size_rows": fast["size_rows"], "library": other["library"], "library_env_id": other["env_id"],
                    "fastmob_env_id": fast["env_id"], "fastmob_backend": fast["backend"],
                    "comparison_mode": other["comparison_mode"],
                    "fastmob_status": fast["status"], "library_status": other["status"],
                    "fastmob_seconds": fast["average_seconds"], "library_seconds": other["average_seconds"],
                    "fastmob_censored_by_rung": fast["censored_by_rung"], "library_censored_by_rung": other["censored_by_rung"],
                    "speedup": other["average_seconds"] / fast["average_seconds"] if exact else None,
                    "correctness": correctness, "correctness_reason": reason, "digest_disagreement": output_differs,
                    "presorted_kwarg": fast["presorted_kwarg"],
                    "threads1_reused": other["threads1_reused"],
                    "not_single_threaded": fast["not_single_threaded"] or other["not_single_threaded"],
                    "measured_with_fastmob_env_id": other["measured_with_fastmob_env_id"],
                    "comparison_reused": bool(other["measured_with_fastmob_env_id"] and
                                              other["measured_with_fastmob_env_id"] != fast["env_id"]),
                }
                for mode in MEMORY_MODES:
                    m_f, m_o = fast[f"{mode}_memory_mb"], other[f"{mode}_memory_mb"]
                    eligible = exact and fast[f"{mode}_status"] == other[f"{mode}_status"] == "ok"
                    record[f"{mode}_memory_ratio"] = m_o / m_f if eligible and _positive(m_f) and _positive(m_o) else None
                    for side, row in (("fastmob", fast), ("library", other)):
                        record[f"{side}_{mode}_status"] = row[f"{mode}_status"]
                        record[f"{side}_{mode}_censored_by_rung"] = row[f"{mode}_censored_by_rung"]
                records.append(record)
    return records


def _rung_rank(record: dict) -> float:
    match = re.fullmatch(r"[gb](\d+)", record["rung"])
    if match:
        return int(match[1])
    size = record["size_rows"]
    return math.inf if size == -1 else size


def _operation_series(record: dict) -> tuple:
    return (*(record[key] for key in SERIES_KEY), record["suite"], record["operation"])


def _largest_completed(records: list[dict], field: str) -> list[dict]:
    selected = {}
    for record in records:
        if record[field] is None:
            continue
        key = _operation_series(record)
        if key not in selected or _rung_rank(record) > _rung_rank(selected[key]):
            selected[key] = record
    return list(selected.values())


def headline(records: list[dict[str, Any]]) -> list[dict]:
    summary = {}
    fields = ("speedup", *(f"{mode}_memory_ratio" for mode in MEMORY_MODES))
    largest = {field: _largest_completed(records, field) for field in fields}
    for field, selected in largest.items():
        series = defaultdict(list)
        for record in selected:
            series[tuple(record[key] for key in SERIES_KEY)].append(record[field])
        for key, values in series.items():
            entry = summary.setdefault(key, {**dict(zip(SERIES_KEY, key, strict=True)), "cases": 0, "wins": 0})
            entry[f"geomean_{field}"] = geomean(values)
            if field == "speedup":
                entry.update(cases=len(values), wins=sum(value > 1 for value in values),
                             min_speedup=min(values), max_speedup=max(values))
    return [summary[key] for key in sorted(summary)]


def censored_list(records: list[dict]) -> list[dict]:
    selected = {}
    for record in records:
        if record["correctness"] != "pass":
            continue
        for mode in ("speed", *MEMORY_MODES):
            suffix = "" if mode == "speed" else f"_{mode}"
            for side, completed in (("fastmob", "library"), ("library", "fastmob")):
                status = record[f"{side}{suffix}_status"]
                origin = record[f"{side}{suffix}_censored_by_rung"]
                if record[f"{completed}{suffix}_status"] != "ok" or (status != "timeout" and not origin):
                    continue
                key = (*_operation_series(record), mode, side)
                if key not in selected or _rung_rank(record) < _rung_rank(selected[key]):
                    selected[key] = {**record, "phase": mode, "timed_out_subject": side,
                                     "censored_status": status, "originating_rung": origin or record["rung"]}
    return [selected[key] for key in sorted(selected)]


def attach_case_verdicts(rows: list[dict], records: list[dict]) -> None:
    values = defaultdict(set)
    key_fields = (*GROUP_KEY, "library", "env_id", "comparison_mode")
    for record in records:
        key = (*[record[key] for key in GROUP_KEY], record["library"], record["library_env_id"], record["comparison_mode"])
        values[key].add(record["correctness"])
    for row in rows:
        if row["library"] != "fastmob":
            rule = (row["suite"], row["operation"], row["library"])
            labels = values.get(tuple(row[key] for key in key_fields), {"not equivalent" if rule in NOT_EQUIVALENT else "unverified"})
            row["correctness"] = "; ".join(sorted(labels))


# ---------------------------------------------------------------------------------------------------------------------
# SVG + Markdown
# ---------------------------------------------------------------------------------------------------------------------


def bar_svg(title: str, subtitle: str, bars: list[tuple[str, float]], unit: str = "x") -> str:
    """Horizontal bar chart on a log scale, 1x marked; dependency-free so it renders on GitHub."""
    width, left, row, top = 720, 190, 30, 64
    height = top + row * len(bars) + 28
    upper = math.log10(max([v for _, v in bars] + [2.0]) * 1.25)
    lower = math.log10(min([v for _, v in bars] + [1.0]) / 1.25)
    scale = (width - left - 90) / (upper - lower)

    def x(value: float) -> float:
        return left + (math.log10(value) - lower) * scale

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
        parts.append(f'<rect x="{min(x(value), x(1)):.1f}" y="{y + 4}" width="{max(abs(x(value) - x(1)), 1.5):.1f}" height="18" rx="2" fill="#2f6fdb"/>')
        parts.append(f'<text x="{x(value) + 6:.1f}" y="{y + 18}">{value:.2f}{unit}</text>')
    parts.append(f'<text x="{x(1)}" y="{height - 8}" text-anchor="middle" fill="#777">1x = same speed (log scale)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def _esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _fmt(value: float | None, digits: int = 2) -> str:
    return "n/a" if value is None else f"{value:,.{digits}f}"


def write_comparisons(records: list[dict], out_dir: Path) -> list[Path]:
    written = []
    by_host = defaultdict(list)
    for row in records:
        by_host[row["host"] or "unknown_host"].append(row)
    for host, members in by_host.items():
        path = out_dir / re.sub(r"[^A-Za-z0-9_.-]+", "_", host) / "comparisons.csv"
        columns = [key for key in members[0] if key != "size_rows"]
        _write(path, columns, members)
        written.append(path)
    return written


def _cell(value: Any) -> str:
    return str(value if value is not None else "").replace("|", "&#124;").replace("\n", " ")


def _mark(row: list[Any]) -> str:
    return "| " + " | ".join(_cell(value) for value in row) + " |"


def results_markdown(rows: list[dict[str, Any]], records: list[dict[str, Any]], *, commit: str = "", charts: dict[str, str] | None = None) -> str:
    head = headline(records)
    hosts = sorted({(r["cpu_model"], str(r["logical_cores"]), r["cpu_governor"]) for r in rows if r["cpu_model"]})
    versions = sorted({f'{r["library"]} {r["library_version"]}' for r in rows if r["library_version"]})
    out = ["# Benchmark results", ""]
    if not head:
        out += ["No comparison has a completed speed pair and a passing V0 verdict.", ""]
    else:
        out += [
            "Each exact comparison uses the largest rung per operation where both subjects completed and V0 passed.",
            "",
            _mark(["Host", "Code", "Fastmob environment", "Backend", "Library environment", "Mode", "Order", "Threads",
                   "Cases", "Fastmob wins", "Geomean speedup", "Speedup range", "Cold memory ratio", "Steady memory ratio"]),
            _mark(["---"] * 14),
        ]
        for row in head:
            out.append(_mark([
                row["host"], row["code_hash"][:12], row["fastmob_env_id"], row["fastmob_backend"],
                row["library_env_id"] or row["library"], row["comparison_mode"], row["order"], row["threads"], row["cases"],
                row["wins"], _ratio(row.get("geomean_speedup")),
                f"{_ratio(row['min_speedup'])}–{_ratio(row['max_speedup'])}",
                _ratio(row.get("geomean_cold_memory_ratio")), _ratio(row.get("geomean_steady_memory_ratio")),
            ]))
        out += ["", "Ratios divide the comparison library's mean seconds or memory delta by fastmob's. "
                "Memory uses the largest rung with positive readings for each mode.", ""]
    for description, path in (charts or {}).items():
        out += [f"![{description}]({path})", ""]

    censored = censored_list(records)
    if censored:
        out += ["## Timeouts and larger-rung skips", "",
                _mark(["Host", "Operation", "Rung", "Order", "Threads", "Fastmob", "Library", "Phase", "Subject", "Status", "Timeout rung"]),
                _mark(["---"] * 11)]
        for row in censored:
            out.append(_mark([
                row["host"], row["operation"], row["rung"] or row["size"], row["order"], row["threads"],
                f"{row['fastmob_env_id']} {row['fastmob_backend']}", row["library_env_id"] or row["library"], row["phase"],
                row["timed_out_subject"], row["censored_status"], row["originating_rung"],
            ]))
        out.append("")

    excluded = sum(row["correctness"] != "pass" for row in records)
    if excluded:
        out += [f"{excluded} comparison rows were excluded from exact ratios by correctness or equivalence checks.", ""]
    if records:
        out += ["<details><summary>Comparison details</summary>", "",
                _mark(["Suite", "Operation", "Rung", "Order", "Threads", "Fastmob", "Library", "Status",
                       "Fastmob s", "Library s", "Speedup", "Correctness", "Flags"]),
                _mark(["---"] * 13)]
        for row in records:
            flags = [label for field, label in (
                ("digest_disagreement", "output row count differs"), ("threads1_reused", "threads1_reused"),
                ("not_single_threaded", "not_single_threaded"), ("comparison_reused", "comparison reused"),
            ) if row[field]]
            out.append(_mark([
                row["suite"], row["operation"], row["rung"] or row["size"], row["order"], row["threads"],
                f"{row['fastmob_env_id']} {row['fastmob_backend']}".strip(), row["library_env_id"] or row["library"],
                f"{row['fastmob_status']} / {row['library_status']}", _fmt(row["fastmob_seconds"], 4),
                _fmt(row["library_seconds"], 4), _ratio(row["speedup"]),
                f"{row['correctness']} ({row['correctness_reason']})" if row["correctness_reason"] else row["correctness"],
                ", ".join(flags),
            ]))
        out += ["", "</details>", ""]
    out += ["## Setup", ""]
    for cpu, cores, governor in hosts:
        out.append(f"- {cpu}, {cores} logical cores, governor `{governor or 'unknown'}`.")
    if not hosts:
        out.append(f"- Host run directories recorded as {', '.join(sorted({r['run_dir'] for r in rows if r['run_dir']})) or 'unknown'}.")
    if versions:
        out.append(f"- Libraries include {', '.join(versions)}.")
    if commit:
        out.append(f"- Exported with harness commit `{commit}`.")
    out += ["- [Methodology](../METHODOLOGY.md)", "- Case, comparison, and iteration CSVs are in the host directories.", ""]
    return "\n".join(out)


def _ratio(value: float | None) -> str:
    return "n/a" if value is None else f"{value:,.2f}x"
