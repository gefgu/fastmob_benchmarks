"""Caption phrases shared by the table writers (stdlib only)."""

from __future__ import annotations

from benchmarks._common.output import FULL_SIZE, size_label


def rows_phrase(size: int) -> str:
    """``"at 100k rows"`` / ``"at 4M rows"`` / ``"on the full dataset"`` -- never ``"at -1 rows"``."""
    return "on the full dataset" if size == FULL_SIZE else f"at {size_label(size)} rows"
