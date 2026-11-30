#!/usr/bin/env python3
"""Build the ~30 GB radius-of-gyration input ``geolife_full_locid_30gb.csv`` deterministically.

IMPORTANT: this is a SYNTHETIC scale-up of GeoLife, not real data. The full GeoLife
CSV (``data/geolife_sorted_full.csv``, derived by ``scripts/fetch_data.sh --full``) is
~1.5 GB, so it is replicated again and again; every replica after the first gets its
user ids suffixed (``<user>_<replica>``) so user populations are disjoint and the
radius-of-gyration result is the original per-user result repeated per replica.
Timestamps and coordinates are copied verbatim. The point of the file is to hold
size, rows and the user count of a 30 GB dataset for out-of-core / lazy-evaluation
benchmarks; do not report it as a real mobility dataset.

Columns: ``user,check-in_time,latitude,longitude,location_id``, where
``location_id = round(lat, 3)_round(lon, 3)`` is produced by the repo's own builder
(``add_location_id_csv`` in ``scripts/build_derived_data.py``) so the rule is identical
to ``geolife_full_locid.csv``.

Usage:
    python benchmarks/radius_of_gyration_30gb/make_input.py                 # 30 GB (default)
    python benchmarks/radius_of_gyration_30gb/make_input.py --target-gb 5
    python benchmarks/radius_of_gyration_30gb/make_input.py --rows 1000 --input tiny.csv --output out.csv

Output is written to ``<output>.part`` and renamed on success; an existing output is
kept unless ``--force`` is given. The size target is checked per 500k-row chunk, so the
file ends within one chunk of the target (or exactly at ``--rows`` rows).
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402

OUTPUT_NAME = "geolife_full_locid_30gb.csv"
CHUNK_ROWS = 500_000
GIB = 1024**3


def _load_builder():
    """Import ``scripts/build_derived_data.py`` (not a package) to reuse its location-id builder."""
    path = REPO_ROOT / "scripts" / "build_derived_data.py"
    spec = importlib.util.spec_from_file_location("_build_derived_data_for_rog", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def replicated_user(user: str, replica: int) -> str:
    """Replica 0 keeps the original id; replica k>0 gets ``<user>_<k>`` (disjoint populations)."""
    return user if replica == 0 else f"{user}_{replica}"


def build(source: Path, output: Path, *, target_bytes: int | None, rows: int | None) -> tuple[int, int, int]:
    """Write the scaled file; returns (rows, bytes, replicas). Needs ``target_bytes`` or ``rows``."""
    import pandas as pd

    if target_bytes is None and rows is None:
        raise ValueError("need target_bytes or rows")
    builder = _load_builder()
    output.parent.mkdir(parents=True, exist_ok=True)
    part = output.with_name(output.name + ".part")
    base = output.with_name(output.name + ".base")
    for stale in (part, base):
        stale.unlink(missing_ok=True)
    try:
        # The un-replicated GeoLife rows plus location_id, via the repo's own builder.
        base_rows = builder.add_location_id_csv(source, base, nrows=rows)
        if base_rows == 0:
            raise ValueError(f"{source} has no data rows")
        written_rows = written_bytes = replica = 0
        first = True
        with part.open("w", encoding="utf-8", newline="") as out:
            while True:
                for chunk in pd.read_csv(base, dtype=str, keep_default_na=False, chunksize=CHUNK_ROWS):
                    if rows is not None and written_rows + len(chunk) > rows:
                        chunk = chunk.iloc[: rows - written_rows].copy()
                    if replica:
                        chunk = chunk.copy()
                        chunk["user"] = chunk["user"] + f"_{replica}"
                    text = chunk.to_csv(header=first, index=False, lineterminator="\n")
                    out.write(text)
                    first = False
                    written_rows += len(chunk)
                    written_bytes += len(text.encode("utf-8"))
                    if (rows is not None and written_rows >= rows) or (
                        target_bytes is not None and rows is None and written_bytes >= target_bytes
                    ):
                        break
                else:
                    replica += 1
                    continue
                break
        part.replace(output)
        return written_rows, written_bytes, replica + 1
    finally:
        base.unlink(missing_ok=True)
        part.unlink(missing_ok=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--input", type=Path, default=datasets.GEOLIFE_SORTED_FULL, help="sorted GeoLife CSV (default: %(default)s)")
    parser.add_argument("--output", type=Path, default=datasets.DATA_DIR / OUTPUT_NAME, help="default: %(default)s")
    parser.add_argument("--target-gb", type=float, default=30.0, help="target file size in GiB (default 30)")
    parser.add_argument("--rows", type=int, default=None, help="stop at exactly this many rows instead of a size target (tests)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing output")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not args.input.exists():
        print(
            f"ERROR: input {args.input} not found. It is derived GeoLife data; create it with\n"
            "  scripts/fetch_data.sh --full",
            file=sys.stderr,
        )
        return 1
    if args.output.exists() and not args.force:
        print(f"{args.output} already exists; use --force to rebuild it.", file=sys.stderr)
        return 0
    target = None if args.rows is not None else int(args.target_gb * GIB)
    rows, size, replicas = build(args.input, args.output, target_bytes=target, rows=args.rows)
    print(f"wrote {args.output}: {rows:,} rows, {size / GIB:.2f} GiB, {replicas} replica(s) (synthetic scale-up of GeoLife)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
