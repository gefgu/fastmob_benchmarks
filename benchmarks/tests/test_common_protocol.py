"""Tests for benchmarks/_common (the shared measurement protocol, see METHODOLOGY.md)."""

from __future__ import annotations

import sys
from itertools import count
from types import SimpleNamespace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from benchmarks._common import datasets, env, measure


@pytest.fixture
def fake_clock(monkeypatch):
    ticks = count(step=10_000_000)
    monkeypatch.setattr(measure, "time", SimpleNamespace(perf_counter_ns=lambda: next(ticks)))


@pytest.fixture
def fake_rss(monkeypatch):
    monkeypatch.setattr(measure, "release_freed_memory", lambda: None)
    monkeypatch.setattr(measure, "reset_peak_rss", lambda: True)
    monkeypatch.setattr(measure, "current_rss_kb", lambda: 48 * 1024)



def test_summarize_times_reports_mean_not_minimum():
    summary = measure.summarize_times([1.0, 2.0, 6.0])
    assert summary["average_seconds"] == 3.0
    assert summary["minimum_seconds"] == 1.0
    assert summary["maximum_seconds"] == 6.0
    assert summary["n"] == 3
    assert summary["stdev_seconds"] == pytest.approx(2.6457513, rel=1e-6)


def test_summarize_times_empty():
    assert measure.summarize_times([])["average_seconds"] is None


def test_time_calls_gives_every_call_a_fresh_input(fake_clock):
    seen: list[list[int]] = []

    def call(value: list[int]) -> int:
        seen.append(value)  # keep references alive so identity is meaningful
        value.append(1)  # mutation must never reach the next call's input
        return len(value)

    source = [0]
    times, warmup, output = measure.time_calls(call, source, iterations=3)
    assert len(times) == 3 and warmup >= 0
    assert output == 2  # warm-up saw [0] + its own append, not earlier mutations
    assert source == [0]
    assert len({id(v) for v in seen}) == 4  # warm-up + 3 distinct copies
    assert all(v is not source for v in seen)


def test_time_calls_can_reuse_input_when_asked(fake_clock):
    source = [0]
    measure.time_calls(lambda v: v.append(1), source, iterations=2, fresh_input=False)
    assert len(source) == 4


def test_peak_rss_fields_are_a_signed_difference(monkeypatch, fake_rss):
    monkeypatch.setattr(measure, "peak_rss_kb", lambda: 60 * 1024)
    assert measure.measure_peak_rss(lambda: None) == {
        "method": "vmhwm_reset", "rss_before_mb": 48, "peak_rss_mb": 60, "delta_mb": 12,
    }
    monkeypatch.setattr(measure, "peak_rss_kb", lambda: 47 * 1024)
    assert measure.measure_peak_rss(lambda: None)["delta_mb"] == -1



def test_digest_disagreement_only_for_comparable_tables():
    a = {"kind": "table", "rows": 10}
    assert measure.digests_disagree(a, {"kind": "table", "rows": 11})
    assert not measure.digests_disagree(a, {"kind": "table", "rows": 10})
    assert not measure.digests_disagree(a, {"kind": "other", "length": 3})
    assert not measure.digests_disagree(None, a)


def test_output_digest_degrades_gracefully():
    assert measure.output_digest(3.14159265)["kind"] == "scalar"
    assert measure.output_digest([1, 2, 3])["length"] == 3
    assert measure.output_digest(object())["kind"] == "other"


def test_unsorted_counterpart_and_path_for_order(tmp_path: Path):
    sorted_file = tmp_path / "geo_sorted_full.csv"
    unsorted_file = tmp_path / "geo_unsorted_full.csv"
    sorted_file.write_text("a\n")
    unsorted_file.write_text("a\n")
    assert datasets.unsorted_counterpart(sorted_file) == unsorted_file
    assert datasets.path_for_order(sorted_file, "raw") == unsorted_file
    assert datasets.path_for_order(unsorted_file, "raw") == unsorted_file
    assert datasets.path_for_order(unsorted_file, "sorted") == sorted_file
    assert datasets.path_for_order(sorted_file, "sorted") == sorted_file


def test_path_for_order_refuses_missing_counterpart(tmp_path: Path):
    only_sorted = tmp_path / "x_sorted_4M.csv"
    only_sorted.write_text("a\n")
    with pytest.raises(FileNotFoundError):
        datasets.path_for_order(only_sorted, "raw")  # never silently falls back to the sorted file


def test_resolve_python_prefers_explicit_variable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    fake = tmp_path / "python"
    fake.write_text("")
    monkeypatch.setenv("SKMOB_PYTHON", str(fake))
    assert env.resolve_python("skmob") == fake


