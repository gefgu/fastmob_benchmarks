"""Exercise comparison runner entry points with synthetic data and canned child output."""

from __future__ import annotations

import csv
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.e2e_helpers import (
    assert_no_full_sentinel, assert_protocol_checkpoint, load_module, read_checkpoints, stub_clock, table_text,
)

@pytest.fixture(autouse=True)
def canned_children(pp, meas, monkeypatch):
    def fake_popen(module, cmd, env, **kwargs):
        start = cmd.index("--child-mode")
        argv = cmd[start - 1:]
        options = dict(zip(argv[1::2], argv[2::2]))
        library = options["--library"]
        name = "scikit-mobility" if library == "skmob" else library
        count = int(options["--size"])
        if count == module.FULL_SIZE:
            with Path(options["--data-path"]).open() as handle:
                count = sum(1 for _ in csv.reader(handle)) - 1
        child = {
            "status": "ok", "rows": count,
            "provenance": {
                "python_version": "fixture", "versions": {name: "1"},
                "fake_argv": argv,
                "thread_environment": {key: env.get(key) for key in module.common_runner.THREAD_LIMIT_ENV},
            },
        }
        if options["--child-mode"] in {"memory", "memory-cold"}:
            child["memory"] = {"method": "vmhwm_reset", "delta_mb": 1.5, "peak_rss_mb": 50.0, "rss_before_mb": 48.5}
        else:
            seconds = 2.0 if library == "skmob" else 0.5
            child.update(
                times_seconds=[seconds], average_seconds=seconds, stdev_seconds=0.0, minimum_seconds=seconds,
                warmup_seconds=2.5, iterations_completed=1, fresh_input_per_call=True,
                output_digest={"kind": "table", "rows": count - (library == "skmob"), "columns": 2},
            )
        return SimpleNamespace(
            returncode=0, communicate=lambda **kw: (module.RESULT_MARKER + json.dumps(child), ""),
        )

    monkeypatch.setattr(pp.common_metadata, "subject_environment_id", lambda library, python: f"{library}-1+fixture")
    for module in (pp, meas):
        stub_clock(monkeypatch, module)
        def popen(cmd, *, module=module, **kwargs):
            return fake_popen(module, cmd, **kwargs)

        subprocess = SimpleNamespace(**vars(module.subprocess))
        subprocess.Popen = popen
        monkeypatch.setattr(module, "subprocess", subprocess)
        monkeypatch.setattr(module, "TIME_BIN", Path(sys.executable))


@pytest.fixture(scope="module")
def pp():
    return load_module("benchmarks/preprocessing/run_table_benchmarks.py", "e2e_preprocessing")


@pytest.fixture(scope="module")
def meas():
    return load_module("benchmarks/measures/run_table_benchmarks.py", "e2e_measures")


@pytest.fixture()
def data(tmp_path, synthetic_data_dir, monkeypatch):
    """Copy of the synthetic dataset directory; children use the test interpreter and this data directory."""
    target = tmp_path / "data"
    shutil.copytree(synthetic_data_dir, target)
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)
    monkeypatch.setenv("FASTMOB_BENCH_DATA", str(target))
    return target


def _pp_argv(data: Path, out: Path, *extra: str) -> list[str]:
    return ["--case-libraries", "fastmob", "--operations", "filter", "--sizes", "100", "--iterations", "1",
            "--data-path", str(data / "geolife_sorted_full.csv"), "--output-dir", str(out), *extra]


def _run_pp(pp, data, out, *extra):
    assert pp.main(_pp_argv(data, out, *extra)) == 0
    return read_checkpoints(out / "checkpoints")


