"""Offline tests for the network suite.

The real cases need a live Overture Maps query, Docker/OSRM and R, none of which exist in CI. What can run offline is
tested for real: the cold single-call measurement helper, the orchestration (reuse / stale / error-recording) against a
fake transbigdata interpreter with every other case pre-checkpointed, extrapolation and table rendering.
"""

from __future__ import annotations

import json
import re
import sys

import pytest

from tests.e2e_helpers import assert_no_full_sentinel, load_module

FAKE_TBD = '''#!{python}
import json, sys
argv = sys.argv[1:]
op = argv[argv.index("--operation") + 1]
n = int(argv[argv.index("--n") + 1])
if op == "routes":
    sys.stderr.write("fake failure for routes")
    sys.exit(1)
print({marker!r} + json.dumps({{"status": "ok", "n_pairs": n, "average_seconds": 3.0, "average_peak_memory_mb": 7.0,
                              "memory_method": "vmhwm_reset", "times_seconds": [3.0]}}))
'''


@pytest.fixture()
def net():
    return load_module("benchmarks/network/run_table_benchmarks.py", "e2e_network")


def _ok(**fields):
    return {"status": "ok", "average_seconds": 1.5, "average_peak_memory_mb": 20.0, "memory_method": "vmhwm_reset",
            "threads": "default", **fields}


def test_cold_single_call_helper_records_first_call_time_and_real_memory(net):
    blocks = []

    def allocate():
        blocks.append(bytearray(64 * 1024 * 1024))  # 64 MB, touched
        blocks[-1][::4096] = b"x" * len(blocks[-1][::4096])
        return list(range(10))

    result = net._timed_and_peak_rss(allocate, iterations=2, summarize=lambda value: {"n_out": len(value)})

    assert result["status"] == "ok" and result["cold_single_call"] is True and result["warmup_seconds"] is None
    assert result["iterations_completed"] == len(result["times_seconds"]) == 2
    assert result["average_seconds"] == sum(result["times_seconds"]) / 2
    assert result["memory_method"] == "vmhwm_reset" and result["n_out"] == 10
    # the memory-measured call is the FIRST call (not a warm-up): it allocated the 64 MB; the helper never clamps
    assert result["operation_memory_mb"] >= 48 and result["operation_memory_mb"] == result["average_peak_memory_mb"]
    assert result["gross_max_rss_mb"] >= result["operation_memory_mb"]


def test_extrapolation_is_a_marked_two_point_linear_projection(net):
    small = {"status": "ok", "n_pairs": 1_000, "average_seconds": 2.0, "average_peak_memory_mb": 10.0}
    large = {"status": "ok", "n_pairs": 10_000, "average_seconds": 11.0, "average_peak_memory_mb": 10.0}

    # fixed 1.0 s + 0.001 s/query -> 101 s at 100,000; memory is flat
    assert net.extrapolate_pair(small, large, 100_000) == "~101.00 / ~10.00"
    assert net.extrapolate_pair(small, {**large, "status": "timeout"}, 100_000) == "n/a"
    assert net.extrapolate_pair(None, large, 100_000) == "n/a"
    assert net.extrapolate_pair(small, small, 100_000) == "n/a"  # same n twice: no slope


def test_cases_cover_the_documented_grid(net):
    cases = net.build_cases()
    kinds = {}
    for case in cases:
        kinds.setdefault(case.kind, []).append(case.key)
    assert len(kinds["fastmob_build"]) == len(kinds["osrm_build"]) == len(net.BBOX_TIERS) == 3
    assert len(kinds["fastmob_points"]) == 12 and len(kinds["transbigdata_points"]) == 4 and len(kinds["stplanr_points"]) == 6
    assert len({c.key for c in cases}) == len(cases)


