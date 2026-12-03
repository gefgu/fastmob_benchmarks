from pathlib import Path

import pytest

from benchmarks._common import measure, metadata, runner


def test_subject_version_changes_only_its_own_checkpoint_path(tmp_path):
    old = metadata.environment_id("fastmob", "3.12.12", (("fastmob", "0.3.4"), ("polars", "1.0")))
    new = metadata.environment_id("fastmob", "3.12.12", (("fastmob", "0.3.5"), ("polars", "1.0")))
    comparator = metadata.environment_id("scikit-mobility", "3.11.15", (("scikit-mobility", "1.3"),))

    def paths(fastmob_env):
        return (
            runner.checkpoint_path(tmp_path, "fastmob", "polars", fastmob_env, "filter_g5_raw.json"),
            runner.checkpoint_path(tmp_path, "skmob", None, comparator, "filter_g5_raw.json"),
        )

    old_fastmob, old_comparator = paths(old)
    new_fastmob, new_comparator = paths(new)
    assert old_fastmob.parent.name.startswith("fastmob-0.3.4+")
    assert new_fastmob.parent.name.startswith("fastmob-0.3.5+")
    assert old_fastmob != new_fastmob
    assert old_comparator == new_comparator


def test_checkpoint_code_drift_and_iteration_change(tmp_path):
    expected = {
        "code_hash": "v1",
        "data_file_sha256": "data",
        "iterations_requested": 5,
        "threads": "default",
        "data_order": "sorted_file",
        "fresh_input_per_call": True,
        "timeout_seconds": 1800,
    }
    spark = {**expected, "status": "ok", "memory_method": "psutil_tree_peak_over_pre_call"}
    assert runner.checkpoint_state(spark, expected, "memory") == "settled"
    assert runner.checkpoint_state({**spark, "iterations_requested": 4}, expected, "speed") == "stale"
    assert runner.checkpoint_state(spark, {**expected, "code_hash": "v2"}, "speed") == "stale"
    assert runner.checkpoint_state({**spark, "memory_method": "unavailable"}, expected, "memory") == "current"

    directory = tmp_path / "checkpoints"
    path = runner.checkpoint_path(directory, "sparkmobility", None, "sparkmobility-1+abcd", "stay_g5_sorted.json")
    path.parent.mkdir(parents=True)
    path.write_text("old checkpoint")
    archived = runner.supersede_checkpoint(path, directory)
    assert not path.exists()
    assert archived.relative_to(tmp_path).parts[0] == "superseded"
    assert archived.parts[-3:] == path.parts[-3:]
    assert archived.read_text() == "old checkpoint"


def test_measurement_code_hash_excludes_reporting(tmp_path):
    shared = tmp_path / "benchmarks" / "_common"
    shared.mkdir(parents=True)
    protocol = shared / "measure.py"
    protocol.write_text("protocol v1")
    export = shared / "results_export.py"
    export.write_text("report v1")
    entry = Path("benchmarks/preprocessing/run_table_benchmarks.py")
    (tmp_path / entry).parent.mkdir()
    (tmp_path / entry).write_text("runner v1")

    original = metadata.measurement_code_hash((entry,), tmp_path)
    export.write_text("report v2")
    assert metadata.measurement_code_hash((entry,), tmp_path) == original
    protocol.write_text("protocol v2")
    assert metadata.measurement_code_hash((entry,), tmp_path) != original


@pytest.mark.parametrize(("mode", "expected_calls"), [("memory-cold", 1), ("memory", 2)])
def test_memory_mode_warmup_and_fresh_input(monkeypatch, mode, expected_calls):
    calls = []
    source = [0]

    def operation(value):
        calls.append(value)
        value.append(1)

    def fake_peak(call):
        call()
        return {"method": "vmhwm_reset"}

    monkeypatch.setattr(measure, "measure_peak_rss", fake_peak)
    result = runner.child_payload(mode, operation, input_value=source, iterations=5, packages=[])
    assert result["memory"]["method"] == "vmhwm_reset"
    assert calls == [[0, 1]] * expected_calls
    assert len({id(value) for value in calls}) == expected_calls
    assert source == [0]


def test_only_steady_memory_child_sets_jemalloc_decay(monkeypatch, tmp_path):
    interpreter = tmp_path / "env" / "bin" / "python"
    monkeypatch.setenv(runner.JEMALLOC_CONF, "dirty_decay_ms:100")
    for mode in ("run", "memory-cold", "stage"):
        assert runner.JEMALLOC_CONF not in runner.phased_child_env(interpreter, "default", mode)
    assert runner.phased_child_env(interpreter, "default", "memory")[runner.JEMALLOC_CONF] == (
        "dirty_decay_ms:0,muzzy_decay_ms:0"
    )


def test_ci_is_deterministic_and_labelled_within_process():
    summary = measure.summarize_times([1, 2, 3, 4, 5])
    assert summary["mean_ci95_seconds"] == [1.8, 4.2]
    assert summary["mean_ci_scope"] == "within-process"
    assert summary["maximum_seconds"] == 5


def test_timeout_only_keeps_completed_heartbeat_records():
    marker = measure.HEARTBEAT_MARKER
    stdout = "\n".join([
        "library logging",
        marker + '{"event":"load","seconds":7}',
        marker + '{"event":"warmup","seconds":8.25}',
        marker + '{"event":"iteration","seconds":8}',
        marker + '{"event":"iteration","seconds":',
    ])
    assert runner.timing_diagnostics({"status": "timeout", "stdout": stdout}, "default")["completed_heartbeats"] == [
        {"event": "load", "seconds": 7},
        {"event": "warmup", "seconds": 8.25},
        {"event": "iteration", "seconds": 8},
    ]


def test_gnu_time_cpu_ratio_and_single_thread_flag():
    stderr = (
        "\tUser time (seconds): 210.25\n"
        "\tSystem time (seconds): 30.25\n"
        "\tElapsed (wall clock) time (h:mm:ss or m:ss): 2:00.25\n"
    )
    row = runner.timing_diagnostics({"stderr": stderr}, "1")
    assert row["cpu_ratio"] == 2
    assert row["not_single_threaded"]
    assert runner.cpu_accounting("")["cpu_ratio"] is None


def test_only_timeouts_censor_larger_rungs_and_only_in_the_same_mode():
    rungs = ["g5", "g20", "g60", "g182"]
    oom = {"rung": "g5", "status": "error", "reason": "OOM"}
    timeout = {"rung": "g20", "status": "timeout"}
    assert runner.monotone_skip([oom, timeout], rungs, "g20") is None
    for rung in ("g60", "g182"):
        assert runner.monotone_skip([oom, timeout], rungs, rung) == {
            "status": "skipped", "reason": "censored by timeout at g20", "censored_by_rung": "g20",
        }
    memory_timeout = {"rung": "g20", "status": "ok", "memory_status": {"cold": "timeout", "steady": "ok"}}
    assert runner.monotone_skip([memory_timeout], rungs, "g60", mode="cold")["censored_by_rung"] == "g20"
    assert runner.monotone_skip([memory_timeout], rungs, "g60", mode="steady") is None