def test_preprocessing_both_orders_end_to_end(pp, data, tmp_path):
    out = tmp_path / "out"
    cks = _run_pp(pp, data, out, "--order", "both")

    assert set(cks) == {
        "preprocessing_fastmob_pandas_filter_100", "preprocessing_fastmob_polars_filter_100",
        "preprocessing_fastmob_pandas_filter_100_sorted", "preprocessing_fastmob_polars_filter_100_sorted",
    }
    for name, ck in cks.items():
        assert_protocol_checkpoint(ck)
        assert ck["library"] == "fastmob" and ck["operation"] == "filter" and ck["size"] == 100
        assert ck["python_executable"] == sys.executable
    raw, srt = cks["preprocessing_fastmob_pandas_filter_100"], cks["preprocessing_fastmob_pandas_filter_100_sorted"]
    # the legacy sub-full case shuffles the head of the sorted file ...
    assert (raw["order"], srt["order"]) == ("raw", "sorted")
    assert raw["data_order"] == "shuffled_head" and srt["data_order"] == "sorted_file"
    assert raw["data_file"] == "geolife_sorted_full.csv" and srt["data_file"] == "geolife_sorted_full.csv"
    assert raw["data_file_sha256"] == srt["data_file_sha256"]
    # ... but identical logical data: same rows through the operation, backends agree
    assert raw["output_digest"]["rows"] == srt["output_digest"]["rows"] == 100
    for backend_pair in (("pandas", "polars"),):
        for suffix in ("", "_sorted"):
            a = cks[f"preprocessing_fastmob_{backend_pair[0]}_filter_100{suffix}"]["output_digest"]
            b = cks[f"preprocessing_fastmob_{backend_pair[1]}_filter_100{suffix}"]["output_digest"]
            assert a["rows"] == b["rows"]
    # tables: one per order, expected names, real numbers, no -1
    tables = out / "tables"
    assert {p.name for p in tables.iterdir()} == {
        "preprocessing_table.csv", "preprocessing_table.tex",
        "preprocessing_table_presorted.csv", "preprocessing_table_presorted.tex",
    }
    assert_no_full_sentinel(table_text(tables))
    csv_rows = (tables / "preprocessing_table.csv").read_text(encoding="utf-8").splitlines()
    filter_row = next(line for line in csv_rows if line.startswith("filter,"))
    assert re.search(r"\d+\.\d{4} / \d+\.\d", filter_row), filter_row
    assert "Indexed" in (tables / "preprocessing_table.tex").read_text(encoding="utf-8")
    assert "Presorted" in (tables / "preprocessing_table_presorted.tex").read_text(encoding="utf-8")
    payload = json.loads((out / "preprocessing_benchmarks.json").read_text(encoding="utf-8"))
    assert payload["metadata"]["orders"] == ["raw", "sorted"] and payload["metadata"]["threads"] == "default"
    assert len(payload["results"]) == 4


def test_preprocessing_threads_one_pins_children_and_uses_threads1_directory(pp, data, tmp_path):
    out = tmp_path / "out"
    cks = _run_pp(pp, data, out, "--order", "sorted", "--threads", "1", "--case-backends", "polars")

    assert list(cks) == ["preprocessing_fastmob_polars_filter_100_sorted"]
    assert_protocol_checkpoint(cks["preprocessing_fastmob_polars_filter_100_sorted"], threads="1")
    # the default output location differs by thread configuration and ends in _threads1
    assert pp.get_default_output_dir("1").name.endswith("_threads1")
    assert not pp.get_default_output_dir("default").name.endswith("_threads1")


