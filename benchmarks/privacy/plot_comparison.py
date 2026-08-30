#!/usr/bin/env python3
"""Plot scikit-mobility versus Fastmob privacy-suite runtimes."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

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
LIBRARIES = (
    ("skmob", "skmob_privacy_speed_{order}prebuilt_tdf.json", "#d95f02"),
    ("fastmob pandas", "fastmob_privacy_speed_{order}pandas.json", "#1b9e77"),
    ("fastmob polars", "fastmob_privacy_speed_{order}polars.json", "#7570b3"),
)


def load_metrics(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    results = payload.get("results", [])
    return results[0].get("metrics", {}) if results else {}


def read_order(results_root: Path, order: str) -> dict[str, dict[str, float]]:
    order_prefix = "" if order == "raw" else "sorted_"
    values: dict[str, dict[str, float]] = {}
    for label, pattern, _ in LIBRARIES:
        path = results_root / pattern.format(order=order_prefix)
        metrics = load_metrics(path)
        values[label] = {
            attack: float(metrics[attack]["average_seconds"])
            for attack in ATTACKS
            if metrics.get(attack, {}).get("status") == "ok"
            and isinstance(metrics[attack].get("average_seconds"), (int, float))
            and metrics[attack]["average_seconds"] > 0
        }
    return values


def plot_comparison(results_root: Path, output_path: Path) -> None:
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError("matplotlib is required to create this plot") from exc

    figure, axes = plt.subplots(1, 2, figsize=(24, 10), sharey=True)
    x = list(range(len(ATTACKS)))
    width = 0.22
    hatches = ("", "//", "xx")
    attack_labels = [attack.removesuffix("_kl2").replace("_", " ") for attack in ATTACKS]

    for axis, (order, panel_label) in zip(axes, (("raw", "Indexed input"), ("sorted", "Presorted input"))):
        values = read_order(results_root, order)
        for library_index, (label, _, color) in enumerate(LIBRARIES):
            positions = [position + (library_index - 1) * width for position in x]
            axis.bar(
                positions,
                [values[label].get(attack, float("nan")) for attack in ATTACKS],
                width=width,
                color=color,
                hatch=hatches[library_index],
                edgecolor="black",
                label=label,
            )

        axis.set_yscale("log")
        axis.set_xticks(x)
        axis.set_xticklabels(attack_labels, rotation=35, ha="right")
        axis.tick_params(axis="both", labelsize=30)
        axis.set_xlabel(panel_label, fontsize=30)
        axis.grid(axis="y", which="both", alpha=0.25)
        axis.legend(loc="upper right", fontsize=13.5)
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)

    axes[0].set_ylabel("Runtime (seconds, logarithmic scale)", fontsize=30)
    figure.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(figure)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    script_path = Path(__file__).resolve()
    default_results = script_path.parent / "results" / "py313_intel_xeon_silver_4316_40c_repeat30"
    parser.add_argument("--results-root", type=Path, default=default_results)
    parser.add_argument(
        "--output",
        type=Path,
        default=default_results / "privacy_comparison.pdf",
        help="Output PDF path",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        plot_comparison(args.results_root, args.output)
    except (OSError, KeyError, json.JSONDecodeError, RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
