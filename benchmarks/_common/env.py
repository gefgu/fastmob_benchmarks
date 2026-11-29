"""Resolve which interpreter runs each library's benchmark child process."""

from __future__ import annotations

import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# library -> (environment variable stem, in-repo virtualenv candidates)
_LIBRARY_ENVS: dict[str, tuple[str, tuple[str, ...]]] = {
    "fastmob": ("FASTMOB", (".venv",)),
    "skmob": ("SKMOB", (".venv-skmob", "scikitmobility/.venv")),
    "movingpandas": ("MOVINGPANDAS", (".venv-movingpandas", "movingpandas/.venv")),
    "ptrail": ("PTRAIL", (".venv-ptrail", "ptrail/.venv")),
    "humobi": ("HUMOBI", (".venv-humobi", "humobi/.venv")),
    "trackintel": ("TRACKINTEL", (".venv-trackintel", "trackintel/.venv")),
    "transbigdata": ("TRANSBIGDATA", (".venv-transbigdata", "transbigdata/.venv")),
    "pymove": ("PYMOVE", (".venv-pymove", "pymove/.venv")),
    "tracktable": ("TRACKTABLE", (".venv-tracktable", "tracktable/.venv")),
}

# Last resort for fastmob only: the sibling checkout many hosts still use.
# Never silent -- the warning and the resolved path end up in the checkpoint.
_LEGACY_SIBLING_FASTMOB_VENV = REPO_ROOT.parent / "fastmob" / ".venv"


def resolve_python(library: str, *, warn: bool = True) -> Path | None:
    """Return the interpreter for ``library`` or ``None`` when none exists.

    Order: ``$<LIB>_PYTHON`` (an interpreter), ``$<LIB>_VENV`` (a venv root),
    ``$FASTMOB_BENCH_VENV`` (fastmob only, historical name), the in-repo
    virtualenvs listed above, then -- fastmob only -- the legacy sibling venv.
    """
    stem, in_repo = _LIBRARY_ENVS.get(library, (library.upper(), (f".venv-{library}", f"{library}/.venv")))
    explicit = os.environ.get(f"{stem}_PYTHON")
    if explicit and Path(explicit).exists():
        return Path(explicit)
    roots = [os.environ.get(f"{stem}_VENV")]
    if library == "fastmob":
        roots.append(os.environ.get("FASTMOB_BENCH_VENV"))
    roots.extend(str(REPO_ROOT / rel) for rel in in_repo)
    for root in roots:
        if root and (Path(root) / "bin" / "python").exists():
            return Path(root) / "bin" / "python"
    if library == "fastmob" and (_LEGACY_SIBLING_FASTMOB_VENV / "bin" / "python").exists():
        if warn:
            print(
                f"WARNING: using the legacy sibling interpreter {_LEGACY_SIBLING_FASTMOB_VENV}; "
                "run `bash scripts/setup_env.sh` or set FASTMOB_PYTHON for a reproducible setup.",
                file=sys.stderr,
            )
        return _LEGACY_SIBLING_FASTMOB_VENV / "bin" / "python"
    return None