def test_suite_reuses_current_checkpoints_records_failures_and_remeasures_stale(net, tmp_path, monkeypatch, capsys):
    out = tmp_path / "out"
    ckdir = out / "checkpoints"
    ckdir.mkdir(parents=True)
    fake = tmp_path / "tbdvenv" / "bin" / "python"
    fake.parent.mkdir(parents=True)
    fake.write_text(FAKE_TBD.format(python=sys.executable, marker=net.RESULT_MARKER), encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("TRANSBIGDATA_PYTHON", str(fake))
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)

    missing = {"transbigdata_points_distances_1000", "transbigdata_points_routes_1000"}  # to be measured by the fake
    stale = "transbigdata_points_distances_10000"  # current-looking except for the missing memory_method
    for case in net.build_cases():
        if case.key in missing:
            continue
        payload = _ok(n_pairs=case.n)
        if case.key == stale:
            del payload["memory_method"]
            payload["average_seconds"] = 123.0
        (ckdir / f"{case.key}.json").write_text(json.dumps(payload), encoding="utf-8")

    assert net.main(["--output-dir", str(out)]) == 0
    log = capsys.readouterr().out

    assert log.count("reused ") == len(net.build_cases()) - 3
    assert "stale checkpoint" in log and stale in log
    measured = json.loads((ckdir / "transbigdata_points_distances_1000.json").read_text(encoding="utf-8"))
    assert measured["status"] == "ok" and measured["average_seconds"] == 3.0 and measured["threads"] == "default"
    assert measured["host"]["cpu_model"] and measured["host"]["logical_cores"] >= 1
    # the failing child is recorded as an error with its stderr, the sweep carries on
    failed = json.loads((ckdir / "transbigdata_points_routes_1000.json").read_text(encoding="utf-8"))
    assert failed["status"] == "error" and "fake failure for routes" in failed["reason"]
    remeasured = json.loads((ckdir / f"{stale}.json").read_text(encoding="utf-8"))
    assert remeasured["average_seconds"] == 3.0 and remeasured["memory_method"] == "vmhwm_reset"

    rows = json.loads((out / "tables" / "network_table.json").read_text(encoding="utf-8"))["rows"]
    distances = {r["scale"]: r["transbigdata"] for r in rows if r["operation"] == "Compute Network Distances"}
    assert distances["10,000 OD pairs"] == "3.00 / 7.00"  # the re-measured stale checkpoint, not the planted 123 s
    # the 1,000-pair point is measured by the fake; beyond the measured range (100k, 1M) the cell is a marked projection
    assert distances["100,000 OD pairs"] == distances["1,000,000 OD pairs"] == "~3.00 / ~7.00"
    routes = {r["scale"]: r["transbigdata"] for r in rows if r["operation"] == "Route Geometry"}
    assert routes["1,000 queries"] == "error"  # a failed case never shows a number
    tex = (out / "tables" / "network_table.tex").read_text(encoding="utf-8")
    assert r"\begin{tabular}" in tex
    assert_no_full_sentinel(tex)


def test_threads_one_selects_the_threads1_directory(net):
    assert net.get_default_output_dir("1").name.endswith("_threads1")
    assert not net.get_default_output_dir("default").name.endswith("_threads1")


def test_tables_from_only_renders_and_marks_missing_cases_na(net, tmp_path):
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "checkpoints" / "fastmob_points_snap_10000.json").write_text(json.dumps(_ok(average_seconds=0.25, average_peak_memory_mb=5.5)), encoding="utf-8")

    assert net.main(["--tables-from", str(tmp_path)]) == 0

    rows = json.loads((tmp_path / "tables" / "network_table.json").read_text(encoding="utf-8"))["rows"]
    snap = {r["scale"]: r["fastmob"] for r in rows if r["operation"] == "Snap Locations to Graph"}
    assert snap["10,000 GPS points"] == "0.25 / 5.50" and snap["100,000 GPS points"] == "n/a"
    assert not list(tmp_path.glob("checkpoints/*_1.json"))


@pytest.mark.xfail(strict=True, reason="BUG benchmarks/network/run_table_benchmarks.py:745-746 metric_pair prints the placeholder "
                   "'X.XX' when an ok checkpoint lacks seconds or MB; the table legend says n/a")
def test_network_table_never_prints_the_x_placeholder(net):
    cell = net.metric_pair({"status": "ok", "average_seconds": 1.0})
    assert not re.search(r"X\.XX", cell), cell
