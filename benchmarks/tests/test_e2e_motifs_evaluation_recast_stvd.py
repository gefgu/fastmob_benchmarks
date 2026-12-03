"""Exercise runner orchestration with synthetic data and stubbed measurements."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from tests.e2e_helpers import (
    assert_no_full_sentinel, assert_protocol_checkpoint, load_module, read_checkpoints, stub_clock, stub_two_pass, table_text,
)



@pytest.fixture(autouse=True)
def _children_use_test_interpreter(monkeypatch):
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)


@pytest.fixture()
def yjmob(synthetic_data_dir) -> Path:
    return synthetic_data_dir / "yjmob_wgs84_simple.parquet"


def test_motifs_end_to_end_on_yjmob(yjmob, tmp_path, monkeypatch):
    stub_two_pass(monkeypatch, rows=400, fresh_input=True)
    mod = load_module("benchmarks/motifs/run_table_benchmarks.py", "e2e_motifs")
    out = tmp_path / "out"
    rc = mod.main(["--yjmob-data-path", str(yjmob), "--motif-sizes", "100000", "--iterations", "1",
                   "--yjmob-h3-resolution", "8", "--threads", "1", "--output-dir", str(out)])
    assert rc == 0
    cks = read_checkpoints(out / "checkpoints")
    assert len(cks) == 2 and {ck["backend"] for ck in cks.values()} == {"pandas", "polars"}
    for ck in cks.values():
        assert_protocol_checkpoint(ck, threads="1")
        assert ck["library"] == "fastmob" and ck["rows"] == 400 and ck["size"] == 100_000
    # both backends build the same visit table, so daily_motifs returns the same number of rows
    digests = [ck["output_digest"] for ck in cks.values()]
    assert digests[0]["rows"] == digests[1]["rows"] > 0
    assert {p.name for p in (out / "tables").iterdir()} == {"motif_creation_table.csv", "motif_creation_table.tex"}
    assert_no_full_sentinel(table_text(out / "tables"))
    payload = json.loads((out / "motif_benchmarks.json").read_text(encoding="utf-8"))
    assert payload["metadata"]["threads"] == "1" and len(payload["results"]) == 2

    # --tables-from regenerates the tables from the saved JSON alone
    regenerated = tmp_path / "regen"
    assert mod.main(["--tables-from", str(out / "motif_benchmarks.json"), "--output-dir", str(regenerated)]) == 0
    assert (out / "tables" / "motif_creation_table.csv").read_text(encoding="utf-8") == (
        regenerated / "motif_creation_table.csv"
    ).read_text(encoding="utf-8")


def test_motifs_threads_default_directory_has_no_suffix():
    mod = load_module("benchmarks/motifs/run_table_benchmarks.py", "e2e_motifs2")
    from benchmarks._common.runner import threads_suffix

    assert threads_suffix("default") == "" and threads_suffix("1") == "_threads1"
    assert mod.build_env_slug(threads="1").endswith("_threads1")
    assert not mod.build_env_slug(threads="default").endswith("_threads1")


def test_evaluation_end_to_end_fastmob_only(tmp_path, monkeypatch):
    stub_two_pass(monkeypatch, rows=500, fresh_input=True)
    mod = load_module("benchmarks/evaluation/run_table_benchmarks.py", "e2e_evaluation")
    out = tmp_path / "out"
    rc = mod.main(["--libraries", "fastmob", "--sizes", "500", "--metrics", "rmse", "common_part_of_commuters",
                   "--iterations", "1", "--output-dir", str(out)])
    assert rc == 0
    cks = read_checkpoints(out / "checkpoints")
    assert len(cks) == 2
    for ck in cks.values():
        assert_protocol_checkpoint(ck)
        assert ck["library"] == "fastmob" and ck["size"] == 500
    assert {ck["operation"] for ck in cks.values()} == {"rmse", "common_part_of_commuters"}
    assert (out / "tables" / "evaluation_table.csv").is_file() and (out / "tables" / "evaluation_table.tex").is_file()
    assert_no_full_sentinel(table_text(out / "tables"))

    # a current checkpoint is reused (not re-measured): the planted marker survives a second run
    path = next((out / "checkpoints").glob("*rmse*.json"))
    planted = json.loads(path.read_text(encoding="utf-8")) | {"average_seconds": 7.0, "times_seconds": [7.0]}
    path.write_text(json.dumps(planted), encoding="utf-8")
    assert mod.main(["--libraries", "fastmob", "--sizes", "500", "--metrics", "rmse", "--iterations", "1", "--output-dir", str(out)]) == 0
    assert json.loads(path.read_text(encoding="utf-8"))["average_seconds"] == 7.0
    # ... and one from a different thread configuration is not
    assert mod.main(["--libraries", "fastmob", "--sizes", "500", "--metrics", "rmse", "--iterations", "1",
                     "--threads", "1", "--output-dir", str(out)]) == 0
    assert json.loads(path.read_text(encoding="utf-8"))["threads"] == "1"


def test_social_recast_end_to_end(yjmob, tmp_path, monkeypatch):
    stub_two_pass(monkeypatch, rows=400, fresh_input=False, n_rows=400, n_locations=4, time_steps=5)
    mod = load_module("benchmarks/social_recast/run_recast_benchmark.py", "e2e_recast")
    out = tmp_path / "out"
    rc = mod.main(["--data-path", str(yjmob), "--rows", "400", "--backend", "polars", "--iterations", "1",
                   "--h3-resolution", "8", "--random-replicates", "1", "--results-dir", str(out)])
    assert rc == 0
    payload = json.loads((out / "social_recast_benchmark.json").read_text(encoding="utf-8"))
    assert payload["metadata"]["iterations"] == 1 and payload["metadata"]["fresh_input_per_call"] is False
    (result,) = payload["results"]
    assert_protocol_checkpoint(result)
    assert result["backend"] == "polars" and result["rows"] == 400 and result["n_rows"] == 400
    assert result["n_locations"] > 0 and result["time_steps"] > 0 and result["rows_per_second"] > 0
    text = table_text(out)
    assert_no_full_sentinel(text)


def test_social_recast_skips_cleanly_without_data(tmp_path, capsys):
    mod = load_module("benchmarks/social_recast/run_recast_benchmark.py", "e2e_recast2")
    assert mod.main(["--data-path", str(tmp_path / "missing.parquet"), "--results-dir", str(tmp_path / "out")]) == 0
    assert "skipped" in capsys.readouterr().out
    assert not (tmp_path / "out").exists()


def test_stvd_emd_regression_tool_end_to_end(yjmob, tmp_path, monkeypatch, capsys):
    mod = load_module("benchmarks/stvd_emd/run_yjmob_benchmark.py", "e2e_stvd")
    stub_clock(monkeypatch, mod.common_measure)
    out = tmp_path / "current.json"
    monkeypatch.setattr(sys, "argv", ["run_yjmob_benchmark.py", "--data-path", str(yjmob), "--rows", "400", "--runs", "2", "--output", str(out)])
    assert mod.main() == 0
    result = json.loads(out.read_text(encoding="utf-8"))
    assert result["input_rows"] == 400 and result["timing_method"].endswith("mean_of_n_after_1_warmup")
    assert set(result["timings"]) == {"build_left", "build_right", "emd"}
    for timing in result["timings"].values():
        assert timing["average_seconds"] > 0 if "average_seconds" in timing else all(v >= 0 for v in timing.values())
    assert result["stvd_cells"]["left"] > 0 and result["emd_cells"]["right"] > 0
    assert result["provenance"]["versions"]["fastmob"]

    # second run against the first as baseline writes the before/after markdown report next to the output
    out2 = tmp_path / "after.json"
    monkeypatch.setattr(sys, "argv", ["run_yjmob_benchmark.py", "--data-path", str(yjmob), "--rows", "400", "--runs", "2",
                                      "--output", str(out2), "--baseline", str(out)])
    assert mod.main() == 0
    report = out2.with_suffix(".md").read_text(encoding="utf-8")
    assert "build_left" in report and "emd" in report


def test_stvd_emd_exits_with_message_when_data_missing(tmp_path, monkeypatch):
    mod = load_module("benchmarks/stvd_emd/run_yjmob_benchmark.py", "e2e_stvd2")
    monkeypatch.setattr(sys, "argv", ["x", "--data-path", str(tmp_path / "nope.parquet"), "--output", str(tmp_path / "o.json")])
    with pytest.raises(SystemExit) as exc:
        mod.main()
    assert "YJMob parquet not found" in str(exc.value)
    assert not (tmp_path / "o.json").exists()
