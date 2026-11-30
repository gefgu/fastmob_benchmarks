"""Pytest fixtures over tests/synthetic.py (never the real ``data/`` directory).

Loaded as a plugin by the root conftest.py (so benchmarks/tests/ can use them) and re-exported by
tests/conftest.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tests import synthetic  # noqa: E402


@pytest.fixture(scope="session")
def synthetic_data_dir(tmp_path_factory) -> Path:
    """Directory holding the sorted/unsorted synthetic dataset pairs under production file names."""
    directory = tmp_path_factory.mktemp("synthetic_data")
    synthetic.write_fixture_set(directory)
    return directory


@pytest.fixture()
def brightkite_df():
    return synthetic.brightkite_like()


@pytest.fixture()
def geolife_df():
    return synthetic.geolife_like()


@pytest.fixture()
def yjmob_df():
    return synthetic.yjmob_like()


@pytest.fixture()
def brightkite_raw_gz(tmp_path) -> Path:
    return synthetic.write_brightkite_raw_gz(tmp_path / "raw" / "loc-brightkite_totalCheckins.txt.gz")


@pytest.fixture()
def geolife_plt_root(tmp_path) -> Path:
    return synthetic.write_geolife_plt_tree(tmp_path / "Geolife Trajectories 1.3" / "Data")
