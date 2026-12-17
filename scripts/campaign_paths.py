"""Store campaign paths relative to the campaign root, the data directory or the repository.

The ledger and the data lock hold absolute paths in memory and ``{root}``, ``{data}`` and ``{repo}``
prefixes on disk, so a moved checkout resumes. Absolute paths written by older code are read unchanged
and rewritten on the next save.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def _walk(value: Any, convert) -> Any:
    if isinstance(value, dict):
        return {convert(key): _walk(item, convert) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_walk(item, convert) for item in value]
    return convert(value) if isinstance(value, str) else value


def encode(value: Any, bases: list[tuple[str, Path]]) -> Any:
    """Replace a leading base directory with its token. The first matching base wins."""
    def convert(text: str) -> str:
        for token, base in bases:
            prefix = f"{base}/"
            if text.startswith(prefix):
                return f"{{{token}}}/{text[len(prefix):]}"
        return text
    return _walk(value, convert)


def decode(value: Any, bases: list[tuple[str, Path]], old_root: str | None = None, repo: Path | None = None) -> Any:
    """Expand tokens. ``old_root`` also moves absolute paths of a previous checkout to ``repo``."""
    def convert(text: str) -> str:
        for token, base in bases:
            prefix = f"{{{token}}}/"
            if text.startswith(prefix):
                return f"{base}/{text[len(prefix):]}"
        if old_root and repo and text.startswith(f"{old_root.rstrip('/')}/"):
            return f"{repo}/{text[len(old_root.rstrip('/')) + 1:]}"
        return text
    return _walk(value, convert)
