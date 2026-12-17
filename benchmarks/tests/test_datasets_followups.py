"""Follow-up tests for the data tooling: YJMob path, GeoLife override styles, MoveTK scratch/skip rules, fixtures."""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import datasets  # noqa: E402
from tests import synthetic  # noqa: E402

BUILD_SCRIPT = REPO_ROOT / "scripts" / "build_derived_data.py"


def _load_build_module():
    spec = importlib.util.spec_from_file_location("build_derived_data_followups", BUILD_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


build = _load_build_module()


def _run_build(data_dir: Path, *args: str, extra_env: dict[str, str] | None = None):
    env = {
        **os.environ,
        "FASTMOB_BENCH_DATA": str(data_dir),
        "GEOLIFE_RAW_DIR": str(data_dir / "raw" / "Geolife Trajectories 1.3" / "Data"),
        "BRIGHTKITE_DATA": str(data_dir / "raw" / datasets.BRIGHTKITE_RAW.name),
        "FASTMOB_YJMOB_DATA_PATH": "",
        "YJMOB_DATA": "",
        **(extra_env or {}),
    }
    result = subprocess.run(
        [sys.executable, str(BUILD_SCRIPT), "--data-dir", str(data_dir), *args],
        capture_output=True, text=True, env=env, cwd=REPO_ROOT,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout


def _zip_geolife(tmp_path: Path, data_dir: Path, n_users: int) -> None:
    synthetic.write_geolife_plt_tree(tmp_path / "stage" / "Geolife Trajectories 1.3" / "Data", n_users=n_users)
    zip_path = data_dir / "raw" / "Geolife Trajectories 1.3.zip"
    zip_path.parent.mkdir(parents=True)
    with zipfile.ZipFile(zip_path, "w") as archive:
        for path in sorted((tmp_path / "stage").rglob("*")):
            archive.write(path, path.relative_to(tmp_path / "stage").as_posix())


def test_synthetic_fixtures_are_usable_from_benchmarks_tests(synthetic_data_dir):
    """The root conftest.py exposes tests/synthetic_fixtures.py to benchmarks/tests/."""
    assert (synthetic_data_dir / "brightkite_unsorted_4M.csv").is_file()
    for name in ("geolife_sorted_n5.csv", "geolife_sorted_n60.csv", "brightkite_users_n500.csv", "brightkite_users_full.csv"):
        assert (synthetic_data_dir / name).is_file(), name
    assert (synthetic_data_dir / datasets.yjmob_path().name).is_file()


def test_yjmob_path_resolution(monkeypatch, tmp_path):
    for var in datasets.YJMOB_ENV_VARS:
        monkeypatch.delenv(var, raising=False)
    assert datasets.yjmob_path() == datasets.RAW_DIR / "yjmob_wgs84_simple.parquet"
    monkeypatch.setenv("YJMOB_DATA", str(tmp_path / "alias.parquet"))
    assert datasets.yjmob_path() == tmp_path / "alias.parquet"
    monkeypatch.setenv("FASTMOB_YJMOB_DATA_PATH", str(tmp_path / "primary.parquet"))
    assert datasets.yjmob_path() == tmp_path / "primary.parquet"  # FASTMOB_YJMOB_DATA_PATH wins


def test_manifest_states_manual_steps_plainly():
    yj = datasets.source("yjmob100k")
    assert yj["manual"] and "MANUAL download" in yj["instructions"] and "scripts/convert_yjmob.py" in yj["instructions"]
    osm = datasets.source("osm_beijing")
    assert osm["manual"] and "No code reads" in osm["instructions"] and "bbox_{tier}.osm.pbf" in osm["instructions"]
    assert "re-verified only the size" in datasets.source("geolife")["checksum_provenance"]


def test_geolife_data_dir_accepts_root_or_data(tmp_path):
    root = tmp_path / "Geolife Trajectories 1.3"
    synthetic.write_geolife_plt_tree(root / "Data", n_users=1)
    assert datasets.geolife_data_dir(root) == root / "Data"
    assert datasets.geolife_data_dir(root / "Data") == root / "Data"


def test_geolife_extraction_with_non_data_override(tmp_path):
    """GEOLIFE_RAW_DIR need not end in /Data."""
    data_dir = tmp_path / "data"
    _zip_geolife(tmp_path, data_dir, n_users=2)
    custom = tmp_path / "my_geolife"
    _run_build(data_dir, "--only", "geolife_sorted", extra_env={"GEOLIFE_RAW_DIR": str(custom)})
    assert (custom / "000" / "Trajectory").is_dir()
    assert len(pd.read_csv(data_dir / "geolife_sorted_full.csv")) == 2 * 2 * 20


def test_movetk_step_uses_scratch_and_never_rewrites_existing_outputs(tmp_path):
    """Per-output skip: with trajectory_a.csv present and _b missing, only _b is moved into place."""
    out_dir = tmp_path / "pre_data"
    out_dir.mkdir()
    existing = out_dir / "trajectory_a.csv"
    existing.write_text("sentinel\n")
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    synthetic.geolife_like(n_users=4, rows_per_user=3500).to_csv(data_dir / "geolife_sorted_full.csv", index=False)

    step = next(s for s in build.steps() if s.name == "movetk_preprocessing")
    seen = {}

    def run(scratch, data):
        seen["scratch"] = scratch
        step_argv = ["--source", str(data_dir / "geolife_sorted_full.csv"), "--out-dir", str(scratch)]
        build.load_script("benchmarks/preprocessing/movetk_cpp/prepare_data.py").main(step_argv)

    step.outputs = lambda d: [out_dir / "trajectory_a.csv", out_dir / "trajectory_b.csv"]
    step.run, step.needs = run, lambda: []
    assert build.run_step(step, data_dir) == "built"
    assert existing.read_text() == "sentinel\n"
    assert (out_dir / "trajectory_b.csv").is_file()
    assert not seen["scratch"].exists()


def test_yjmob_with_quick_prints_explicit_note(tmp_path):
    data_dir = tmp_path / "data"
    parquet = tmp_path / "yj.parquet"
    synthetic.yjmob_like().to_parquet(parquet, index=False)
    synthetic.write_brightkite_raw_gz(data_dir / "raw" / datasets.BRIGHTKITE_RAW.name)
    out = _run_build(data_dir, "--tier", "quick", "--only", "brightkite_sorted", "--yjmob", str(parquet))
    assert "note: --yjmob with --quick" not in out  # an explicit --only selection is the user's choice
    out = _run_build(data_dir, "--tier", "quick", "--yjmob", str(parquet))
    assert "note: --yjmob with --quick" in out and "no YJMob file is built now" in out
    assert (data_dir / "raw" / "yjmob_wgs84_simple.parquet").is_file()
    assert not list(data_dir.glob("brightkite_users_yjmob*"))


def test_verify_streams_and_detects_a_modified_row(tmp_path):
    sorted_csv, unsorted_csv = tmp_path / "a_sorted_full.csv", tmp_path / "a_unsorted_full.csv"
    df = synthetic.geolife_like()
    df.to_csv(sorted_csv, index=False)
    synthetic.shuffled(df).to_csv(unsorted_csv, index=False)
    build.verify_sorted_unsorted_pair(sorted_csv, unsorted_csv)
    tampered = synthetic.shuffled(df)
    tampered.loc[3, "latitude"] += 1e-6
    tampered.to_csv(unsorted_csv, index=False)
    try:
        build.verify_sorted_unsorted_pair(sorted_csv, unsorted_csv)
    except AssertionError as error:
        assert "same row multiset" in str(error)
    else:
        raise AssertionError("tampered file was accepted")