def _fake_python(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("")
    return path


@pytest.fixture
def clean_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    for stem in ("FASTMOB", "SKMOB", "SPARKMOBILITY", "PYMOVE"):
        monkeypatch.delenv(f"{stem}_PYTHON", raising=False)
    monkeypatch.setattr(env, "REPO_ROOT", tmp_path)
    return tmp_path


def test_resolve_python_comparison_library_uses_venvs_dir(clean_env: Path):
    assert env.resolve_python("skmob") is None
    # Legacy locations are no longer consulted.
    _fake_python(clean_env / ".venv-skmob" / "bin" / "python")
    _fake_python(clean_env / "scikitmobility" / ".venv" / "bin" / "python")
    assert env.resolve_python("skmob") is None
    expected = _fake_python(clean_env / ".venvs" / "skmob" / "bin" / "python")
    assert env.resolve_python("skmob") == expected


def test_resolve_python_explicit_variable_beats_venvs_dir(clean_env: Path, monkeypatch: pytest.MonkeyPatch):
    _fake_python(clean_env / ".venvs" / "pymove" / "bin" / "python")
    explicit = _fake_python(clean_env / "elsewhere" / "python")
    monkeypatch.setenv("PYMOVE_PYTHON", str(explicit))
    assert env.resolve_python("pymove") == explicit
    monkeypatch.setenv("PYMOVE_PYTHON", str(clean_env / "missing"))  # nonexistent -> falls through
    assert env.resolve_python("pymove") == clean_env / ".venvs" / "pymove" / "bin" / "python"


def test_resolve_python_fastmob_uses_root_venv_only(clean_env: Path, monkeypatch: pytest.MonkeyPatch):
    assert env.resolve_python("fastmob", warn=False) is None
    _fake_python(clean_env / ".venvs" / "fastmob" / "bin" / "python")  # not a fastmob location
    _fake_python(clean_env.parent / "fastmob" / ".venv" / "bin" / "python")  # legacy sibling: ignored
    assert env.resolve_python("fastmob", warn=False) is None
    root = _fake_python(clean_env / ".venv" / "bin" / "python")
    assert env.resolve_python("fastmob") == root
    explicit = _fake_python(clean_env / "x" / "python")
    monkeypatch.setenv("FASTMOB_PYTHON", str(explicit))
    assert env.resolve_python("fastmob") == explicit


def test_resolve_python_sparkmobility_stem(clean_env: Path, monkeypatch: pytest.MonkeyPatch):
    explicit = _fake_python(clean_env / "sp" / "python")
    monkeypatch.setenv("SPARKMOBILITY_PYTHON", str(explicit))
    assert env.resolve_python("sparkmobility") == explicit


def test_sha256_is_cached_and_stable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(datasets, "_CHECKSUM_CACHE", tmp_path / "checksums.json")
    data = tmp_path / "d.csv"
    data.write_text("hello\n")
    first = datasets.sha256_of(data)
    assert first == datasets.sha256_of(data)
    assert (tmp_path / "checksums.json").exists()


def _load_runner(name: str, relative: str):
    import importlib.util

    path = Path(__file__).resolve().parents[1] / relative
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def test_preprocessing_indexed_and_presorted_use_different_order_same_content(tmp_path: Path):
    import pandas as pd
    runner = _load_runner("pp_runner", "preprocessing/run_table_benchmarks.py")
    rows = [(u, t) for u in range(1, 9) for t in range(5)]
    sorted_df = pd.DataFrame(rows, columns=["user", "t"])
    sorted_file = tmp_path / "toy_sorted_full.csv"
    unsorted_file = tmp_path / "toy_unsorted_full.csv"
    sorted_df.to_csv(sorted_file, index=False)
    sorted_df.sample(frac=1.0, random_state=7).to_csv(unsorted_file, index=False)

    def load(path: Path):
        return pd.read_csv(path)

    pre = runner.load_ordered_frame(load, sorted_file, runner.FULL_SIZE, "sorted")
    full_idx = runner.load_ordered_frame(load, sorted_file, runner.FULL_SIZE, "raw")
    head_idx = runner.load_ordered_frame(load, sorted_file, 20, "raw")
    head_pre = runner.load_ordered_frame(load, sorted_file, 20, "sorted")

    assert pre["user"].is_monotonic_increasing
    assert not full_idx["user"].is_monotonic_increasing  # the on-disk unsorted file, not a flag
    assert full_idx.equals(pd.read_csv(unsorted_file))
    assert not head_idx["user"].is_monotonic_increasing  # shuffled head
    key = lambda df: sorted(map(tuple, df.to_numpy()))
    assert key(head_idx) == key(head_pre)  # identical logical data, different order


def test_stale_checkpoints_are_not_reused(tmp_path: Path):
    import argparse
    import json

    runner = _load_runner("pp_runner2", "preprocessing/run_table_benchmarks.py")
    case = runner.Case("skmob", "filter", 1000, None, "raw")
    args = argparse.Namespace(threads="default", no_fresh_input=False)
    path = tmp_path / "ck.json"
    path.write_text(json.dumps({"status": "ok", "average_seconds": 1.0}))  # pre-protocol checkpoint
    assert not runner.checkpoint_is_current(path, case, args)
    path.write_text(json.dumps({
        "status": "ok", "data_order": "unsorted_file_or_shuffled_head", "memory_method": "vmhwm_reset",
        "threads": "default", "fresh_input_per_call": True,
    }))
    assert runner.checkpoint_is_current(path, case, args)
    path.write_text(json.dumps({
        "status": "ok", "data_order": "sorted_file", "memory_method": "vmhwm_reset",
        "threads": "default", "fresh_input_per_call": True,
    }))
    assert not runner.checkpoint_is_current(path, case, args)  # sorted data must not satisfy an Indexed case


def test_timed_rounds_builds_fresh_inputs_and_reports_warmup(fake_clock):
    inputs: list[list[int]] = []

    def call(value: list[int]) -> int:
        inputs.append(value)
        value.append(1)
        return len(value)

    result = measure.timed_rounds(call, lambda: [0], iterations=3, log=lambda _m: None)
    assert result["iterations_completed"] == 3 and result["warmup_seconds"] >= 0
    assert result["fresh_input_per_call"] is True
    assert len({id(v) for v in inputs}) == 4
    assert result["output_digest"]["kind"] == "scalar"  # the call returns an int


def test_memory_rounds_makes_exactly_one_measured_call(monkeypatch, fake_rss):
    monkeypatch.setattr(measure, "peak_rss_kb", lambda: 60 * 1024)
    calls = []
    result = measure.memory_rounds(lambda value: calls.append(value), lambda: None, log=lambda _m: None)
    assert len(calls) == 2
    assert result["operation_memory_mb"] == 12


def test_tree_peak_rss_includes_descendants(monkeypatch, fake_rss):
    import psutil

    children = []
    root = SimpleNamespace(children=lambda recursive: children, memory_info=lambda: SimpleNamespace(rss=48 * 2**20))
    child = SimpleNamespace(memory_info=lambda: SimpleNamespace(rss=100 * 2**20))
    monkeypatch.setattr(psutil, "Process", lambda: root)
    result = measure.measure_tree_peak_rss(lambda: children.append(child))
    assert result["method"] == "psutil_tree_peak_over_pre_call"
    assert result["delta_mb"] == 100


def test_two_pass_runs_child_in_both_modes(monkeypatch, fake_clock, fake_rss):
    from benchmarks._common import runner

    monkeypatch.setattr(measure, "peak_rss_kb", lambda: 60 * 1024)

    def fake_child(cmd, marker, *, use_time=False, **kwargs):
        (mode,) = cmd
        assert use_time == (mode == "run")
        payload = runner.child_payload(mode, sum, input_value=[1, 2, 3], iterations=2, packages=["pytest"], rows=3)
        return {"status": payload["status"], "child": payload}

    monkeypatch.setattr(runner, "run_child_process", fake_child)
    run, mem = runner.two_pass(lambda mode: [mode], "__M__=", timeout=60)
    fields = runner.result_fields(run, mem, threads="default", python=sys.executable)
    assert fields["status"] == "ok" and fields["iterations_completed"] == 2
    assert fields["average_seconds"] is not None and fields["rows"] == 3
    assert fields["memory_method"] in {"vmhwm_reset", "unavailable"}
    assert runner.is_current_checkpoint({**fields}, threads="default")
    assert not runner.is_current_checkpoint({"memory_method": None}, threads="default")


def test_bench_process_reports_end_to_end_and_probe(monkeypatch):
    from benchmarks._common import process_bench

    script = "driver"
    stderr = (
        "Elapsed (wall clock) time: 0:01.00\n"
        "Maximum resident set size (kbytes): 4096\n"
        '__FASTMOB_CPP_BENCH__={"elapsed_seconds": 0.25, "rss_before_kb": 1000, "peak_rss_kb": 3048}\n'
    )
    monkeypatch.setattr(process_bench, "subprocess", SimpleNamespace(
        run=lambda *args, **kwargs: SimpleNamespace(returncode=0, stderr=stderr),
    ))
    result = process_bench.bench_process("t", [sys.executable, str(script)], iterations=2, timeout=30, log=lambda _m: None)
    assert result["status"] == "ok" and result["memory_method"] == "vmhwm_reset_in_driver"
    assert result["operation_average_seconds"] == 0.25
    assert result["operation_memory_mb"] == 2.0  # (3048 - 1000) kB
    assert result["average_seconds"] > 0  # whole-process time is recorded separately
