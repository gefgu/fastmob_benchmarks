"""Canonical dataset locations, overridable by environment variable.

Convention: ``data/raw/`` holds untouched downloads; ``data/`` holds the derived
benchmark inputs (sorted/unsorted CSVs, parquet). Every benchmark resolves
paths through this module instead of hard-coding them.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("FASTMOB_BENCH_DATA", REPO_ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"

BRIGHTKITE_RAW = Path(os.environ.get("BRIGHTKITE_DATA", RAW_DIR / "loc-brightkite_totalCheckins.txt.gz"))
BRIGHTKITE_SORTED_4M = DATA_DIR / "brightkite_sorted_4M.csv"
BRIGHTKITE_UNSORTED_4M = DATA_DIR / "brightkite_unsorted_4M.csv"
GEOLIFE_SORTED_FULL = DATA_DIR / "geolife_sorted_full.csv"
GEOLIFE_UNSORTED_FULL = DATA_DIR / "geolife_unsorted_full.csv"
YJMOB = Path(os.environ.get("YJMOB_DATA", DATA_DIR / "yjmob_wgs84_simple.parquet"))

_CHECKSUM_CACHE = DATA_DIR / ".checksums.json"


def unsorted_counterpart(sorted_path: Path) -> Path:
    """``geolife_sorted_full.csv`` -> ``geolife_unsorted_full.csv`` (same dataset, shuffled rows)."""
    name = sorted_path.name
    if "_sorted_" not in name:
        raise ValueError(f"{sorted_path} has no '_sorted_' in its name; cannot derive its unsorted counterpart")
    return sorted_path.with_name(name.replace("_sorted_", "_unsorted_", 1))


def path_for_order(data_path: Path, order: str) -> Path:
    """The on-disk file whose row order matches ``order`` ("raw"=Indexed, "sorted"=Presorted).

    Accepts either member of a sorted/unsorted pair and returns the right one,
    so ``--order`` can never silently run against the other ordering's file.
    """
    data_path = Path(data_path)
    name = data_path.name
    if order == "raw":
        if "_unsorted_" in name:
            return data_path
        target = unsorted_counterpart(data_path)
    elif order == "sorted":
        target = data_path.with_name(name.replace("_unsorted_", "_sorted_", 1)) if "_unsorted_" in name else data_path
    else:
        raise ValueError(f"unknown order {order!r}")
    if not target.exists():
        raise FileNotFoundError(f"order={order!r} needs {target} (see METHODOLOGY.md, data section)")
    return target


def sha256_of(path: Path) -> str:
    """sha256 of ``path``, cached by (size, mtime) in ``data/.checksums.json``."""
    path = Path(path)
    stat = path.stat()
    key = f"{path.resolve()}:{stat.st_size}:{int(stat.st_mtime)}"
    cache: dict[str, str] = {}
    try:
        cache = json.loads(_CHECKSUM_CACHE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        pass
    if key in cache:
        return cache[key]
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 24), b""):
            digest.update(block)
    cache[key] = digest.hexdigest()
    try:
        _CHECKSUM_CACHE.write_text(json.dumps(cache, indent=1), encoding="utf-8")
    except OSError:
        pass
    return cache[key]
