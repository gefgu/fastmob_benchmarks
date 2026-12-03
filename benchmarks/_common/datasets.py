"""Canonical dataset locations, overridable by environment variable.

Convention: ``data/raw/`` holds untouched downloads; ``data/`` holds the derived
benchmark inputs (sorted/unsorted CSVs, parquet). Every benchmark resolves
paths through this module instead of hard-coding them.

``scripts/data_manifest.json`` is the single list of official sources (URL,
sha256, size, licence note) and of every derived file, grouped into the
``quick`` (Brightkite only) and ``full`` (adds GeoLife and the user tiers)
tiers. ``scripts/fetch_data.sh`` downloads the sources; ``scripts/
build_derived_data.py`` generates the derived files.
"""

from __future__ import annotations

import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("FASTMOB_BENCH_DATA", REPO_ROOT / "data"))
RAW_DIR = DATA_DIR / "raw"

BRIGHTKITE_RAW = Path(os.environ.get("BRIGHTKITE_DATA", RAW_DIR / "loc-brightkite_totalCheckins.txt.gz"))
BRIGHTKITE_SORTED_4M = DATA_DIR / "brightkite_sorted_4M.csv"
BRIGHTKITE_UNSORTED_4M = DATA_DIR / "brightkite_unsorted_4M.csv"
GEOLIFE_SORTED_FULL = DATA_DIR / "geolife_sorted_full.csv"
GEOLIFE_UNSORTED_FULL = DATA_DIR / "geolife_unsorted_full.csv"
YJMOB_ENV_VARS = ("FASTMOB_YJMOB_DATA_PATH", "YJMOB_DATA")  # YJMOB_DATA kept as an alias


def yjmob_path() -> Path:
    """YJMob100K WGS84 parquet (columns uid, timestamp, lat, lon): env override, else ``data/raw/``.

    ``FASTMOB_YJMOB_DATA_PATH`` wins, then the ``YJMOB_DATA`` alias. The file is a manual
    download plus a manual conversion (there is no converter in this repo).
    """
    for var in YJMOB_ENV_VARS:
        value = os.environ.get(var)
        if value:
            return Path(value)
    return RAW_DIR / "yjmob_wgs84_simple.parquet"


YJMOB = yjmob_path()
GEOLIFE_RAW_ZIP = RAW_DIR / "Geolife Trajectories 1.3.zip"


def geolife_data_dir(path: Path | str | None = None) -> Path:
    """Directory holding the per-user folders (000/, 001/, ...) of the extracted GeoLife archive.

    ``path`` (default: ``$GEOLIFE_RAW_DIR`` or ``data/raw/Geolife Trajectories 1.3/Data``) may be
    the extracted root or its ``Data`` directory; the ``Data`` directory is returned either way.
    """
    path = Path(path or os.environ.get("GEOLIFE_RAW_DIR") or RAW_DIR / "Geolife Trajectories 1.3" / "Data")
    if (path / "Data" / "000" / "Trajectory").is_dir():
        return path / "Data"
    return path


GEOLIFE_RAW_DIR = geolife_data_dir()

MANIFEST_PATH = REPO_ROOT / "scripts" / "data_manifest.json"
TIERS = ("quick", "full")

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
    cache[key] = file_sha256(path)
    try:
        _CHECKSUM_CACHE.write_text(json.dumps(cache, indent=1), encoding="utf-8")
    except OSError:
        pass
    return cache[key]


def file_sha256(path: Path) -> str:
    """Hash a file without writing to the dataset directory."""
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


@dataclass(frozen=True)
class LadderInput:
    path: Path
    sha256: str
    rows: int
    users: int


def read_ladder(path: Path) -> dict:
    ladder = json.loads(path.read_text(encoding="utf-8"))
    if ladder.get("schema_version") != 1 or not isinstance(ladder.get("datasets"), dict):
        raise ValueError(f"unsupported ladder manifest: {path}")
    return ladder


def resolve_ladder_input(path: Path, dataset: str, rung: str, order: str) -> LadderInput:
    try:
        record = read_ladder(path)["datasets"][dataset]["rungs"][rung]
        entry = record[order]
    except KeyError as exc:
        raise ValueError(f"missing {dataset}/{rung}/{order} in {path}") from exc
    return LadderInput((path.parent / entry["path"]).resolve(), entry["sha256"], record["rows"], record["users"])


def manifest(path: Path | None = None) -> dict:
    """Parsed ``scripts/data_manifest.json`` (``sources`` and ``derived`` lists)."""
    return json.loads(Path(path or MANIFEST_PATH).read_text(encoding="utf-8"))


def sources(*, manual: bool | None = None, path: Path | None = None) -> list[dict]:
    """Manifest source entries; ``manual=True/False`` keeps only (non-)manual downloads."""
    entries = manifest(path)["sources"]
    if manual is None:
        return list(entries)
    return [entry for entry in entries if bool(entry.get("manual")) is manual]


def source(name: str, *, path: Path | None = None) -> dict:
    for entry in manifest(path)["sources"]:
        if entry["name"] == name:
            return entry
    raise KeyError(f"no source named {name!r} in {path or MANIFEST_PATH}")


def raw_path(name: str, *, data_dir: Path | None = None, path: Path | None = None) -> Path:
    """Where the (verified) download of source ``name`` lives: ``<data>/raw/<filename>``."""
    return Path(data_dir or DATA_DIR) / "raw" / source(name, path=path)["filename"]


def expected_files(tier: str = "full", *, data_dir: Path | None = None, path: Path | None = None) -> list[Path]:
    """Derived files under the data dir that ``tier`` ("quick" or "full") must produce.

    ``full`` is a superset of ``quick``. Entries whose manifest ``location`` is
    ``repo`` (small MoveTK driver inputs inside ``benchmarks/``) are excluded;
    use :func:`expected_repo_files` for those. Entries flagged ``optional``
    (they need a manual download) are excluded as well.
    """
    return [Path(data_dir or DATA_DIR) / p for p, loc in _derived(tier, path) if loc == "data"]


def expected_repo_files(tier: str = "full", *, path: Path | None = None) -> list[Path]:
    return [REPO_ROOT / p for p, loc in _derived(tier, path) if loc == "repo"]


def _derived(tier: str, path: Path | None) -> list[tuple[str, str]]:
    if tier not in TIERS:
        raise ValueError(f"unknown tier {tier!r}; expected one of {TIERS}")
    allowed = TIERS[: TIERS.index(tier) + 1]
    return [
        (entry["file"], entry.get("location", "data"))
        for entry in manifest(path)["derived"]
        if entry["tier"] in allowed and not entry.get("optional")
    ]


def verify_download(name: str, file: Path | None = None, *, path: Path | None = None) -> str:
    """Return the sha256 of the download for ``name`` after checking it against the manifest.

    Raises ``ValueError`` on mismatch or when the manifest has no checksum.
    """
    entry = source(name, path=path)
    expected = entry.get("sha256")
    if not expected:
        raise ValueError(f"manifest source {name!r} has no sha256; refusing to trust the download")
    file = Path(file) if file is not None else raw_path(name, path=path)
    actual = sha256_of(file)
    if actual != expected:
        raise ValueError(f"sha256 mismatch for {file}: expected {expected}, got {actual}")
    return actual
