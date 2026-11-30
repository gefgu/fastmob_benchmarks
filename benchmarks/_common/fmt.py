"""Formatting helpers shared by every table writer (stdlib only)."""

from __future__ import annotations

import re
from typing import Any

_TEX_REPLACEMENTS = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}
_TEX_PATTERN = re.compile("|".join(re.escape(char) for char in _TEX_REPLACEMENTS))


def tex_escape(value: Any) -> str:
    """Escape LaTeX special characters in ONE pass.

    (Sequential ``str.replace`` is wrong: escaping the backslash first and the braces later re-escapes the braces
    inside ``\\textbackslash{}``; the copies this replaces had that bug.)
    """
    return _TEX_PATTERN.sub(lambda match: _TEX_REPLACEMENTS[match.group(0)], str(value))


def fmt_seconds(value: Any, digits: int = 4) -> str:
    return f"{float(value):.{digits}f}" if isinstance(value, (int, float)) else "n/a"


def fmt_memory(value: Any, digits: int = 1) -> str:
    return f"{float(value):.{digits}f}" if isinstance(value, (int, float)) else "n/a"


def fmt_pair(
    row: dict[str, Any] | None,
    *,
    time_key: str = "average_seconds",
    memory_key: str = "operation_memory_mb",
    flag: str = "",
) -> str:
    """``"<mean seconds> / <MB>"`` for one result row; ``n/a`` / ``>timeout`` / the status for non-ok rows.

    ``flag`` is appended to an ok cell (e.g. ``*`` when the output digest disagrees with fastmob's).
    """
    if row is None:
        return "n/a"
    if row.get("status") == "timeout":
        return ">timeout"
    if row.get("status") != "ok":
        return row.get("status") or "n/a"
    return f"{fmt_seconds(row.get(time_key))} / {fmt_memory(row.get(memory_key))}{flag}"


def fmt_speedup(base: dict[str, Any] | None, fast: dict[str, Any] | None, *, time_key: str = "average_seconds") -> str:
    """``base / fast`` as ``12.3x`` when both rows are ok with positive mean times, else ``n/a``."""
    if base is None or fast is None or base.get("status") != "ok" or fast.get("status") != "ok":
        return "n/a"
    base_s, fast_s = base.get(time_key), fast.get(time_key)
    if not isinstance(base_s, (int, float)) or not isinstance(fast_s, (int, float)) or fast_s <= 0:
        return "n/a"
    return f"{base_s / fast_s:.1f}x"
