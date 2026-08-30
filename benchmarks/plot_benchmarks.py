#!/usr/bin/env python3
"""Create CPU/library runtime and memory barplots from benchmark results.

Examples::

    python3 benchmarks/plot_benchmarks.py --suite all
    python3 benchmarks/plot_benchmarks.py --suite privacy --results-root benchmarks/privacy/results/py313_intel_xeon_silver_4316_40c_repeat30
"""

from __future__ import annotations

import argparse
import csv
import gc
import json
import math
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

try:
    from benchmarks.plotting_common import COLORS, HATCHES, architecture_label, finite_positive, import_matplotlib, save_figure, style_axis
except ModuleNotFoundError:  # direct execution as ``python benchmarks/plot_benchmarks.py``
    from plotting_common import COLORS, HATCHES, architecture_label, finite_positive, import_matplotlib, save_figure, style_axis

ROOT = Path(__file__).resolve().parents[1]
SUITES = (
    "preprocessing", "measures", "motifs", "mobility_laws", "social_recast",
    "network", "generative_models", "privacy", "trajectory_hierarchy",
    "jump_lengths", "next_location",
)
MEMORY_FIELDS = ("average_peak_memory_mb", "operation_memray_peak_mb", "operation_memory_mb", "average_peak_memory")
CONTEXT_KEYS = {
    "library", "backend", "operation", "name", "benchmark", "algorithm", "stage", "size", "rows",
    "tier", "order", "dataset", "profile", "input_order",
}


def _metadata(payload: dict[str, Any], root: Path) -> dict[str, Any]:
    metadata = payload.get("metadata", {}) if isinstance(payload.get("metadata"), dict) else {}
    metadata = {**payload, **metadata}
    fallback = re.sub(r"^py\d+_", "", root.name).replace("_", " ")
    return {"cpu": architecture_label(metadata, fallback), "python": root.name.split("_", 1)[0], "metadata": metadata}


def _record(context: dict[str, Any], value: dict[str, Any], meta: dict[str, Any], source: Path) -> dict[str, Any] | None:
    runtime = finite_positive(value.get("average_seconds"))
    if runtime is None:
        runtime = finite_positive(value.get("mean"))
    memory = next((finite_positive(value.get(field)) for field in MEMORY_FIELDS if finite_positive(value.get(field)) is not None), None)
    if runtime is None and memory is None:
        return None
    label = next((context.get(key) for key in ("operation", "name", "benchmark", "algorithm", "stage") if context.get(key) is not None), source.stem)
    scale = next((context.get(key) for key in ("tier", "size", "rows") if context.get(key) is not None), "default")
    library = str(context.get("library") or "unknown library")
    backend = context.get("backend")
    series = f"{meta['cpu']} / {library}" + (f" {backend}" if backend else "")
    samples = [finite_positive(item) for item in value.get("times_seconds", [])]
    samples = [item for item in samples if item is not None][:3]
    if len(samples) < 2 and runtime is not None:
        samples = [runtime]
    error = math.sqrt(sum((item - sum(samples) / len(samples)) ** 2 for item in samples) / (len(samples) - 1)) if len(samples) > 1 else None
    memory_samples = [finite_positive(item) for item in value.get("peak_memory_mb", [])]
    memory_samples = [item for item in memory_samples if item is not None][:3]
    if len(memory_samples) > 1:
        memory_error = math.sqrt(sum((item - sum(memory_samples) / len(memory_samples)) ** 2 for item in memory_samples) / (len(memory_samples) - 1))
    else:
        memory_error = None
    return {
        "cpu": meta["cpu"], "library": library, "backend": backend, "series": series,
        "operation": str(label), "scale": str(scale), "runtime": runtime, "memory": memory,
        "error": error, "memory_error": memory_error,
        "status": value.get("status", "ok"), "source": str(source),
    }


