"""End-to-end tests for the four MoveTK ``run_benchmarks.py`` runners.

The C++ drivers are not built in CI, so each runner is pointed at a directory of fake driver executables (python
scripts) that print the ``__FASTMOB_CPP_BENCH__=`` probe the real drivers emit. Everything else is the real code path:
``_common.process_bench`` (warm-up + ``/usr/bin/time -v`` runs), the command construction, the result JSONs.
The runners' ``HERE`` is redirected to ``tmp_path`` so no results are written into the repository.
"""

from __future__ import annotations

import json
import stat
import sys
from pathlib import Path

import pytest

from tests.e2e_helpers import load_module

pytestmark = pytest.mark.skipif(not Path("/usr/bin/time").exists(), reason="GNU time (/usr/bin/time) is required by process_bench")

PROBE = {"elapsed_seconds": 0.25, "peak_rss_kb": 5120, "rss_before_kb": 1024}
DRIVER = '''#!{python}
import json, os, sys
with open({log!r}, "a") as f:
    f.write(json.dumps({{"driver": os.path.basename(sys.argv[0]), "argv": sys.argv[1:], "openblas": os.environ.get("OPENBLAS_NUM_THREADS")}}) + "\\n")
if {instrumented!r}:
    sys.stderr.write("__FASTMOB_CPP_BENCH__=" + json.dumps({probe!r}) + "\\n")
'''


def _fake_drivers(directory: Path, log: Path, instrumented: set[str], names: list[str]) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    for name in names:
        path = directory / name
        path.write_text(DRIVER.format(python=sys.executable, log=str(log), instrumented=name in instrumented, probe=PROBE), encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return directory


def _calls(log: Path) -> list[dict]:
    return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]


def _results(root: Path) -> dict[str, dict]:
    files = sorted((root / "results").glob("*/*.json"))
    assert files, f"no result JSON under {root / 'results'}"
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in files}


def _assert_driver_result(result: dict, *, instrumented: bool, iterations: int = 1) -> None:
    assert result["status"] == "ok" and result["iterations"] == iterations == len(result["runs"])
    assert result["warmup_run"] is True and result["average_seconds"] > 0 and result["average_max_rss_kb"] > 0
    assert result["times_seconds"] == [r["elapsed_seconds"] for r in result["runs"]]
    assert result["metadata"]["method"] == "gnu_time_v_average_plus_in_driver_probe"
    if instrumented:  # operation-only view comes from the in-driver probe, not from whole-process numbers
        assert result["measurement_scope"] == "end_to_end_and_operation"
        assert result["operation_average_seconds"] == PROBE["elapsed_seconds"]
        assert result["operation_memory_mb"] == pytest.approx((PROBE["peak_rss_kb"] - PROBE["rss_before_kb"]) / 1024)
        assert result["memory_method"] == "vmhwm_reset_in_driver"
    else:
        assert result["measurement_scope"] == "end_to_end" and "operation_memory_mb" not in result
        assert result["memory_method"] == "gnu_time_whole_process"


def _csv(path: Path, rows: str = "a,b\n1,2\n") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(rows, encoding="utf-8")
    return path


@pytest.mark.parametrize(
    "relative, drivers, instrumented",
    [
        ("outliers", ["outliers_baseline", "outliers_greedy", "outliers_zheng"], {"outliers_greedy"}),
        ("simplify", ["simplify_baseline", "simplify_douglas_peucker", "simplify_chan_chin", "simplify_imai_iri"], {"simplify_imai_iri"}),
    ],
)
def test_single_file_movetk_runners(relative, drivers, instrumented, tmp_path, monkeypatch):
    mod = load_module(f"benchmarks/{relative}/movetk_cpp/run_benchmarks.py", f"e2e_movetk_{relative}")
    log = tmp_path / "calls.jsonl"
    data = _csv(tmp_path / "geolife_4M.csv")
    monkeypatch.setattr(mod, "HERE", tmp_path)
    monkeypatch.setattr(mod, "DATA", data)
    monkeypatch.setattr(mod, "MOVETK_BUILD", _fake_drivers(tmp_path / "build", log, instrumented, drivers))
    monkeypatch.setattr(mod, "ITERATIONS", 1)
    monkeypatch.setattr(mod, "FASTMOB_PYTHON", Path(sys.executable))

    assert mod.main() == 0

    results = _results(tmp_path)
    movetk = {k: v for k, v in results.items() if k.startswith("movetk_")}
    assert len(movetk) == len(drivers)
    for label, result in movetk.items():
        _assert_driver_result(result, instrumented=any(d.split("_", 1)[1] in label for d in instrumented))
    # the python baselines read the very same file and are end-to-end only
    for label in ("fastmob_pandas_baseline", "fastmob_polars_baseline"):
        _assert_driver_result(results[label], instrumented=False)
        assert results[label]["command"][-1] == str(data)
    # every MoveTK driver was called (warm-up + 1 run) on the same CSV; algorithm drivers got a scratch output path
    calls = _calls(log)
    assert sorted({c["driver"] for c in calls}) == sorted(drivers)
    assert all(c["argv"][0] == str(data) for c in calls) and len(calls) == 2 * len(drivers)
    algorithm_calls = [c for c in calls if not c["driver"].endswith("baseline")]
    assert all(c["argv"][-1].endswith(".json") and str(tmp_path) not in c["argv"][-1] for c in algorithm_calls)  # scratch, not the repo
    assert sum(1 for r in movetk.values() if r["measurement_scope"] == "end_to_end_and_operation") == len(instrumented)