def test_memory_phase_retries_unavailable_once_without_replacing_speed(pp, data, tmp_path, monkeypatch):
    calls = []
    canned_child = pp.run_timed_child

    def run_child(case, mode, args):
        calls.append(mode)
        if mode == "memory":
            return {"status": "ok", "child": {"memory": {"method": "unavailable"}}}
        return canned_child(case, mode, args)

    monkeypatch.setattr(pp, "run_timed_child", run_child)
    out = tmp_path / "out"
    options = ("--order", "sorted", "--case-backends", "pandas")
    assert _run_pp(pp, data, out, *options, "--phase", "memory") == {}
    assert calls == []
    (speed,) = _run_pp(pp, data, out, *options, "--phase", "speed").values()
    assert speed["phases_done"] == ["speed"]
    assert speed["memory_status"] == {"cold": "pending", "steady": "pending"}

    (first,) = _run_pp(pp, data, out, *options, "--phase", "memory").values()
    assert first["memory_status"] == {"cold": "ok", "steady": "unavailable"}
    assert first["memory_attempts"] == {"cold": 1, "steady": 1}
    (second,) = _run_pp(pp, data, out, *options, "--phase", "memory").values()
    assert second["phases_done"] == ["speed", "memory"]
    assert second["memory_attempts"] == {"cold": 1, "steady": 2}
    assert {key: second[key] for key in speed if "seconds" in key} == {
        key: speed[key] for key in speed if "seconds" in key
    }
    assert second["output_digest"] == speed["output_digest"]
    (third,) = _run_pp(pp, data, out, *options, "--phase", "memory").values()
    assert third == second
    assert calls == ["run", "memory-cold", "memory", "memory"]


def test_preprocessing_stale_checkpoint_without_data_order_is_remeasured(pp, data, tmp_path, capsys):
    out = tmp_path / "out"
    first = _run_pp(pp, data, out, "--order", "sorted", "--case-backends", "pandas")
    path = next((out / "checkpoints").rglob("preprocessing_fastmob_pandas_filter_100_sorted.json"))
    assert first[path.stem]["status"] == "ok"
    capsys.readouterr()

    # reusable as-is: second run announces "reused" and keeps the checkpoint byte-identical
    before = path.read_text(encoding="utf-8")
    _run_pp(pp, data, out, "--order", "sorted", "--case-backends", "pandas")
    assert "reused" in capsys.readouterr().out
    assert path.read_text(encoding="utf-8") == before

    # strip data_order (an older-methodology checkpoint) and plant a marker: it must be re-measured
    stale = json.loads(before)
    del stale["data_order"]
    stale["average_seconds"] = 123.0
    path.write_text(json.dumps(stale), encoding="utf-8")
    _run_pp(pp, data, out, "--order", "sorted", "--case-backends", "pandas")
    assert "archived checkpoint" in capsys.readouterr().out
    fresh = json.loads(path.read_text(encoding="utf-8"))
    assert fresh["data_order"] == "sorted_file" and fresh["average_seconds"] != 123.0


def test_preprocessing_indexed_and_presorted_read_same_rows_in_different_order(pp, data):
    sorted_csv = data / "geolife_sorted_full.csv"
    import pandas as pd

    def load(path: Path):
        return pd.read_csv(path)

    for size in (100, pp.FULL_SIZE):
        indexed = pp.load_ordered_frame(load, sorted_csv, size, "raw")
        presorted = pp.load_ordered_frame(load, sorted_csv, size, "sorted")
        assert indexed["user"].astype(str).tolist() != presorted["user"].astype(str).tolist()
        assert not indexed["user"].is_monotonic_increasing and presorted["user"].is_monotonic_increasing
        rows = lambda df: Counter(map(tuple, df.astype(str).to_numpy()))  # noqa: E731
        assert rows(indexed) == rows(presorted)
        assert len(presorted) == (100 if size == 100 else len(pd.read_csv(sorted_csv)))


def _meas_argv(data: Path, out: Path, order: str, *extra: str) -> list[str]:
    return ["--case-libraries", "fastmob", "--names", "jump_lengths", "--size", "100", "--iterations", "1",
            "--data-path", str(data / "brightkite_sorted_4M.csv"), "--order", order, "--output-dir", str(out), *extra]


