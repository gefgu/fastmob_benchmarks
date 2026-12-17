"""Tests for the data manifest helpers (benchmarks/_common/datasets.py) and scripts/build_derived_data.py.

Everything runs on synthetic data from tests/synthetic.py; nothing reads or writes the real ``data/`` directory.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd
import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402
from tests import synthetic  # noqa: E402

BUILD_SCRIPT = REPO_ROOT / "scripts" / "build_derived_data.py"


def _load_build_module():
    spec = importlib.util.spec_from_file_location("build_derived_data_under_test", BUILD_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses resolve their module through sys.modules
    spec.loader.exec_module(module)
    return module


build = _load_build_module()


def _run_build(data_dir: Path, *args: str, extra_env: dict[str, str] | None = None) -> str:
    env = {
        **os.environ,
        "FASTMOB_BENCH_DATA": str(data_dir),
        "GEOLIFE_RAW_DIR": str(data_dir / "raw" / "Geolife Trajectories 1.3" / "Data"),
        "BRIGHTKITE_DATA": str(data_dir / "raw" / datasets.BRIGHTKITE_RAW.name),
        **(extra_env or {}),
    }
    result = subprocess.run(
        [sys.executable, str(BUILD_SCRIPT), "--data-dir", str(data_dir), *args],
        capture_output=True, text=True, env=env, cwd=REPO_ROOT,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout


# --------------------------------------------------------------------------- manifest


def test_manifest_sources_are_complete():
    entries = datasets.sources()
    names = {e["name"] for e in entries}
    assert {"brightkite", "geolife", "yjmob100k", "osm_beijing", "overture_maps"} <= names
    for entry in entries:
        assert entry["url"].startswith("https://")
        assert entry["license_note"]
        assert "retrieved" in entry
        if entry.get("manual"):
            assert entry["instructions"]
            # A manual entry carries a checksum only when its provenance is stated.
            assert ("sha256" not in entry) or entry["checksum_provenance"]
        else:
            assert re.fullmatch(r"[0-9a-f]{64}", entry["sha256"])
            assert entry["size_bytes"] > 0
            assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry["retrieved"])


def test_manifest_urls_match_known_official_sources():
    assert datasets.source("brightkite")["url"] == "https://snap.stanford.edu/data/loc-brightkite_totalCheckins.txt.gz"
    assert "download.microsoft.com" in datasets.source("geolife")["url"]
    assert datasets.source("brightkite")["filename"] == datasets.BRIGHTKITE_RAW.name


def test_expected_files_tiers(tmp_path):
    quick = {p.name for p in datasets.expected_files("quick", data_dir=tmp_path)}
    full = {p.name for p in datasets.expected_files("full", data_dir=tmp_path)}
    assert quick < full
    assert {"brightkite_sorted_1k.csv", "brightkite_sorted_4M.csv", "brightkite_unsorted_4M.csv"} <= quick
    assert not any("geolife" in n for n in quick)
    assert {"geolife_sorted_full.csv", "geolife_unsorted_full.csv", "geolife_4M_locid.csv", "geolife_full_locid.csv"} <= full
    assert "brightkite_users_n500.csv" in full
    assert not any("yjmob" in n for n in full)  # optional (manual download), excluded by default
    assert all(p.parent == tmp_path for p in datasets.expected_files("full", data_dir=tmp_path))
    with pytest.raises(ValueError):
        datasets.expected_files("huge")


def test_expected_repo_files_are_the_movetk_inputs():
    names = {p.relative_to(REPO_ROOT).as_posix() for p in datasets.expected_repo_files("full")}
    assert "benchmarks/outliers/movetk_cpp/data/brightkite.csv" in names
    assert "benchmarks/simplify/movetk_cpp/data/geolife_4M.csv" in names
    assert "benchmarks/preprocessing/movetk_cpp/data/trajectory_a.csv" in names


def test_every_sorted_file_with_an_order_pair_has_its_unsorted_counterpart(tmp_path):
    expected = {p.name for p in datasets.expected_files("full", data_dir=tmp_path)}
    for sorted_name in ("brightkite_sorted_4M.csv", "geolife_sorted_full.csv"):
        assert datasets.unsorted_counterpart(Path(sorted_name)).name in expected


def test_verify_download_checks_sha256_and_requires_one(tmp_path):
    payload = tmp_path / "file.bin"
    payload.write_bytes(b"hello")
    good = hashlib.sha256(b"hello").hexdigest()
    manifest = {
        "sources": [
            {"name": "ok", "filename": "file.bin", "sha256": good},
            {"name": "bad", "filename": "file.bin", "sha256": "0" * 64},
            {"name": "nosum", "filename": "file.bin"},
        ]
    }
    manifest_path = tmp_path / "m.json"
    manifest_path.write_text(json.dumps(manifest))
    assert datasets.verify_download("ok", payload, path=manifest_path) == good
    with pytest.raises(ValueError, match="mismatch"):
        datasets.verify_download("bad", payload, path=manifest_path)
    with pytest.raises(ValueError, match="no sha256"):
        datasets.verify_download("nosum", payload, path=manifest_path)
    with pytest.raises(KeyError):
        datasets.source("nope", path=manifest_path)


def test_existing_public_api_still_works(tmp_path):
    sorted_csv = tmp_path / "x_sorted_full.csv"
    sorted_csv.write_text("a\n1\n")
    (tmp_path / "x_unsorted_full.csv").write_text("a\n1\n")
    assert datasets.unsorted_counterpart(sorted_csv).name == "x_unsorted_full.csv"
    assert datasets.path_for_order(sorted_csv, "raw").name == "x_unsorted_full.csv"
    assert datasets.path_for_order(tmp_path / "x_unsorted_full.csv", "sorted") == sorted_csv
    assert datasets.sha256_of(sorted_csv) == hashlib.sha256(b"a\n1\n").hexdigest()


# --------------------------------------------------------------------------- derived-data builders


def test_shuffle_matches_dataframe_sample_and_is_not_grouped(tmp_path):
    sorted_df = synthetic.brightkite_like()
    src, dst = tmp_path / "brightkite_sorted_4M.csv", tmp_path / "brightkite_unsorted_4M.csv"
    sorted_df.to_csv(src, index=False)
    assert build.shuffle_csv_rows(src, dst) == len(sorted_df)

    expected = sorted_df.sample(frac=1.0, random_state=42).reset_index(drop=True)
    got = pd.read_csv(dst)
    pd.testing.assert_frame_equal(got, expected)  # identical rows in identical order

    build.verify_sorted_unsorted_pair(src, dst)  # same multiset, not grouped by user
    assert not got["user"].is_monotonic_increasing


def test_shuffle_is_byte_exact_on_fields(tmp_path):
    geolife = synthetic.geolife_like()
    src, dst = tmp_path / "geolife_sorted_full.csv", tmp_path / "geolife_unsorted_full.csv"
    geolife.to_csv(src, index=False)
    build.shuffle_csv_rows(src, dst)
    assert sorted(src.read_bytes().splitlines()[1:]) == sorted(dst.read_bytes().splitlines()[1:])
    assert src.read_bytes().splitlines()[0] == dst.read_bytes().splitlines()[0]
    users = pd.read_csv(dst, dtype=str)["user"]
    assert set(users) == {f"{i:03d}" for i in range(6)}  # zero padding preserved


def test_verify_pair_rejects_a_sorted_file_posing_as_unsorted(tmp_path):
    src, fake = tmp_path / "a_sorted_full.csv", tmp_path / "a_unsorted_full.csv"
    synthetic.geolife_like().to_csv(src, index=False)
    src.rename(fake)
    synthetic.geolife_like().to_csv(src, index=False)
    with pytest.raises(AssertionError, match="not a genuinely unsorted"):
        build.verify_sorted_unsorted_pair(src, fake)


def test_locid_rule_matches_preprocessing_runner(tmp_path):
    runner = (REPO_ROOT / "benchmarks" / "preprocessing" / "run_table_benchmarks.py").read_text(encoding="utf-8")
    precision = int(re.search(r"^LOCATION_ID_PRECISION = (\d+)", runner, re.M).group(1))
    assert build.LOCATION_ID_PRECISION == precision

    geolife = synthetic.geolife_like()
    src, dst = tmp_path / "geolife_sorted_full.csv", tmp_path / "geolife_full_locid.csv"
    geolife.to_csv(src, index=False)
    assert build.add_location_id_csv(src, dst, chunksize=50) == len(geolife)  # chunked path
    got = pd.read_csv(dst, dtype={"user": str})
    expected = geolife.copy()
    expected["location_id"] = (  # exactly add_synthetic_location_id_pandas
        expected["latitude"].round(precision).astype(str) + "_" + expected["longitude"].round(precision).astype(str)
    )
    pd.testing.assert_frame_equal(got, expected)
    assert list(got.columns) == ["user", "check-in_time", "latitude", "longitude", "location_id"]

    head = tmp_path / "head.csv"
    assert build.add_location_id_csv(src, head, nrows=10) == 10


def test_brightkite_quick_build_end_to_end_and_idempotent(tmp_path):
    data_dir = tmp_path / "data"
    synthetic.write_brightkite_raw_gz(data_dir / "raw" / datasets.BRIGHTKITE_RAW.name)
    out = _run_build(data_dir, "--only", "brightkite_sorted", "brightkite_unsorted_4M", "--verify")
    assert "[build] brightkite_sorted" in out and "[build] brightkite_unsorted_4M" in out
    assert "verified: brightkite_unsorted_4M.csv" in out

    sorted_4m = pd.read_csv(data_dir / "brightkite_sorted_4M.csv")
    assert list(sorted_4m.columns) == synthetic.BRIGHTKITE_COLUMNS
    assert len(sorted_4m) == len(synthetic.brightkite_like())  # the blank-coordinate row was dropped
    assert sorted_4m["user"].is_monotonic_increasing
    for user, g in pd.read_csv(data_dir / "brightkite_sorted_4M.csv", dtype={"user": int}).groupby("user"):
        assert pd.to_datetime(g["check-in_time"]).is_monotonic_increasing
    for label in ("1k", "10k", "100k", "1M"):
        assert (data_dir / f"brightkite_sorted_{label}.csv").is_file()
    pd.testing.assert_frame_equal(sorted_4m, synthetic.brightkite_like())

    unsorted_4m = pd.read_csv(data_dir / "brightkite_unsorted_4M.csv")
    pd.testing.assert_frame_equal(unsorted_4m, synthetic.shuffled(sorted_4m))
    assert not (data_dir / ".build_tmp").exists()

    before = {p.name: p.stat().st_mtime_ns for p in data_dir.glob("*.csv")}
    again = _run_build(data_dir, "--only", "brightkite_sorted", "brightkite_unsorted_4M")
    assert again.count("[skip]") == 2 and "[build]" not in again
    assert before == {p.name: p.stat().st_mtime_ns for p in data_dir.glob("*.csv")}


def test_brightkite_build_fails_clearly_without_download(tmp_path):
    result = subprocess.run(
        [sys.executable, str(BUILD_SCRIPT), "--data-dir", str(tmp_path / "d"), "--only", "brightkite_sorted"],
        capture_output=True, text=True, cwd=REPO_ROOT,
        env={**os.environ, "FASTMOB_BENCH_DATA": str(tmp_path / "d"), "BRIGHTKITE_DATA": str(tmp_path / "d" / "raw" / "none.gz")},
    )
    assert result.returncode != 0
    assert "missing input" in (result.stdout + result.stderr)


def test_geolife_build_from_zip_end_to_end(tmp_path):
    """Zip -> extraction -> sorted tiers -> unsorted -> locid, on a tiny GeoLife-structured tree."""
    data_dir = tmp_path / "data"
    staging = synthetic.write_geolife_plt_tree(tmp_path / "stage" / "Geolife Trajectories 1.3" / "Data", n_users=4)
    zip_path = data_dir / "raw" / "Geolife Trajectories 1.3.zip"
    zip_path.parent.mkdir(parents=True)
    with zipfile.ZipFile(zip_path, "w") as archive:
        for path in sorted((tmp_path / "stage").rglob("*")):
            archive.write(path, path.relative_to(tmp_path / "stage").as_posix())
    assert staging.is_dir()

    out = _run_build(data_dir, "--only", "geolife_sorted", "geolife_unsorted_full", "geolife_locid", "--verify")
    assert "Extracting" in out
    assert (data_dir / "raw" / "Geolife Trajectories 1.3" / "Data" / "000" / "Trajectory").is_dir()

    full = pd.read_csv(data_dir / "geolife_sorted_full.csv", dtype={"user": str})
    assert list(full.columns) == synthetic.GEOLIFE_COLUMNS
    assert list(full["user"].unique()) == ["000", "001", "002", "003"]
    assert len(full) == 4 * 2 * 20
    # tiers are user prefixes of the full frame (n5 clamps to 4 users here)
    as_text = lambda name: pd.read_csv(data_dir / name, dtype=str)  # noqa: E731
    assert as_text("geolife_sorted_n5.csv").equals(as_text("geolife_sorted_full.csv"))
    assert len(as_text("geolife_sorted_n60.csv")) == len(full)
    keyed = full.assign(_k=pd.to_datetime(full["check-in_time"]))
    for _, g in keyed.groupby("user"):
        assert g["_k"].is_monotonic_increasing

    unsorted = pd.read_csv(data_dir / "geolife_unsorted_full.csv", dtype={"user": str})
    pd.testing.assert_frame_equal(unsorted, synthetic.shuffled(full))

    locid = pd.read_csv(data_dir / "geolife_full_locid.csv", dtype={"user": str})
    assert len(locid) == len(full) and locid["location_id"].str.match(r"^\d+\.\d+_\d+\.\d+$").all()
    pd.testing.assert_frame_equal(pd.read_csv(data_dir / "geolife_4M_locid.csv", dtype={"user": str}), locid)  # < 4M rows: same file


def test_movetk_prepare_scripts_generate_their_inputs(tmp_path):
    geolife = synthetic.geolife_like(n_users=4, rows_per_user=3500)
    source = tmp_path / "geolife_sorted_full.csv"
    geolife.to_csv(source, index=False)
    bk = tmp_path / "brightkite_sorted_4M.csv"
    synthetic.brightkite_like(n_users=40, max_rows=500).to_csv(bk, index=False)

    def run(script: str, *args: str) -> None:
        result = subprocess.run([sys.executable, str(REPO_ROOT / script), *args], capture_output=True, text=True, cwd=REPO_ROOT)
        assert result.returncode == 0, result.stdout + result.stderr

    run("benchmarks/outliers/movetk_cpp/prepare_data.py", "--geolife-source", str(source),
        "--brightkite-source", str(bk), "--out-dir", str(tmp_path / "outliers"))
    outliers = pd.read_csv(tmp_path / "outliers" / "geolife_4M.csv")
    assert list(outliers.columns) == ["uid", "row_index", "lat", "lon", "timestamp_s"] and len(outliers) == len(geolife)
    assert outliers["timestamp_s"].iloc[0] == int(pd.Timestamp(geolife["check-in_time"].iloc[0], tz="UTC").timestamp())
    slice_ = pd.read_csv(tmp_path / "outliers" / "brightkite.csv")
    assert list(slice_.columns) == ["uid", "row_index", "lat", "lon", "timestamp_s"]
    assert 0 < slice_["uid"].nunique() <= 8 and slice_.groupby("uid").size().max() <= 60
    assert (slice_.groupby("uid")["row_index"].first() == 0).all()

    run("benchmarks/simplify/movetk_cpp/prepare_data.py", "--source", str(source), "--out", str(tmp_path / "simplify" / "geolife_4M.csv"))
    simplify = pd.read_csv(tmp_path / "simplify" / "geolife_4M.csv")
    assert list(simplify.columns) == ["uid", "row_index", "x_km", "y_km"] and len(simplify) == len(geolife)

    run("benchmarks/preprocessing/movetk_cpp/prepare_data.py", "--source", str(source), "--out-dir", str(tmp_path / "pre"))
    for name in ("trajectory_a", "trajectory_b"):
        traj = pd.read_csv(tmp_path / "pre" / f"{name}.csv")
        assert list(traj.columns) == ["lat", "lon"] and 0 < len(traj) <= 3000
