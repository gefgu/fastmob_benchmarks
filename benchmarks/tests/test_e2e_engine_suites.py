"""End-to-end tests for the engine suites that share ``_common.runner.two_pass``:
mobility_laws, motifs, evaluation, social_recast and the stvd_emd regression tool.

Parent ``main([...])`` -> real timing + memory children (fastmob only, one iteration, tiny synthetic data).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from tests.e2e_helpers import (
    assert_no_full_sentinel, assert_protocol_checkpoint, load_module, read_checkpoints, table_text,
)

pytestmark = pytest.mark.skipif(not Path("/usr/bin/time").exists(), reason="GNU time (/usr/bin/time) is required by the two-pass protocol")


@pytest.fixture(autouse=True)
def _children_use_test_interpreter(monkeypatch):
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)


@pytest.fixture()
def yjmob(synthetic_data_dir) -> Path:
    return synthetic_data_dir / "yjmob_wgs84_simple.parquet"


def test_mobility_laws_end_to_end(yjmob, tmp_path):
    mod = load_module("benchmarks/mobility_laws/run_table_benchmarks.py", "e2e_laws")
    out = tmp_path / "out"
    rc = mod.main(["--yjmob-data-path", str(yjmob), "--sizes", "100000", "--laws", "daily_lognormal", "visitation_law", "--backends", "polars", "--iterations", "1",
                   "--h3-resolution", "8", "--output-dir", str(out)])
    assert rc == 0
    cks = read_checkpoints(out / "checkpoints")
    assert len(cks) == 2  # 2 laws x polars; 100k > the 400 synthetic rows, so no extra "full" case
    for ck in cks.values():
        assert_protocol_checkpoint(ck)
        assert ck["size"] == 100_000 and ck["backend"] == "polars"
        assert ck["fresh_input_per_call"] is False  # closure inputs are reused and say so (METHODOLOGY section 3)
    assert {ck["law"] for ck in cks.values()} == {"daily_lognormal", "visitation_law"}
    assert cks["visitation_law_polars_100k"]["rows"] == 400  # raw pings: the whole 400-row file
    tables = out / "tables"
    assert tables.is_dir() and any(tables.glob("*.tex")) and any(tables.glob("*.csv"))
    text = table_text(tables)
    assert_no_full_sentinel(text)
    payload = json.loads((out / "mobility_laws_benchmarks.json").read_text(encoding="utf-8"))
    assert payload["metadata"]["iterations"] == 1 and len(payload["results"]) == 2


def test_mobility_laws_skips_cleanly_without_data(tmp_path, monkeypatch, capsys):
    mod = load_module("benchmarks/mobility_laws/run_table_benchmarks.py", "e2e_laws2")
    # Isolate from any real YJMob file on the machine running the tests (data/raw/ or an env override).
    monkeypatch.delenv("YJMOB_DATA", raising=False)
    monkeypatch.setenv("FASTMOB_YJMOB_DATA_PATH", str(tmp_path / "absent" / "yjmob_wgs84_simple.parquet"))
    assert mod.main(["--output-dir", str(tmp_path / "out")]) == 0
    assert "skipped" in capsys.readouterr().out
    assert not (tmp_path / "out").exists()  # nothing written, nothing fabricated