def test_measures_both_orders_end_to_end(meas, data, tmp_path):
    out = tmp_path / "out"
    for order in ("raw", "sorted"):
        assert meas.main(_meas_argv(data, out, order)) == 0
    cks = read_checkpoints(out / "checkpoints")

    assert set(cks) == {
        "measures_fastmob_pandas_jump_lengths_100", "measures_fastmob_polars_jump_lengths_100",
        "measures_fastmob_pandas_jump_lengths_sorted_100", "measures_fastmob_polars_jump_lengths_sorted_100",
    }
    for ck in cks.values():
        assert_protocol_checkpoint(ck)
        assert ck["name"] == "jump_lengths" and ck["size"] == 100 and ck["rows"] == 100
    raw, srt = cks["measures_fastmob_pandas_jump_lengths_100"], cks["measures_fastmob_pandas_jump_lengths_sorted_100"]
    # size 100 < file rows and no sub-full unsorted file: Indexed = seeded shuffle of the same head
    assert (raw["order"], raw["data_order"]) == ("raw", "shuffled_head")
    assert (srt["order"], srt["data_order"]) == ("sorted", "sorted_file")
    assert raw["data_file"] == srt["data_file"] == "brightkite_sorted_4M.csv"
    assert raw["output_digest"]["rows"] == srt["output_digest"]["rows"]  # same logical rows
    tables = out / "tables"
    names = {p.name for p in tables.iterdir()}
    assert {"measures_jump_lengths_table.csv", "measures_jump_lengths_table.tex",
            "measures_jump_lengths_table_presorted.csv", "measures_jump_lengths_table_presorted.tex"} <= names
    assert_no_full_sentinel(table_text(tables))
    assert re.search(r"jump_lengths,\d+\.\d{4} / \d+\.\d,\d+\.\d{4} / \d+\.\d", (tables / "measures_jump_lengths_table.csv").read_text(encoding="utf-8"))


def test_measures_full_size_indexed_reads_the_unsorted_file(meas, data, tmp_path):
    out = tmp_path / "out"
    argv = _meas_argv(data, out, "raw")
    argv[argv.index("--size") + 1] = str(meas.FULL_SIZE)
    assert meas.main(argv) == 0
    ck = read_checkpoints(out / "checkpoints")["measures_fastmob_polars_jump_lengths_-1"]
    assert_protocol_checkpoint(ck)
    assert ck["data_order"] == "unsorted_file" and ck["data_file"] == "brightkite_unsorted_4M.csv"
    sorted_ck_rows = len(__import__("pandas").read_csv(data / "brightkite_sorted_4M.csv"))
    assert ck["rows"] == sorted_ck_rows


def test_measures_threads_one_and_stale_checkpoint(meas, data, tmp_path, capsys):
    out = tmp_path / "out"
    assert meas.main(_meas_argv(data, out, "sorted", "--threads", "1")) == 0
    path = next((out / "checkpoints").rglob("measures_fastmob_polars_jump_lengths_sorted_100.json"))
    ck = json.loads(path.read_text(encoding="utf-8"))
    assert_protocol_checkpoint(ck, threads="1")
    assert meas.get_default_output_dir("1").name.endswith("_threads1")
    assert not meas.get_default_output_dir().name.endswith("_threads1")

    # a checkpoint from another thread configuration is not reusable; one lacking data_order is re-measured
    capsys.readouterr()
    stale = {k: v for k, v in ck.items() if k != "data_order"} | {"average_seconds": 99.0}
    path.write_text(json.dumps(stale), encoding="utf-8")
    assert meas.main(_meas_argv(data, out, "sorted", "--threads", "1")) == 0
    assert "archived checkpoint" in capsys.readouterr().out
    fresh = json.loads(path.read_text(encoding="utf-8"))
    assert fresh["data_order"] == "sorted_file" and fresh["average_seconds"] != 99.0


# ------------------------------------------------------------------ fake comparison-library interpreter

def _fake_python(tmp_path: Path) -> Path:
    path = tmp_path / "fakevenv" / "bin" / "python"
    path.parent.mkdir(parents=True)
    path.touch()
    return path


