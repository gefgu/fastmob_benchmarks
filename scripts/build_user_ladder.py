#!/usr/bin/env python3
"""Materialize seeded, complete-user Wave 1 inputs under a campaign root."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import random
import sys
import tempfile
from collections import Counter
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402
from benchmarks._common.output import atomic_write_json  # noqa: E402
from scripts.build_derived_data import shuffle_csv_rows  # noqa: E402


@dataclass(frozen=True)
class DatasetSpec:
    name: str
    sorted_file: str
    unsorted_file: str | None
    user_rungs: tuple[int, ...]
    auxiliary_rungs: tuple[tuple[str, int, int | None], ...]

    @property
    def full_rung(self) -> str:
        return f"{self.name[0]}{self.user_rungs[-1]}"


WAVE1_DATASETS = (
    DatasetSpec("geolife", "geolife_sorted_full.csv", "geolife_unsorted_full.csv", (5, 20, 60, 182),
                (("gsmoke", 50_000, 19_999), ("gprobe1M", 1_000_000, 200_000), ("gcheck10k", 10_000, 3_000))),
    DatasetSpec("brightkite", "brightkite_users_full.csv", None, (1412, 5649, 16947, 51406),
                (("bsmoke", 50_000, None), ("bprobe1M", 1_000_000, None), ("bcheck10k", 10_000, None))),
)


def _ids_sha(users: list[str]) -> str:
    return hashlib.sha256(json.dumps(users, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def _user_counts(path: Path) -> Counter[str]:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = csv.reader(stream)
        user_col = next(rows).index("user")
        return Counter(row[user_col] for row in rows)


def _auxiliary_users(permutation: list[str], counts: Counter[str], target: int, limit: int | None) -> list[str]:
    selected = []
    rows = 0
    for user in permutation:
        count = counts[user]
        if limit is not None and count > limit:
            continue
        selected.append(user)
        rows += count
        if rows >= target:
            return selected
    raise ValueError(f"only {rows} eligible rows for a ladder target of {target}")


def _write_sorted_subsets(source: Path, subsets: dict[str, list[str]], paths: dict[str, Path]) -> None:
    memberships: dict[str, list[str]] = {}
    for rung, users in subsets.items():
        for user in users:
            memberships.setdefault(user, []).append(rung)
    with source.open(newline="", encoding="utf-8") as stream, ExitStack() as stack:
        reader = csv.reader(stream)
        header = next(reader)
        user_col = header.index("user")
        writers = {
            rung: csv.writer(stack.enter_context(paths[rung].open("w", newline="", encoding="utf-8")), lineterminator="\n")
            for rung in subsets
        }
        for writer in writers.values():
            writer.writerow(header)
        for row in reader:
            for rung in memberships.get(row[user_col], ()):
                writers[rung].writerow(row)


def build_dataset(spec: DatasetSpec, data_dir: Path, stage: Path, destination: Path, seed: int) -> dict:
    source = data_dir / spec.sorted_file
    counts = _user_counts(source)
    if len(counts) != spec.user_rungs[-1]:
        raise ValueError(f"{source}: expected {spec.user_rungs[-1]} users, found {len(counts)}")
    permutation = sorted(counts)
    random.Random(f"{seed}:{spec.name}").shuffle(permutation)
    subsets = {f"{spec.name[0]}{n}": permutation[:n] for n in spec.user_rungs[:-1]}
    subsets.update({
        name: _auxiliary_users(permutation, counts, target, limit)
        for name, target, limit in spec.auxiliary_rungs
    })
    sorted_paths = {rung: stage / f"{spec.name}_{rung}_sorted.csv" for rung in subsets}
    _write_sorted_subsets(source, subsets, sorted_paths)
    subsets[spec.full_rung] = permutation
    sorted_paths[spec.full_rung] = source

    def file_entry(path: Path) -> dict:
        final_path = destination / path.name if path.parent == stage else path
        return {"path": os.path.relpath(final_path, destination), "sha256": datasets.file_sha256(path)}

    records = {}
    permutation_sha = _ids_sha(permutation)
    for rung, users in subsets.items():
        sorted_file = sorted_paths[rung]
        raw_file = stage / f"{spec.name}_{rung}_unsorted.csv"
        row_count = sum(counts[user] for user in users)
        if rung == spec.full_rung and spec.unsorted_file:
            raw_file = data_dir / spec.unsorted_file
        elif shuffle_csv_rows(sorted_file, raw_file, seed) != row_count:
            raise ValueError(f"{rung}: shuffle did not preserve the expected row count {row_count}")
        sorted_entry, raw_entry = file_entry(sorted_file), file_entry(raw_file)
        if row_count > 1 and sorted_entry["sha256"] == raw_entry["sha256"]:
            raise ValueError(f"{rung}: Indexed and Presorted inputs have identical bytes")
        records[rung] = {
            "seed": seed, "permutation_sha256": permutation_sha, "user_id_set_sha256": _ids_sha(sorted(users)),
            "users": len(users), "rows": row_count, "sorted": sorted_entry, "raw": raw_entry,
        }
    return {
        "rungs": records, "full_rung": spec.full_rung,
        "measured_rungs": [f"{spec.name[0]}{n}" for n in spec.user_rungs],
    }


def _relocate_sources(data: dict, manifest: Path, data_dir: Path, specs: tuple[DatasetSpec, ...]) -> None:
    """Repoint entries for the source files after a checkout or data directory moved.

    Only paths that no longer exist change; the recorded hashes are verified afterwards.
    """
    changed = False
    for spec in specs:
        for record in data["datasets"][spec.name]["rungs"].values():
            for order in ("sorted", "raw"):
                entry = record[order]
                name = Path(entry["path"]).name
                if name not in (spec.sorted_file, spec.unsorted_file) or (manifest.parent / entry["path"]).is_file():
                    continue
                entry["path"] = os.path.relpath(data_dir / name, manifest.parent)
                changed = True
    if changed:
        atomic_write_json(data, manifest)


def build_user_ladder(
    data_dir: Path, destination: Path, seed: int, specs: tuple[DatasetSpec, ...] = WAVE1_DATASETS,
) -> Path:
    data_dir = data_dir.resolve()
    destination = destination.resolve()
    if any(destination.is_relative_to(root) for root in (data_dir, (REPO_ROOT / "data").resolve())):
        raise ValueError(f"ladder destination must be outside the source data directory: {destination}")
    manifest = destination / "ladder.json"
    if destination.exists():
        data = datasets.read_ladder(manifest)
        if data["seed"] != seed or set(data["datasets"]) != {spec.name for spec in specs}:
            raise ValueError(f"{manifest} belongs to a different ladder plan")
        _relocate_sources(data, manifest, data_dir, specs)
        for spec in specs:
            entry = data["datasets"][spec.name]
            expected = {f"{spec.name[0]}{n}" for n in spec.user_rungs} | {rung for rung, _, _ in spec.auxiliary_rungs}
            full = datasets.resolve_ladder_input(manifest, spec.name, spec.full_rung, "sorted")
            if set(entry["rungs"]) != expected or full.path != (data_dir / spec.sorted_file).resolve():
                raise ValueError(f"{manifest} belongs to a different {spec.name} ladder")
            for rung in entry["rungs"]:
                for order in ("sorted", "raw"):
                    input_file = datasets.resolve_ladder_input(manifest, spec.name, rung, order)
                    if datasets.file_sha256(input_file.path) != input_file.sha256:
                        raise ValueError(f"ladder input changed: {input_file.path}")
        return manifest
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=f".{destination.name}-") as scratch:
        stage = Path(scratch)
        records = {spec.name: build_dataset(spec, data_dir, stage, destination, seed) for spec in specs}
        atomic_write_json({"schema_version": 1, "seed": seed, "datasets": records}, stage / manifest.name)
        stage.rename(destination)
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR)
    parser.add_argument("--root", type=Path, required=True, help="Campaign root containing ladder/")
    parser.add_argument("--seed", type=int, required=True, help="Seed from the frozen campaign plan")
    args = parser.parse_args(argv)
    print(build_user_ladder(args.data_dir, args.root / "ladder", args.seed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