def _walk_json(node: Any, context: dict[str, Any], meta: dict[str, Any], source: Path, rows: list[dict[str, Any]]) -> None:
    if isinstance(node, dict):
        local = dict(context)
        for key in CONTEXT_KEYS:
            if key in node and not isinstance(node[key], (dict, list)):
                local[key] = node[key]
        item = _record(local, node, meta, source)
        if item:
            rows.append(item)
        for key, child in node.items():
            if isinstance(child, (dict, list)):
                child_context = dict(local)
                if key not in ("results", "metrics", "stages", "metadata", "params"):
                    child_context.setdefault("operation", key)
                _walk_json(child, child_context, meta, source, rows)
    elif isinstance(node, list):
        for child in node:
            _walk_json(child, context, meta, source, rows)


def load_json_rows(path: Path, root: Path) -> list[dict[str, Any]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    meta = _metadata(payload if isinstance(payload, dict) else {}, root)
    rows: list[dict[str, Any]] = []
    _walk_json(payload, {}, meta, path, rows)
    return rows


def load_csv_rows(path: Path, root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            common = {"cpu": "Unknown CPU", "source": str(path), "status": raw.get("status", "ok")}
            library = raw.get("library", "")
            if "fastmob_pandas_seconds" in raw:
                for backend in ("pandas", "polars"):
                    value = finite_positive(raw.get(f"fastmob_{backend}_seconds"))
                    if value is not None:
                        rows.append({**common, "library": "fastmob", "backend": backend, "series": f"Unknown CPU / fastmob {backend}", "operation": raw.get("benchmark", path.stem), "scale": raw.get("size", "default"), "runtime": value, "memory": None, "error": None, "memory_error": None})
                continue
            runtime_key = next((key for key in ("average_seconds", "adjusted_mean_s", "full_mean_s", "mean") if finite_positive(raw.get(key)) is not None), None)
            if runtime_key:
                library = library or raw.get("library", "unknown library")
                rows.append({**common, "library": library, "backend": None, "series": f"Unknown CPU / {library}", "operation": raw.get("stage", raw.get("operation", path.stem)), "scale": raw.get("tier", raw.get("size_label", raw.get("size", "default"))), "runtime": finite_positive(raw[runtime_key]), "memory": None, "error": None, "memory_error": None})
    return rows


def files_for_root(root: Path, suite: str) -> list[Path]:
    paths = []
    for path in root.rglob("*"):
        allowed_suffixes = (".json", ".csv")
        if not path.is_file() or path.suffix not in allowed_suffixes or "recovered" in path.parts or "partial" in path.name or "invocations" in path.name:
            continue
        if any(part.startswith("checkpoint") for part in path.parts):
            continue
        paths.append(path)
    return sorted(paths)


def load_rows(suite: str, roots: list[Path]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for root in roots:
        for path in files_for_root(root, suite):
            try:
                if path.suffix == ".json":
                    rows.extend(load_json_rows(path, root))
                else:
                    rows.extend(load_csv_rows(path, root))
            except (OSError, json.JSONDecodeError, UnicodeDecodeError):
                continue
    # Prefer the canonical table payload over duplicate standalone/checkpoint outputs.
    unique: dict[tuple[Any, ...], dict[str, Any]] = {}
    for row in rows:
        key = (row["cpu"], row["series"], row["operation"], row["scale"], row.get("runtime"), row.get("memory"))
        unique.setdefault(key, row)
    return list(unique.values())


def plot_rows(rows: list[dict[str, Any]], output: Path, metric: str, title: str) -> bool:
    rows = [row for row in rows if row.get(metric) is not None]
    if not rows:
        return False
    _, plt = import_matplotlib()
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        groups[row["operation"]].append(row)
    columns = min(3, max(1, len(groups)))
    figure, axes = plt.subplots((len(groups) + columns - 1) // columns, columns, figsize=(8 * columns, 6 * ((len(groups) + columns - 1) // columns)), squeeze=False)
    series_order = sorted({row["series"] for row in rows})
    for axis, (operation, group) in zip(axes.flat, sorted(groups.items())):
        scales = list(dict.fromkeys(row["scale"] for row in group))
        x = list(range(len(scales)))
        width = 0.8 / max(1, len(series_order))
        for index, series in enumerate(series_order):
            values = {row["scale"]: row[metric] for row in group if row["series"] == series}
            axis.bar([position + (index - (len(series_order) - 1) / 2) * width for position in x], [values.get(scale, float("nan")) for scale in scales], yerr=[next((row.get("error" if metric == "runtime" else "memory_error") for row in group if row["series"] == series and row["scale"] == scale), 0) or 0 for scale in scales], capsize=3, width=width, color=COLORS[index % len(COLORS)], hatch=("" if "preprocessing" in title.lower() else HATCHES[index % len(HATCHES)]), edgecolor="black", label=series)
        style_axis(axis, ylabel="Runtime (seconds, logarithmic scale)" if metric == "runtime" else "Peak memory (MB, logarithmic scale)", title=operation)
        axis.set_xticks(x)
        axis.set_xticklabels(scales, rotation=35, ha="right")
    for axis in axes.flat[len(groups):]:
        axis.remove()
    handles, labels = axes.flat[0].get_legend_handles_labels()
    if handles:
        figure.legend(handles, labels, loc="upper center", ncol=min(4, len(labels)), fontsize=10)
    figure.suptitle(title, fontsize=19, y=1.02)
    save_figure(figure, output, plt)
    return True


def _scale_rank(value: str) -> tuple[int, float]:
    """Order benchmark scales, treating ``full`` as the largest case."""
    text = str(value).lower().replace(",", "")
    if text == "full":
        return (2, float("inf"))
    match = re.search(r"[-+]?\d+(?:\.\d+)?", text)
    return (1, float(match.group(0)) if match else -1)


def plot_preprocessing_largest_case(rows: list[dict[str, Any]], output: Path, metric: str) -> bool:
    """Plot every preprocessing metric together at its largest available case."""
    rows = [row for row in rows if row.get(metric) is not None]
    if not rows:
        return False
    base_series = lambda row: row["library"] + (f" {row['backend']}" if row.get("backend") else "")
    largest_by_series: dict[tuple[str, str], tuple[int, float]] = {}
    for row in rows:
        key = (row["operation"], row["library"] + (f" {row['backend']}" if row.get("backend") else ""))
        largest_by_series[key] = max(largest_by_series.get(key, (0, -1)), _scale_rank(row["scale"]))
    rows = [
        row for row in rows
        if _scale_rank(row["scale"]) == largest_by_series[(row["operation"], base_series(row))]
    ]
    _, plt = import_matplotlib()
    group_operations = (
        ("Preprocessing", ("filter", "compress", "stay_locations", "cluster")),
        ("Simplification", ("simplify_douglas_peucker", "simplify_top_down_time_ratio", "simplify_min_distance", "simplify_min_time_delta", "simplify_max_distance")),
        ("Outlier detection", ("outlier_hampel", "outlier_greedy", "outlier_smart_greedy", "outlier_zheng")),
        ("Segmentation and trajectory similarity", ("segment_angle_change", "segment_observation_gap", "segment_speed", "segment_stop", "segment_value_change", "segment_temporal", "interpolate_linear", "smooth_kalman", "distance_dtw", "distance_frechet", "distance_hausdorff", "distance_lcss")),
    )
    present = {row["operation"] for row in rows}
    group_operations = tuple((title, tuple(operation for operation in operations if operation in present)) for title, operations in group_operations)
    # Keep fastmob's CPU runs as separate bars, while comparison-library
    # values remain one aggregated bar per library. Fastmob error bars use
    # the repeated timing samples stored for that CPU/backend combination.
    grouped_values: dict[tuple[str, str], list[float]] = defaultdict(list)
    grouped_errors: dict[tuple[str, str], list[float]] = defaultdict(list)
    for row in rows:
        value = row.get(metric)
        if value is not None:
            if row["library"] == "fastmob":
                series = f"{row['cpu']} / {base_series(row)}"
            else:
                series = base_series(row)
            grouped_values[(row["operation"], series)].append(value)
            error_key = "error" if metric == "runtime" else "memory_error"
            row_error = row.get(error_key)
            if row_error is not None:
                grouped_errors[(row["operation"], series)].append(row_error)
    series_order = sorted(
        {series for _, series in grouped_values},
        key=lambda series: (0 if " / fastmob " in series else 1, series),
    )
    values: dict[tuple[str, str], float] = {}
    errors: dict[tuple[str, str], float] = {}
    for key, grouped in grouped_values.items():
        values[key] = sum(grouped) / len(grouped)
        if len(grouped) > 1:
            errors[key] = math.sqrt(sum((value - values[key]) ** 2 for value in grouped) / (len(grouped) - 1))
        elif grouped_errors[key]:
            errors[key] = grouped_errors[key][0]
        else:
            errors[key] = 0.0
    case_label = "largest available case per CPU/library metric"
    xlabel = (
        f"Runtime (seconds, logarithmic scale; largest case: {case_label})"
        if metric == "runtime"
        else f"Peak memory (MB, logarithmic scale; largest case: {case_label})"
    )
    figure, axes = plt.subplots(2, 2, figsize=(22, 16), squeeze=False)
    for axis, (group_title, operations) in zip(axes.flat, group_operations):
        y = list(range(len(operations)))
        width = 0.8 / max(1, len(series_order))
        for index, series in enumerate(series_order):
            axis.barh(
                [position + (index - (len(series_order) - 1) / 2) * width for position in y],
                [values.get((operation, series), float("nan")) for operation in operations],
                xerr=[errors.get((operation, series), 0.0) for operation in operations],
                capsize=4,
                height=width,
                color=COLORS[index % len(COLORS)],
                edgecolor="black",
                label=series,
            )
        axis.set_xscale("log")
        axis.set_ylabel("Metric", fontsize=13)
        axis.set_title(group_title, fontsize=15)
        axis.grid(axis="x", which="both", alpha=0.25)
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)
        axis.set_xlabel(xlabel, fontsize=12)
        axis.set_yticks(y)
        axis.set_yticklabels([operation.replace("_", " ") for operation in operations])
    handles, labels = axes.flat[0].get_legend_handles_labels()
    if handles:
        fastmob_count = sum(" / fastmob " in label for label in labels)
        figure.legend(
            handles,
            labels,
            loc="upper center",
            bbox_to_anchor=(0.5, 0.965),
            ncol=max(1, fastmob_count),
            fontsize=8,
        )
    figure.suptitle("Preprocessing metrics at the largest case", fontsize=20, y=0.995)
    save_figure(figure, output, plt)
    return True


def suite_roots(suite: str) -> list[Path]:
    return [path for path in Path(ROOT / "benchmarks" / suite / "results").iterdir() if path.is_dir()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", choices=["all", *SUITES], default="all")
    parser.add_argument("--results-root", type=Path, action="append", help="Explicit result root; repeat for multiple CPUs")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--metric", choices=("runtime", "memory", "both"), default="both")
    parser.add_argument(
        "--preprocessing-largest-case",
        action="store_true",
        help="For preprocessing, create a single all-metrics figure at the largest available case.",
    )
    args = parser.parse_args(argv)
    suites = SUITES if args.suite == "all" else (args.suite,)
    for suite in suites:
        roots = args.results_root if args.results_root and len(suites) == 1 else suite_roots(suite)
        rows = load_rows(suite, roots)
        output_dir = args.output_dir or (ROOT / "benchmarks" / suite / "results")
        special_preprocessing = suite == "preprocessing" and args.preprocessing_largest_case
        if args.metric in ("runtime", "both"):
            if special_preprocessing:
                plot_preprocessing_largest_case(rows, output_dir / "preprocessing_runtime_largest_case_comparison.pdf", "runtime")
            else:
                plot_rows(rows, output_dir / f"{suite}_runtime_comparison.pdf", "runtime", f"{suite.replace('_', ' ').title()} runtime comparison")
        if args.metric in ("memory", "both"):
            if special_preprocessing:
                plot_preprocessing_largest_case(rows, output_dir / "preprocessing_memory_largest_case_comparison.pdf", "memory")
            else:
                plot_rows(rows, output_dir / f"{suite}_memory_comparison.pdf", "memory", f"{suite.replace('_', ' ').title()} memory comparison")
        # Some benchmark JSON files contain complete per-iteration traces. Do
        # not retain one suite's expanded rows while loading the next suite.
        del rows
        gc.collect()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
