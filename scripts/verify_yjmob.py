#!/usr/bin/env python3
"""Check a YJMob100K WGS84 parquet against the reference recorded in scripts/data_manifest.json.

A file passes on its own SHA-256, or on its content digest: a re-conversion has the same rows but
different parquet bytes. Coordinates are compared to 6 decimals (about 0.1 m).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

MANIFEST = Path(__file__).resolve().parent / "data_manifest.json"


def file_sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def content_sha256(path: Path) -> str:
    import numpy as np
    import pyarrow.parquet as pq

    digests = {name: hashlib.sha256() for name in ("uid", "timestamp", "lat", "lon")}
    for batch in pq.ParquetFile(path).iter_batches(batch_size=1_000_000, columns=list(digests)):
        for name, digest in digests.items():
            values = batch.column(name).to_numpy(zero_copy_only=False)
            if name == "timestamp":
                values = values.astype("datetime64[us]").astype("<i8")
            elif name == "uid":
                values = values.astype("<i8")
            else:
                values = np.rint(values * 1e6).astype("<i8")
            digest.update(values.tobytes())
    return hashlib.sha256(b"".join(digest.digest() for digest in digests.values())).hexdigest()


def verify(path: Path, manifest: Path = MANIFEST) -> str:
    """Return how ``path`` matched ("file" or "content"), or raise ValueError."""
    entry = next(row for row in json.loads(manifest.read_text(encoding="utf-8"))["sources"] if row["name"] == "yjmob100k")
    if file_sha256(path) == entry["sha256"]:
        return "file"
    if content_sha256(path) == entry["content_sha256"]:
        return "content"
    raise ValueError(f"{path} is not the reference YJMob100K conversion (see scripts/convert_yjmob.py)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args(argv)
    try:
        print(f"[ok] yjmob100k: {args.path} verified ({verify(args.path)} digest)")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
