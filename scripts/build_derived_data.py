#!/usr/bin/env python3
"""Build every derived benchmark input from the verified raw downloads.

Inputs live in ``<data>/raw/`` (see ``scripts/fetch_data.sh`` and
``scripts/data_manifest.json``); outputs are the files the harnesses read
from ``<data>/``. Nothing is committed: every file is regenerated here.

    python scripts/build_derived_data.py --tier quick            # Brightkite only
    python scripts/build_derived_data.py --tier full             # + GeoLife, user tiers, MoveTK inputs
    python scripts/build_derived_data.py --list                  # show steps and their outputs
    python scripts/build_derived_data.py --only brightkite_unsorted_4M --verify

The size/user tiers reuse the ``prepare_data.py`` modules of the suites that
own them. The pieces that previously had no generator are implemented here:

* ``brightkite_unsorted_4M.csv`` / ``geolife_unsorted_full.csv``: the sorted file's
  rows in the order of ``df.sample(frac=1.0, random_state=42)`` (same rows,
  different order; METHODOLOGY.md section 2). Done on raw CSV lines so every
  field stays byte-identical.
* ``geolife_{4M,full}_locid.csv``: the sorted GeoLife rows (first 4M / all) plus
  ``location_id = "<round(lat, 3)>_<round(lon, 3)>"`` (the rule of
  ``benchmarks/preprocessing/run_table_benchmarks.py``'s ``LOCATION_ID_PRECISION``).

Memory: ``shuffle_csv_rows`` holds the whole CSV in RAM plus ~3 index arrays (about 3x the file size;
roughly 6 GB for GeoLife full, 25M lines / ~1.9 GB). Building ``geolife_sorted_*`` parses every PLT file
into one frame (several GB). ``--verify`` and ``add_location_id_csv`` stream in chunks (low memory).

Steps are idempotent: a step whose outputs all exist is skipped, and existing
files are never overwritten. Outputs are written to a scratch directory and
moved into place, so an interrupted run never leaves a half-written file.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

REPO_ROOT = Path(__file__).resolve().parents[1]
SHUFFLE_SEED = 42  # the "Indexed" ordering: df.sample(frac=1.0, random_state=42)
LOCATION_ID_PRECISION = 3  # == LOCATION_ID_PRECISION in benchmarks/preprocessing/run_table_benchmarks.py
LOCID_4M_ROWS = 4_000_000


def _preparse_data_dir(argv: list[str]) -> None:
    """``--data-dir`` must reach ``benchmarks._common.datasets`` (env-driven) before it is imported."""
    for i, arg in enumerate(argv):
        if arg == "--data-dir" and i + 1 < len(argv):
            os.environ["FASTMOB_BENCH_DATA"] = str(Path(argv[i + 1]).expanduser().resolve())
        elif arg.startswith("--data-dir="):
            os.environ["FASTMOB_BENCH_DATA"] = str(Path(arg.split("=", 1)[1]).expanduser().resolve())


if __name__ == "__main__":
    _preparse_data_dir(sys.argv[1:])
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402


def load_script(relative_path: str):
    """Import a ``prepare_data.py`` by repo-relative path (the suite directories are not packages)."""
    path = REPO_ROOT / relative_path
    spec = importlib.util.spec_from_file_location("_prep_" + relative_path.replace("/", "_").removesuffix(".py"), path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


# --------------------------------------------------------------------------- generic file builders


def shuffle_csv_rows(src: Path, dst: Path, seed: int = SHUFFLE_SEED, chunk_rows: int = 1_000_000) -> int:
    """Write ``src`` with its data rows permuted exactly as ``df.sample(frac=1.0, random_state=seed)`` would.

    Operates on raw lines (no parsing), so every field is byte-identical to the
    sorted file. Returns the number of data rows. Rows must not contain embedded newlines.
    """
    import numpy as np
    import pandas as pd

    data = Path(src).read_bytes()
    if not data.endswith(b"\n"):
        data += b"\n"
    newlines = np.flatnonzero(np.frombuffer(data, dtype=np.uint8) == 10)
    ends = newlines + 1
    starts = np.concatenate(([0], ends[:-1]))
    header_end = int(ends[0])
    starts, ends = starts[1:], ends[1:]
    n = len(starts)
    # DataFrame.sample draws choice(n, size=n, replace=False); a RangeIndex Series gives the same permutation.
    perm = pd.Series(np.arange(n)).sample(frac=1.0, random_state=seed).to_numpy()
    view = memoryview(data)
    with open(dst, "wb") as out:
        out.write(view[:header_end])
        for lo in range(0, n, chunk_rows):
            idx = perm[lo : lo + chunk_rows]
            out.write(b"".join([view[s:e] for s, e in zip(starts[idx].tolist(), ends[idx].tolist())]))
    return n


def add_location_id_csv(
    src: Path,
    dst: Path,
    *,
    nrows: int | None = None,
    precision: int = LOCATION_ID_PRECISION,
    chunksize: int = 2_000_000,
) -> int:
    """Copy (the first ``nrows`` rows of) ``src`` adding ``location_id = "<lat rounded>_<lon rounded>"``.

    Same rule as ``add_synthetic_location_id_pandas`` in the preprocessing runner. All original
    fields stay as text (so zero-padded GeoLife user ids survive). Returns rows written.
    """
    import pandas as pd

    total = 0
    first = True
    for chunk in pd.read_csv(src, dtype=str, keep_default_na=False, chunksize=chunksize, nrows=nrows):
        lat = pd.to_numeric(chunk["latitude"]).round(precision).astype(str)
        lon = pd.to_numeric(chunk["longitude"]).round(precision).astype(str)
        chunk["location_id"] = lat + "_" + lon
        chunk.to_csv(dst, mode="w" if first else "a", header=first, index=False)
        first = False
        total += len(chunk)
    return total


def _fingerprint(path: Path, group_col: str, chunksize: int = 2_000_000) -> dict:
    """Order-independent row fingerprint plus user-run count, streamed in chunks."""
    import numpy as np
    import pandas as pd

    total = rows = runs = 0
    previous = None
    users: set[str] = set()
    columns = None
    for chunk in pd.read_csv(path, dtype=str, keep_default_na=False, chunksize=chunksize):
        columns = list(chunk.columns)
        total = (total + int(pd.util.hash_pandas_object(chunk, index=False).to_numpy().sum(dtype=np.uint64))) % 2**64
        rows += len(chunk)
        col = chunk[group_col]
        runs += int((col != col.shift()).sum()) - (1 if previous is not None and col.iloc[0] == previous else 0)
        previous = col.iloc[-1]
        users.update(col.unique())
    return {"columns": columns, "rows": rows, "hash": total, "runs": runs, "users": len(users)}


def verify_sorted_unsorted_pair(sorted_csv: Path, unsorted_csv: Path, group_col: str = "user") -> None:
    """Assert identical row multiset (streamed hash, low memory) and that the unsorted file is not grouped by ``group_col``."""
    a, b = _fingerprint(sorted_csv, group_col), _fingerprint(unsorted_csv, group_col)
    if a["columns"] != b["columns"]:
        raise AssertionError("sorted and unsorted files have different headers")
    if (a["rows"], a["hash"]) != (b["rows"], b["hash"]):
        raise AssertionError(f"{unsorted_csv} does not contain the same row multiset as {sorted_csv}")
    if b["runs"] <= b["users"]:
        raise AssertionError(f"{unsorted_csv} is grouped by {group_col}; it is not a genuinely unsorted file")
    print(f"verified: {unsorted_csv.name} has the same {a['rows']:,} rows as {sorted_csv.name} but is not grouped by {group_col}")


def ensure_geolife_extracted(zip_path: Path, raw_dir: Path) -> Path:
    """Extract the GeoLife zip once; returns the directory holding ``000/``, ``001/``, ...

    ``GEOLIFE_RAW_DIR`` may name the extracted root or its ``Data`` directory (or any other
    empty target); the archive's ``Data`` directory ends up there.
    """
    target = datasets.geolife_data_dir(datasets.GEOLIFE_RAW_DIR)
    if (target / "000" / "Trajectory").is_dir():
        return target
    if not zip_path.is_file():
        raise SystemExit(f"GeoLife archive {zip_path} not found; run scripts/fetch_data.sh --full first")
    if target.exists() and any(target.iterdir()):
        raise SystemExit(f"{target} exists, is not empty and has no 000/Trajectory; remove it and re-run")
    scratch = raw_dir / ".geolife_extract_tmp"
    shutil.rmtree(scratch, ignore_errors=True)
    scratch.mkdir(parents=True)
    print(f"Extracting {zip_path} ...")
    with zipfile.ZipFile(zip_path) as archive:
        archive.extractall(scratch)  # stdlib sanitises absolute and '..' member names
    extracted = scratch / "Geolife Trajectories 1.3"
    if not (extracted / "Data" / "000" / "Trajectory").is_dir():
        raise SystemExit(f"unexpected GeoLife archive layout under {scratch}")
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        target.rmdir()
    (extracted / "Data").rename(target)
    shutil.rmtree(scratch, ignore_errors=True)
    return target


# --------------------------------------------------------------------------- steps


@dataclass
class Step:
    name: str
    tier: str
    outputs: Callable[[Path], list[Path]]
    run: Callable[[Path, Path], None]  # (scratch_dir, data_dir)
    needs: Callable[[], list[Path]]
    optional: bool = False  # only runs when explicitly requested/available (manual downloads)


def _bk_sorted_outputs(d: Path) -> list[Path]:
    return [d / f"brightkite_sorted_{label}.csv" for _, label in load_script("benchmarks/jump_lengths/prepare_data.py").SIZES]


def _run_bk_sorted(scratch: Path, data_dir: Path) -> None:
    mod = load_script("benchmarks/jump_lengths/prepare_data.py")
    mod.write_size_tiers(mod.load_sorted_brightkite(datasets.BRIGHTKITE_RAW), scratch)


def _run_bk_unsorted(scratch: Path, data_dir: Path) -> None:
    n = shuffle_csv_rows(data_dir / "brightkite_sorted_4M.csv", scratch / "brightkite_unsorted_4M.csv")
    print(f"Wrote brightkite_unsorted_4M.csv ({n:,} rows, seed {SHUFFLE_SEED})")


def _bk_users_outputs(d: Path) -> list[Path]:
    return [d / f"brightkite_users_{label}.csv" for _, label in load_script("benchmarks/next_location/prepare_data.py").TIERS]


def _run_bk_users(scratch: Path, data_dir: Path) -> None:
    mod = load_script("benchmarks/next_location/prepare_data.py")
    mod.write_user_tiers(mod.load_sorted_brightkite(datasets.BRIGHTKITE_RAW), scratch)


def _gl_sorted_outputs(d: Path) -> list[Path]:
    return [d / f"geolife_sorted_{label}.csv" for _, label in load_script("benchmarks/trajectory_hierarchy/prepare_data.py").TIERS]


def _run_gl_sorted(scratch: Path, data_dir: Path) -> None:
    source = ensure_geolife_extracted(datasets.GEOLIFE_RAW_ZIP, datasets.RAW_DIR)
    load_script("benchmarks/trajectory_hierarchy/prepare_data.py").write_user_tiers(source, scratch)


def _run_gl_unsorted(scratch: Path, data_dir: Path) -> None:
    n = shuffle_csv_rows(data_dir / "geolife_sorted_full.csv", scratch / "geolife_unsorted_full.csv")
    print(f"Wrote geolife_unsorted_full.csv ({n:,} rows, seed {SHUFFLE_SEED})")


def _run_gl_locid(scratch: Path, data_dir: Path) -> None:
    src = data_dir / "geolife_sorted_full.csv"
    n = add_location_id_csv(src, scratch / "geolife_4M_locid.csv", nrows=LOCID_4M_ROWS)
    print(f"Wrote geolife_4M_locid.csv ({n:,} rows)")
    n = add_location_id_csv(src, scratch / "geolife_full_locid.csv")
    print(f"Wrote geolife_full_locid.csv ({n:,} rows)")


def _run_yjmob(scratch: Path, data_dir: Path) -> None:
    load_script("benchmarks/next_location/prepare_yjmob_data.py").main(
        ["--source", str(datasets.yjmob_path()), "--data-dir", str(scratch)]
    )


def _movetk_step(name: str, tier: str, files: list[str], script: str, argv: Callable[[Path], list[str]], needs: Callable[[], list[Path]]) -> Step:
    """MoveTK driver inputs live in ``benchmarks/<suite>/movetk_cpp/data`` (untracked), not ``<data>/``.

    The prepare script writes into the scratch directory like every other step; ``run_step`` then moves
    only the outputs that are missing, so an existing file is never rewritten.
    """
    suite_dir = REPO_ROOT / script.rsplit("/", 1)[0] / "data"

    def run(scratch: Path, data_dir: Path) -> None:
        load_script(script).main(argv(scratch))

    return Step(name, tier, lambda d: [suite_dir / f for f in files], run, needs)


def steps(yjmob: Path | None = None) -> list[Step]:
    data_dir = datasets.DATA_DIR
    sorted_gl = lambda: [data_dir / "geolife_sorted_full.csv"]  # noqa: E731
    out: list[Step] = [
        Step("brightkite_sorted", "quick", _bk_sorted_outputs, _run_bk_sorted, lambda: [datasets.BRIGHTKITE_RAW]),
        Step(
            "brightkite_unsorted_4M", "quick", lambda d: [d / "brightkite_unsorted_4M.csv"], _run_bk_unsorted,
            lambda: [data_dir / "brightkite_sorted_4M.csv"],
        ),
        _movetk_step(
            "movetk_outliers_brightkite", "quick", ["brightkite.csv"], "benchmarks/outliers/movetk_cpp/prepare_data.py",
            lambda scratch: ["--only", "brightkite", "--brightkite-source", str(data_dir / "brightkite_sorted_4M.csv"), "--out-dir", str(scratch)],
            lambda: [data_dir / "brightkite_sorted_4M.csv"],
        ),
        Step("brightkite_users", "full", _bk_users_outputs, _run_bk_users, lambda: [datasets.BRIGHTKITE_RAW]),
        Step(
            "geolife_sorted", "full", _gl_sorted_outputs, _run_gl_sorted,
            lambda: [] if (datasets.geolife_data_dir(datasets.GEOLIFE_RAW_DIR) / "000" / "Trajectory").is_dir() else [datasets.GEOLIFE_RAW_ZIP],
        ),
        Step(
            "geolife_unsorted_full", "full", lambda d: [d / "geolife_unsorted_full.csv"], _run_gl_unsorted, sorted_gl
        ),
        Step(
            "geolife_locid", "full", lambda d: [d / "geolife_4M_locid.csv", d / "geolife_full_locid.csv"], _run_gl_locid, sorted_gl
        ),
        _movetk_step(
            "movetk_outliers_geolife", "full", ["geolife_4M.csv"], "benchmarks/outliers/movetk_cpp/prepare_data.py",
            lambda scratch: ["--only", "geolife", "--geolife-source", str(data_dir / "geolife_sorted_full.csv"), "--out-dir", str(scratch)], sorted_gl,
        ),
        _movetk_step(
            "movetk_simplify", "full", ["geolife_4M.csv"], "benchmarks/simplify/movetk_cpp/prepare_data.py",
            lambda scratch: ["--source", str(data_dir / "geolife_sorted_full.csv"), "--out", str(scratch / "geolife_4M.csv")], sorted_gl,
        ),
        _movetk_step(
            "movetk_preprocessing", "full", ["trajectory_a.csv", "trajectory_b.csv"],
            "benchmarks/preprocessing/movetk_cpp/prepare_data.py",
            lambda scratch: ["--source", str(data_dir / "geolife_sorted_full.csv"), "--out-dir", str(scratch)], sorted_gl,
        ),
    ]
    if yjmob is not None or datasets.yjmob_path().is_file():
        out.append(
            Step(
                "yjmob_tiers", "full",
                lambda d: [d / f"brightkite_users_{label}.csv" for _, label in load_script("benchmarks/next_location/prepare_yjmob_data.py").SIZES],
                _run_yjmob, lambda: [datasets.yjmob_path()], optional=True,
            )
        )
    return out


def run_step(step: Step, data_dir: Path) -> str:
    outputs = step.outputs(data_dir)
    missing = [p for p in outputs if not p.exists()]
    if not missing:
        print(f"[skip] {step.name}: all {len(outputs)} output(s) exist")
        return "skipped"
    absent = [p for p in step.needs() if not p.exists()]
    if absent:
        raise SystemExit(f"[fail] {step.name}: missing input(s): {', '.join(map(str, absent))}")
    print(f"[build] {step.name}: {len(missing)} of {len(outputs)} output(s) missing")
    scratch = data_dir / ".build_tmp" / step.name
    shutil.rmtree(scratch, ignore_errors=True)
    scratch.mkdir(parents=True)
    try:
        step.run(scratch, data_dir)
        for target in missing:
            produced = scratch / target.name
            if produced.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                # <data>/ can be on another filesystem than the repository: copy beside the target, then rename.
                partial = target.with_name(target.name + ".part")
                shutil.move(produced, partial)
                os.replace(partial, target)
            else:
                raise SystemExit(f"[fail] {step.name}: expected output {target} was not produced")
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        try:
            (data_dir / ".build_tmp").rmdir()
        except OSError:
            pass
    return "built"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data-dir", type=Path, default=datasets.DATA_DIR, help="data directory (default: FASTMOB_BENCH_DATA or <repo>/data)")
    parser.add_argument("--tier", choices=datasets.TIERS, default="quick", help="quick = Brightkite only; full adds GeoLife, user tiers, MoveTK inputs")
    parser.add_argument("--only", nargs="+", metavar="STEP", help="run just these steps (see --list)")
    parser.add_argument("--yjmob", type=Path, help="YJMOB100K WGS84 parquet; copied to <data>/raw/ and tiered")
    parser.add_argument("--verify", action="store_true", help="after building, check each sorted/unsorted pair (slow on GeoLife)")
    parser.add_argument("--list", action="store_true", help="print steps and outputs, then exit")
    args = parser.parse_args(argv)

    data_dir = Path(args.data_dir).resolve()
    if data_dir != datasets.DATA_DIR.resolve():
        raise SystemExit("--data-dir must be set on the command line of this process (it configures benchmarks._common.datasets)")
    allowed = datasets.TIERS[: datasets.TIERS.index(args.tier) + 1]
    selected = [s for s in steps(args.yjmob) if (s.name in args.only if args.only else s.tier in allowed)]
    if args.only:
        unknown = set(args.only) - {s.name for s in selected}
        if unknown:
            raise SystemExit(f"unknown step(s): {', '.join(sorted(unknown))}")
    if args.list:
        for s in selected:
            print(f"{s.name:28s} [{s.tier}]  " + ", ".join(p.name for p in s.outputs(data_dir)))
        return 0

    data_dir.mkdir(parents=True, exist_ok=True)
    if args.yjmob is not None and args.tier == "quick" and not args.only:
        print("note: --yjmob with --quick only registers the parquet under data/raw/; the brightkite_users_yjmob* "
              "tiers are built by --tier full (or --only yjmob_tiers); no YJMob file is built now")
    if args.yjmob is not None:
        target = datasets.yjmob_path()
        if not args.yjmob.is_file():
            raise SystemExit(f"--yjmob {args.yjmob} does not exist")
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(args.yjmob, target)

    for step in selected:
        run_step(step, data_dir)

    if args.verify:
        pairs = [("brightkite_sorted_4M.csv", "brightkite_unsorted_4M.csv"), ("geolife_sorted_full.csv", "geolife_unsorted_full.csv")]
        for a, b in pairs:
            if (data_dir / a).exists() and (data_dir / b).exists():
                verify_sorted_unsorted_pair(data_dir / a, data_dir / b)
    return 0


if __name__ == "__main__":
    sys.exit(main())
