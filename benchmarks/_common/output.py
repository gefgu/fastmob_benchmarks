"""JSON/CSV/LaTeX output helpers (named output.py, not io.py, so it can never shadow the stdlib) shared by every runner (stdlib only)."""

from __future__ import annotations

import csv
import json
import tempfile
from pathlib import Path
from typing import Any

from benchmarks._common.fmt import tex_escape

FULL_SIZE = -1  # sentinel for "all rows"; never print it as a number


def smoke_root(path: Path) -> Path | None:
    for location in (path.absolute(), path.resolve()):
        for candidate in (location, *location.parents):
            if candidate.name == "results_smoke":
                return candidate.resolve()
    return None


def size_label(size: int) -> str:
    """``-1`` -> ``full``; ``4_000_000`` -> ``4M``; ``10_000`` -> ``10k``; otherwise the number."""
    if size == FULL_SIZE:
        return "full"
    if size >= 1_000_000 and size % 1_000_000 == 0:
        return f"{size // 1_000_000}M"
    if size >= 1_000 and size % 1_000 == 0:
        return f"{size // 1_000}k"
    return str(size)


def write_json(payload: dict[str, Any], output_path: Path) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return output_path


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    """Write via a temporary file in the same directory, so a crash never leaves a half-written checkpoint."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")
        tmp_name = handle.name
    Path(tmp_name).replace(path)


def write_csv_rows(path: Path, rows: list[dict[str, Any]]) -> None:
    if not rows:
        return
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_latex_table(
    path: Path,
    *,
    caption: str,
    label: str,
    columns: list[tuple[str, str]],
    rows: list[dict[str, Any]],
    note: str,
) -> None:
    """A booktabs table with a short note (CONTRIBUTING.md: notes stay 1-3 lines). ``columns`` = (row key, header)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        rf"\caption{{{tex_escape(caption)}}}",
        rf"\label{{{label}}}",
        rf"\begin{{tabular}}{{{'l' * len(columns)}}}",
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
