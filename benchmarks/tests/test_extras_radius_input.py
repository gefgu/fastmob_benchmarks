"""make_input.py for the radius_of_gyration_30gb extra, run on a tiny synthetic GeoLife-shaped file."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

pd = pytest.importorskip("pandas")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "benchmarks" / "radius_of_gyration_30gb" / "make_input.py"


def _tiny_geolife(path: Path) -> None:
    pd.DataFrame(
        {
            "user": ["000", "000", "001", "001", "001"],
            "check-in_time": ["2008-10-23 02:53:04", "2008-10-23 02:53:10"] + ["2008-10-24 03:00:0%d" % i for i in range(3)],
            "latitude": [39.9123456, 39.9129, 40.0004, 40.0006, 40.0011],
            "longitude": [116.30011, 116.3004, 116.4, 116.4002, 116.4009],
        }
    ).to_csv(path, index=False)


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True, cwd=REPO_ROOT)


def test_rows_mode_replicates_with_disjoint_users(tmp_path):
    src, out = tmp_path / "in.csv", tmp_path / "out.csv"
    _tiny_geolife(src)
    proc = _run("--input", str(src), "--output", str(out), "--rows", "12")
    assert proc.returncode == 0, proc.stderr
    df = pd.read_csv(out, dtype=str)
    assert list(df.columns) == ["user", "check-in_time", "latitude", "longitude", "location_id"]
    assert len(df) == 12
    assert set(df["user"]) == {"000", "001", "000_1", "001_1", "000_2"}
    assert df["location_id"].iloc[0] == "39.912_116.3"  # round(lat,3)_round(lon,3), same rule as geolife_full_locid.csv
    # replica 1 repeats replica 0's rows verbatim apart from the user id
    first, second = df.iloc[:5].drop(columns="user"), df.iloc[5:10].drop(columns="user")
    assert first.reset_index(drop=True).equals(second.reset_index(drop=True))
    assert not list(tmp_path.glob("*.part")) and not list(tmp_path.glob("*.base"))


def test_deterministic_and_refuses_overwrite(tmp_path):
    src, a, b = tmp_path / "in.csv", tmp_path / "a.csv", tmp_path / "b.csv"
    _tiny_geolife(src)
    assert _run("--input", str(src), "--output", str(a), "--rows", "9").returncode == 0
    assert _run("--input", str(src), "--output", str(b), "--rows", "9").returncode == 0
    assert a.read_bytes() == b.read_bytes()
    before = a.read_bytes()
    again = _run("--input", str(src), "--output", str(a), "--rows", "3")
    assert again.returncode == 0 and "--force" in again.stderr
    assert a.read_bytes() == before


def test_missing_input_points_to_fetch_data(tmp_path):
    proc = _run("--input", str(tmp_path / "nope.csv"), "--output", str(tmp_path / "o.csv"), "--rows", "3")
    assert proc.returncode == 1
    assert "scripts/fetch_data.sh --full" in proc.stderr


def test_eager_loader_keeps_replicated_user_ids(tmp_path):
    pytest.importorskip("polars")
    import importlib.util

    src, out = tmp_path / "in.csv", tmp_path / "out.csv"
    _tiny_geolife(src)
    assert _run("--input", str(src), "--output", str(out), "--rows", "12").returncode == 0
    path = REPO_ROOT / "benchmarks" / "radius_of_gyration_30gb" / "fastmob_radius_of_gyration_30gb.py"
    spec = importlib.util.spec_from_file_location("extras_rog_eager", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    points = module.load_points(out)
    assert points["user"].null_count() == 0
    assert points["user"].n_unique() == 5
