#!/usr/bin/env python3
"""Plot Trackintel vs. fastmob trajectory-hierarchy timings by CPU.

The default input is the JSON output produced by the sibling
``fastmob_benchmarks`` project.  The plot intentionally contains only the
three expensive pipeline stages used in the paper table.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

STAGES = ("generate_staypoints", "generate_triplegs", "generate_trips")

ARCHITECTURES = {
    "i7-10700": "Intel Core i7-10700 (8C/16T)",
    "intel-core-i7-10700": "Intel Core i7-10700 (8C/16T)",
    "xeon-4316": "Intel Xeon Silver 4316 (20C/40T)",
    "intel-xeon-silver-4316": "Intel Xeon Silver 4316 (20C/40T)",
    "ryzen-9950x3d": "Ryzen 9 9950X3D (16C/32T)",
    "amd-ryzen-9-9950x3d": "Ryzen 9 9950X3D (16C/32T)",
}
REQUESTED_ARCHITECTURES = tuple(
    dict.fromkeys(ARCHITECTURES.values())
)
LEGACY_RAW_ARCHITECTURE = ARCHITECTURES["xeon-4316"]


@dataclass(frozen=True)
class Benchmark:
    architecture: str
    trackintel: dict[str, float]
    fastmob: dict[str, float]
    source: Path

    @property
    def combined_seconds(self) -> float:
        return sum(self.trackintel.values()) + sum(self.fastmob.values())


def _canonical_architecture(value: str) -> str | None:
    normalized = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    for key, label in ARCHITECTURES.items():
        if key in normalized:
            return label
    if "i7-10700" in normalized:
        return ARCHITECTURES["i7-10700"]
    if "4316" in normalized:
        return ARCHITECTURES["xeon-4316"]
    if "9950x3d" in normalized:
        return ARCHITECTURES["ryzen-9950x3d"]
    return None


def _architecture_for_directory(directory: Path) -> str:
    for part in (directory, *directory.parents):
        architecture = _canonical_architecture(part.name)
        if architecture:
            return architecture
    # The sibling project's original raw hierarchy results predate CPU
    # metadata.  They are the Xeon measurements reported in the trajectory_hierarchy table.
    return LEGACY_RAW_ARCHITECTURE


def _read_stage_times(path: Path) -> tuple[str, dict[str, float]] | None:
    try:
        payload: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"WARNING: unable to read benchmark JSON {path}: {exc}", file=sys.stderr)
        return None

    metadata = payload.get("metadata", {})
    architecture = _canonical_architecture(str(metadata.get("cpu_model", "")))
    architecture = architecture or _architecture_for_directory(path.parent)
    stages = payload.get("stages", {})
    values: dict[str, float] = {}
    for stage in STAGES:
        result = stages.get(stage, {})
        value = result.get("average_seconds")
        if result.get("status", "ok") != "ok" or not isinstance(value, (int, float)) or value <= 0:
            return None
        values[stage] = float(value)
    return architecture, values


def discover_benchmarks(results_root: Path) -> list[Benchmark]:
    """Discover complete full-dataset Trackintel/Fastmob pandas result pairs."""
    trackintel_files = sorted(results_root.rglob("trackintel_full.json"))
    benchmarks: list[Benchmark] = []
    for trackintel_path in trackintel_files:
        fastmob_path = trackintel_path.parent / "fastmob_pandas_full.json"
        if not fastmob_path.is_file():
            continue
        trackintel = _read_stage_times(trackintel_path)
        fastmob = _read_stage_times(fastmob_path)
        if trackintel is None or fastmob is None:
            continue
        trackintel_architecture, trackintel_values = trackintel
        fastmob_architecture, fastmob_values = fastmob
        architecture = trackintel_architecture if trackintel_architecture == fastmob_architecture else fastmob_architecture
        benchmarks.append(Benchmark(architecture, trackintel_values, fastmob_values, trackintel_path))
    return benchmarks


def select_benchmarks(
    available: list[Benchmark], requested: tuple[str, ...] = REQUESTED_ARCHITECTURES
) -> tuple[list[Benchmark], dict[str, str]]:
    if not available:
        raise ValueError("No complete Trackintel/Fastmob pandas benchmark pairs were found")
    by_architecture = {item.architecture: item for item in available}
    fallback = min(available, key=lambda item: item.combined_seconds)
    selected: list[Benchmark] = []
    fallback_for: dict[str, str] = {}
    for architecture in requested:
        benchmark = by_architecture.get(architecture)
        if benchmark is None:
            benchmark = Benchmark(architecture, fallback.trackintel, fallback.fastmob, fallback.source)
            fallback_for[architecture] = fallback.architecture
        selected.append(benchmark)
    return selected, fallback_for


def plot_benchmarks(
    benchmarks: list[Benchmark],
    output_path: Path,
    fallback_for: dict[str, str] | None = None,
) -> None:
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Patch
    except ImportError as exc:
        raise RuntimeError("matplotlib is required to create this plot") from exc

    fallback_for = fallback_for or {}
    figure, axis = plt.subplots(figsize=(14, 8))
    x = list(range(len(STAGES)))
    width = 0.11
    colors = {"trackintel": "#d95f02", "fastmob": "#1b9e77"}
    hatches = ("", "//", "xx")
    for architecture_index, benchmark in enumerate(benchmarks):
        center = [position + (architecture_index - (len(benchmarks) - 1) / 2) * 0.34 for position in x]
        for library_index, (library, values) in enumerate(
            (("trackintel", benchmark.trackintel), ("fastmob", benchmark.fastmob))
        ):
            positions = [position + (library_index - 0.5) * width for position in center]
            bars = axis.bar(
                positions,
                [values[stage] for stage in STAGES],
                width=width,
                color=colors[library],
                hatch=hatches[architecture_index % len(hatches)],
                edgecolor="black",
                label=library,
            )

    axis.set_yscale("log")
    axis.set_xticks(x)
    axis.set_xticklabels([stage.removeprefix("generate_").replace("_", " ") for stage in STAGES])
    axis.tick_params(axis="both", labelsize=30)
    axis.set_ylabel("Runtime (seconds, logarithmic scale)", fontsize=30)
    axis.grid(axis="y", which="both", alpha=0.25)
    library_handles = [Patch(facecolor=color, edgecolor="black", label=library.title()) for library, color in colors.items()]
    architecture_handles = [
        Patch(facecolor="white", edgecolor="black", hatch=hatches[index], label=architecture)
        for index, architecture in enumerate(benchmark.architecture for benchmark in benchmarks)
    ]
    axis.legend(handles=library_handles + architecture_handles, loc="upper right", fontsize=13.5)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    figure.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(figure)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    script_path = Path(__file__).resolve()
    repository_root = script_path.parents[2] if script_path.parent.name == "trajectory_hierarchy" else script_path.parents[1]
    default_results_root = repository_root / "benchmarks" / "trajectory_hierarchy" / "results"
    if script_path.parent.name != "trajectory_hierarchy":
        default_results_root = repository_root.parent / "fastmob_benchmarks" / "benchmarks" / "trajectory_hierarchy" / "results"
    parser.add_argument(
        "--results-root",
        type=Path,
        default=default_results_root,
        help="Directory to search recursively for *_full.json benchmark files",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=default_results_root / "trajectory_hierarchy_comparison.pdf",
        help="Output PDF path",
    )
    parser.add_argument(
        "--architecture",
        dest="architectures",
        action="append",
        choices=REQUESTED_ARCHITECTURES,
        help="Architecture to include; repeat to choose a subset (default: all three)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    requested = tuple(args.architectures or REQUESTED_ARCHITECTURES)
    try:
        available = discover_benchmarks(args.results_root)
        selected, fallback_for = select_benchmarks(available, requested)
        for architecture, source_architecture in fallback_for.items():
            print(f"WARNING: no complete benchmark for {architecture}; reusing fastest {source_architecture} benchmark")
        plot_benchmarks(selected, args.output, fallback_for)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