def test_preprocessing_comparison_child_gets_the_order_and_a_digest_mismatch_is_flagged(pp, data, tmp_path, monkeypatch):
    monkeypatch.setenv("SKMOB_PYTHON", str(_fake_python(tmp_path)))
    out = tmp_path / "out"
    argv = _pp_argv(data, out, "--order", "both", "--threads", "1")
    argv[argv.index("--case-libraries") + 1] = "skmob"
    assert pp.main(argv) == 0
    cks = read_checkpoints(out / "checkpoints")

    assert set(cks) == {"preprocessing_skmob_filter_100", "preprocessing_skmob_filter_100_sorted"}
    for ck in cks.values():
        assert_protocol_checkpoint(ck, threads="1")
        assert ck["backend"] is None and ck["library"] == "skmob"
        assert ck["provenance"]["fake_argv"][0].endswith("preprocessing/run_table_benchmarks.py")
        assert set(ck["provenance"]["thread_environment"].values()) == {"1"}
        assert ck["python_executable"].endswith("fakevenv/bin/python")
    raw_argv = cks["preprocessing_skmob_filter_100"]["provenance"]["fake_argv"]
    sorted_argv = cks["preprocessing_skmob_filter_100_sorted"]["provenance"]["fake_argv"]
    # the comparison library is told the order and the same sorted data-path; it never receives a presorted kwarg
    assert raw_argv[raw_argv.index("--order") + 1] == "raw" and sorted_argv[sorted_argv.index("--order") + 1] == "sorted"
    assert raw_argv[raw_argv.index("--data-path") + 1] == sorted_argv[sorted_argv.index("--data-path") + 1]
    assert not any("sorted" in a and a.startswith("--") and a != "--order" for a in raw_argv + sorted_argv)
    assert cks["preprocessing_skmob_filter_100"]["data_file"] == "geolife_sorted_full.csv"
    assert cks["preprocessing_skmob_filter_100_sorted"]["data_file"] == "geolife_sorted_full.csv"

    # combine with real fastmob results: the table carries the skmob cell and flags its row-count disagreement with `*`
    results = list(cks.values()) + [
        {**cks["preprocessing_skmob_filter_100"],
         "library": "fastmob", "backend": "pandas", "output_digest": {"kind": "table", "rows": 100, "columns": 2, "numeric_sum": 1.0},
         "average_seconds": 0.5},
    ]
    pp.write_tables({"results": results}, tmp_path / "tables")
    row = next(line for line in (tmp_path / "tables" / "preprocessing_table.csv").read_text(encoding="utf-8").splitlines() if line.startswith("filter,"))
    assert "skmob" in row and "*" in row and "2.0000 / 1.5" in row and "4.0x" in row


def test_measures_comparison_child_gets_the_order_and_never_a_presorted_flag(meas, data, tmp_path, monkeypatch):
    monkeypatch.setenv("SKMOB_PYTHON", str(_fake_python(tmp_path)))
    out = tmp_path / "out"
    for order in ("raw", "sorted"):
        assert meas.main(_meas_argv(data, out, order, "--case-libraries", "skmob")) == 0
    cks = read_checkpoints(out / "checkpoints")

    assert set(cks) == {"measures_skmob_jump_lengths_100", "measures_skmob_jump_lengths_sorted_100"}
    raw, srt = cks["measures_skmob_jump_lengths_100"], cks["measures_skmob_jump_lengths_sorted_100"]
    assert_protocol_checkpoint(raw)
    assert_protocol_checkpoint(srt)
    assert (raw["data_order"], srt["data_order"]) == ("shuffled_head", "sorted_file")
    assert raw["provenance"]["fake_argv"][raw["provenance"]["fake_argv"].index("--order") + 1] == "raw"
    assert srt["provenance"]["fake_argv"][srt["provenance"]["fake_argv"].index("--order") + 1] == "sorted"
    assert "--presorted" not in raw["provenance"]["fake_argv"] + srt["provenance"]["fake_argv"]
    assert raw["data_file_sha256"] == srt["data_file_sha256"]  # shuffled head of the very same sorted file