def _preprocessing_runner(tmp_path, monkeypatch):
    mod = load_module("benchmarks/preprocessing/movetk_cpp/run_benchmarks.py", "e2e_movetk_preprocessing")
    log = tmp_path / "calls.jsonl"
    a, b = _csv(tmp_path / "trajectory_a.csv"), _csv(tmp_path / "trajectory_b.csv")
    drivers = ["distance_baseline", "distance_frechet", "distance_hausdorff"]
    monkeypatch.setattr(mod, "HERE", tmp_path)
    monkeypatch.setattr(mod, "TRAJ_A", a)
    monkeypatch.setattr(mod, "TRAJ_B", b)
    monkeypatch.setattr(mod, "MOVETK_BUILD", _fake_drivers(tmp_path / "build", log, {"distance_frechet"}, drivers))
    monkeypatch.setattr(mod, "ITERATIONS", 1)
    monkeypatch.setattr(mod, "FASTMOB_PYTHON", Path(sys.executable))
    monkeypatch.delenv("OPENBLAS_NUM_THREADS", raising=False)
    monkeypatch.delenv("OMP_NUM_THREADS", raising=False)
    return mod, log, a, b


def test_preprocessing_movetk_runner_end_to_end(tmp_path, monkeypatch):
    mod, log, a, b = _preprocessing_runner(tmp_path, monkeypatch)

    assert mod.main() == 0

    results = _results(tmp_path)
    assert set(results) == {"movetk_distance_baseline", "movetk_distance_frechet_full", "movetk_distance_hausdorff_full",
                            "fastmob_pandas_baseline", "fastmob_polars_baseline"}
    _assert_driver_result(results["movetk_distance_frechet_full"], instrumented=True)
    _assert_driver_result(results["movetk_distance_baseline"], instrumented=False)
    _assert_driver_result(results["fastmob_polars_baseline"], instrumented=False)
    assert results["movetk_distance_baseline"]["metadata"]["env_overrides"] == {"OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
    assert {c["argv"][0] for c in _calls(log)} == {str(a)} and {c["argv"][1] for c in _calls(log)} == {str(b)}


@pytest.mark.xfail(strict=True, reason="BUG benchmarks/preprocessing/movetk_cpp/run_benchmarks.py:84: SINGLE_THREADED_ENV is defined "
                   "(and recorded in metadata) but never passed to process_bench.bench_process, so the MoveTK drivers run with OpenBLAS's "
                   "machine-wide thread pool; process_bench._run_once has no env parameter")
def test_preprocessing_movetk_drivers_really_run_with_blas_threads_pinned(tmp_path, monkeypatch):
    mod, log, _, _ = _preprocessing_runner(tmp_path, monkeypatch)
    assert mod.main() == 0
    assert {c["openblas"] for c in _calls(log)} == {"1"}


def test_jump_lengths_movetk_runner_takes_sizes_and_output_dir(tmp_path, monkeypatch):
    mod = load_module("benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py", "e2e_movetk_jump_lengths")
    log = tmp_path / "calls.jsonl"
    data_dir = tmp_path / "data"
    _csv(data_dir / "brightkite_sorted_1k.csv")
    _csv(data_dir / "brightkite_sorted_10k.csv")
    monkeypatch.setattr(mod, "DATA_DIR", data_dir)
    monkeypatch.setattr(mod, "MOVETK_BUILD", _fake_drivers(tmp_path / "build", log, {"jump_lengths_bench"}, ["jump_lengths_baseline", "jump_lengths_bench"]))
    out = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["run_benchmarks.py", "--sizes", "1k", "10k", "--iterations", "1", "--output-dir", str(out)])

    assert mod.main() == 0

    results = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(out.glob("*.json"))}
    assert set(results) == {f"movetk_jump_lengths_{kind}_{size}" for kind in ("baseline", "bench") for size in ("1k", "10k")}
    for label, result in results.items():
        _assert_driver_result(result, instrumented="_bench_" in label)
        assert result["metadata"]["data_dir"] == str(data_dir)
    assert {Path(c["argv"][0]).name for c in _calls(log)} == {"brightkite_sorted_1k.csv", "brightkite_sorted_10k.csv"}


def test_movetk_runner_reports_a_failing_driver_without_a_number(tmp_path, monkeypatch):
    mod = load_module("benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py", "e2e_movetk_jump_lengths2")
    build = tmp_path / "build"
    build.mkdir()
    for name in ("jump_lengths_baseline", "jump_lengths_bench"):
        script = build / name
        script.write_text(f"#!{sys.executable}\nimport sys\nsys.stderr.write('boom')\nsys.exit(3)\n", encoding="utf-8")
        script.chmod(0o755)
    _csv(tmp_path / "brightkite_sorted_1k.csv")
    monkeypatch.setattr(mod, "DATA_DIR", tmp_path)
    monkeypatch.setattr(mod, "MOVETK_BUILD", build)
    monkeypatch.setattr(sys, "argv", ["run_benchmarks.py", "--sizes", "1k", "--iterations", "1", "--output-dir", str(tmp_path / "out")])

    assert mod.main() == 0
    result = json.loads((tmp_path / "out" / "movetk_jump_lengths_bench_1k.json").read_text(encoding="utf-8"))
    assert result["status"] == "error" and "average_seconds" not in result and "operation_memory_mb" not in result
    assert result["runs"][-1]["returncode"] == 3 and "boom" in result["runs"][-1]["stderr_tail"]
