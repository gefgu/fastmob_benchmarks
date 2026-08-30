"""Shared styling and small data helpers for benchmark plots."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path
from typing import Any

COLORS = ("#d95f02", "#1b9e77", "#7570b3", "#e7298a", "#66a61e", "#e6ab02")
HATCHES = ("", "//", "xx", "\\\\", "..", "++")


def finite_positive(value: Any) -> float | None:
    """Return a positive finite float, suitable for a logarithmic axis."""
    try:
        result = float(value)
    except (TypeError, ValueError):
        return None
    if result <= 0 or result != result or result in (float("inf"), float("-inf")):
        return None
    return result


def architecture_label(metadata: dict[str, Any], fallback: str = "Unknown CPU") -> str:
    model = str(metadata.get("cpu_model") or "").strip()
    vendor = str(metadata.get("cpu_vendor") or "").strip()
    cores = metadata.get("cpu_cores")
    if not model:
        model = vendor or fallback
    for token in ("(R)", "(TM)", "(C)", " CPU", " Processor"):
        model = model.replace(token, "")
    model = " ".join(model.replace("@", " @").split())
    return f"{model} ({cores}c)" if cores else model


def result_roots(results_dir: Path) -> list[Path]:
    """Find machine-specific result directories, in stable order."""
    return sorted(path for path in results_dir.iterdir() if path.is_dir() and not path.name.startswith("."))


def import_matplotlib() -> tuple[Any, Any]:
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as exc:  # pragma: no cover - depends on environment
        raise RuntimeError("matplotlib is required to create benchmark plots") from exc
    return matplotlib, plt


def style_axis(axis: Any, *, ylabel: str, title: str) -> None:
    axis.set_yscale("log")
    axis.set_ylabel(ylabel, fontsize=15)
    axis.set_title(title, fontsize=15)
    axis.grid(axis="y", which="both", alpha=0.25)
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)


def save_figure(figure: Any, output: Path, plt: Any) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    figure.tight_layout(rect=(0, 0, 1, 0.90))
    figure.savefig(output, dpi=200, bbox_inches="tight")
    plt.close(figure)
