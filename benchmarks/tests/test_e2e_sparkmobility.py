"""End-to-end test of the sparkmobility suite's fastmob side (Spark/Java are not available in CI).

The fastmob cases run for real on the synthetic GeoLife pair; the sparkmobility cases are exercised through the
documented "toolchain missing -> skipped, not checkpointed" path.
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
from pathlib import Path

import pytest

from tests.e2e_helpers import assert_protocol_checkpoint, load_module, read_checkpoints

pytestmark = pytest.mark.skipif(not Path("/usr/bin/time").exists(), reason="GNU time (/usr/bin/time) is required by the two-pass protocol")


@pytest.fixture()
def spark(tmp_path, monkeypatch, synthetic_data_dir):
    data = tmp_path / "data"
    shutil.copytree(synthetic_data_dir, data)
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)
    monkeypatch.setenv("FASTMOB_BENCH_DATA", str(data))  # children read the dataset directory from here
    mod = load_module("benchmarks/sparkmobility/run_table_benchmarks.py", "e2e_sparkmobility")
    monkeypatch.setattr(mod, "sparkmobility_skip_reason", lambda: mod.JAVA_MISSING_REASON)
    return mod


def _argv(tmp_path, *extra):
    return ["--names", "stay_grid", "--orders", "raw", "sorted", "--iterations", "1", "--output-dir", str(tmp_path / "out"),
            "--stage-dir", str(tmp_path / "stage"), *extra]


def test_fastmob_cases_run_for_both_orders_and_sparkmobility_is_skipped_not_checkpointed(spark, tmp_path):
    assert spark.main(_argv(tmp_path)) == 0
    out = tmp_path / "out"

    cks = read_checkpoints(out / "checkpoints")
    assert sorted(cks) == [
        "sparkmob_fastmob_pandas_stay_grid_full_raw", "sparkmob_fastmob_pandas_stay_grid_full_sorted",
        "sparkmob_fastmob_polars_stay_grid_full_raw", "sparkmob_fastmob_polars_stay_grid_full_sorted",
    ]  # no checkpoint for the skipped sparkmobility cases: installing Java later must take effect without --rerun
    for name, ck in cks.items():
        assert_protocol_checkpoint(ck)
        assert ck["order"] == name.rsplit("_", 1)[1] and ck["library"] == "fastmob" and ck["size"] == spark.FULL_SIZE
    raw, srt = cks["sparkmob_fastmob_pandas_stay_grid_full_raw"], cks["sparkmob_fastmob_pandas_stay_grid_full_sorted"]
    assert raw["rows"] == srt["rows"] > 0  # the same GeoLife rows go in, whichever order the file has

    payload = json.loads((out / "sparkmobility_benchmarks.json").read_text(encoding="utf-8"))
    skipped = [r for r in payload["results"] if r["library"] == "sparkmobility"]
    assert len(skipped) == 2 and {r["status"] for r in skipped} == {"skipped"} and "Java 11" in skipped[0]["reason"]
    rows = list(csv.reader((out / "tables" / "sparkmobility_comparison.csv").open()))
    assert rows[0][:3] == ["operation", "order", "sparkmobility"]
    by_order = {r[1]: r for r in rows[1:]}
    assert set(by_order) == {"raw", "sorted"}
    for row in by_order.values():
        assert row[0] == "stay_grid" and row[2] == "n/a" and row[5] == row[6] == "n/a"  # never a speedup without a baseline
        assert "/" in row[3] and "/" in row[4] and row[3] != "n/a"  # fastmob cells: "seconds / MB"
    assert "stay\\_grid" in (out / "tables" / "sparkmobility_comparison.tex").read_text(encoding="utf-8")


def test_second_run_reuses_current_checkpoints_and_remeasures_stale_ones(spark, tmp_path, capsys):
    argv = ["--names", "stay_grid", "--orders", "sorted", "--case-libraries", "fastmob", "--iterations", "1",
            "--output-dir", str(tmp_path / "out"), "--stage-dir", str(tmp_path / "stage")]
    assert spark.main(argv) == 0
    path = tmp_path / "out" / "checkpoints" / "sparkmob_fastmob_polars_stay_grid_full_sorted.json"
    ck = json.loads(path.read_text(encoding="utf-8"))
    capsys.readouterr()

    assert spark.main(argv) == 0
    assert capsys.readouterr().out.count("reused") == 2
    assert json.loads(path.read_text(encoding="utf-8")) == ck

    # a checkpoint from another thread configuration / older memory method is stale and gets measured again
    path.write_text(json.dumps({**ck, "memory_method": None, "average_seconds": 99.0}), encoding="utf-8")
    assert spark.main(argv) == 0
    assert "stale checkpoint" in capsys.readouterr().out
    assert json.loads(path.read_text(encoding="utf-8"))["average_seconds"] != 99.0
