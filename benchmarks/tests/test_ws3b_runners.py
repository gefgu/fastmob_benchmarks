"""Regression tests for the runner cleanup: no ``-1`` sizes in table captions/CSVs, measures' Indexed fallback,
the generative-models suite on synthetic inputs, and no private copies of the shared helpers."""

from __future__ import annotations

import ast
import importlib.util
import re
import shutil
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.output import FULL_SIZE  # noqa: E402


def _load(relative: str, name: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _assert_no_full_sentinel(directory: Path) -> str:
    """Every .tex/.csv under ``directory`` has no ``-1`` size: captions say "full", not "at -1 rows"."""
    texts = [path.read_text(encoding="utf-8") for path in sorted(directory.rglob("*")) if path.suffix in {".tex", ".csv"}]
    assert texts, f"no table written under {directory}"
    joined = "\n".join(texts)
    assert not re.search(r"(^|[^\d.])-1(\s|\\|,|$)", joined, re.MULTILINE), joined
    assert "at -1" not in joined
    return joined


def _ok(**fields):
    return {"status": "ok", "average_seconds": 0.5, "operation_memory_mb": 12.0, "output_digest": None, **fields}


def test_preprocessing_tables_print_full_not_minus_one(tmp_path):
    mod = _load("benchmarks/preprocessing/run_table_benchmarks.py", "ws3b_preprocessing")
    results = []
    for order in ("raw", "sorted"):
        for backend in ("pandas", "polars"):
            results.append(_ok(library="fastmob", backend=backend, operation="filter", size=FULL_SIZE, order=order))
        results.append(_ok(library="skmob", backend=None, operation="filter", size=FULL_SIZE, order=order))
    mod.write_tables({"results": results}, tmp_path)
    text = _assert_no_full_sentinel(tmp_path)
    assert "on the full dataset" in text


def test_mobility_laws_tables_print_full_not_minus_one(tmp_path):
    mod = _load("benchmarks/mobility_laws/run_table_benchmarks.py", "ws3b_mobility_laws")
    rows = [
        _ok(law="daily_lognormal", backend=backend, size=size)
        for backend in ("pandas", "polars")
        for size in (100_000, FULL_SIZE)
    ]
    mod.write_tables({"results": rows}, tmp_path)
    text = _assert_no_full_sentinel(tmp_path)
    assert "full" in text


def test_social_recast_tables_print_full_not_minus_one(tmp_path):
    mod = _load("benchmarks/social_recast/run_recast_benchmark.py", "ws3b_social_recast")
    rows = [_ok(backend=backend, rows=size) for backend in ("pandas", "polars") for size in (100_000, FULL_SIZE)]
    mod.write_recast_tables(rows, tmp_path)
    text = _assert_no_full_sentinel(tmp_path)
    assert "full" in text


def test_measures_indexed_order_shuffles_head_when_no_unsorted_slice_exists(tmp_path):
    mod = _load("benchmarks/measures/run_table_benchmarks.py", "ws3b_measures")
    sorted_csv = tmp_path / "brightkite_sorted_1M.csv"
    sorted_csv.write_text("user,check-in_time,latitude,longitude,location_id\n" + "".join(f"{i % 3},2009-01-0{1 + i % 5}T00:00:00Z,1.0,2.0,x{i}\n" for i in range(20)))
    # sub-full size, no brightkite_unsorted_1M.csv: seeded shuffle of the sorted head instead of an error
    assert mod.resolve_ordered_input(sorted_csv, "raw", 10) == (sorted_csv, True)
    assert mod.resolve_ordered_input(sorted_csv, "sorted", 10) == (sorted_csv, False)
    # at full size the genuinely unsorted file is required, and the error says how to build it
    with pytest.raises(FileNotFoundError, match="build_derived_data.py"):
        mod.resolve_ordered_input(sorted_csv, "raw", FULL_SIZE)
    shutil.copy(sorted_csv, tmp_path / "brightkite_unsorted_1M.csv")
    assert mod.resolve_ordered_input(sorted_csv, "raw", FULL_SIZE) == (tmp_path / "brightkite_unsorted_1M.csv", False)


def test_generative_models_suite_runs_fastmob_on_synthetic_inputs(tmp_path):
    pytest.importorskip("fastmob.models")
    from benchmarks.generative_models import speed_suite

    out = tmp_path / "gen"
    assert speed_suite.main(
        ["--library", "fastmob", "--iterations", "1", "--sleep", "0", "--n-agents", "2", "--n-locations", "12",
         "--metrics", "gravity_flows", "markov_diary", "epr", "--output-dir", str(out)]
    ) == 0
    import json

    payload = json.loads((out / "fastmob_models_speed.json").read_text())
    statuses = {name: metric["status"] for case in payload["results"] for name, metric in case["metrics"].items()}
    assert statuses == {"gravity_flows": "ok", "markov_diary": "ok", "epr": "ok"}
    assert payload["metadata"]["input_type"] == "synthetic_seeded"


def test_generative_models_skmob_is_skipped_when_absent():
    if importlib.util.find_spec("skmob") is not None:
        pytest.skip("skmob installed; nothing is skipped")
    from benchmarks.generative_models import speed_suite

    with pytest.raises(ImportError):
        speed_suite.import_model_classes("skmob")  # the caller turns this into a per-metric "skipped" row


def test_synthetic_model_inputs_are_deterministic_and_schema_stable():
    from benchmarks.generative_models import synthetic_inputs as syn

    t1, d1 = syn.load_model_inputs()
    t2, d2 = syn.load_model_inputs()
    assert t1.equals(t2) and d1.equals(d2)
    assert list(t1.columns) == ["tile_id", "lat", "lng", "population", "tot_outflow"]
    assert list(d1.columns) == ["uid", "datetime", "cluster"]


def test_plot_all_suites_without_results_exits_zero(tmp_path, monkeypatch, capsys):
    import benchmarks.plot_benchmarks as plot

    monkeypatch.setattr(plot, "ROOT", tmp_path)  # fresh clone: no benchmarks/<suite>/results anywhere
    assert plot.main(["--suite", "all"]) == 0
    assert "no results for preprocessing; skipped" in capsys.readouterr().out


OWNED_RUNNERS = [
    "benchmarks/preprocessing/run_table_benchmarks.py",
    "benchmarks/measures/run_table_benchmarks.py",
    "benchmarks/mobility_laws/run_table_benchmarks.py",
    "benchmarks/network/run_table_benchmarks.py",
    "benchmarks/generative_models/run_table_benchmarks.py",
    "benchmarks/generative_models/speed_suite.py",
    "benchmarks/social_recast/run_recast_benchmark.py",
    "benchmarks/next_location/analyze_results.py",
    "benchmarks/outliers/movetk_cpp/run_benchmarks.py",
    "benchmarks/simplify/movetk_cpp/run_benchmarks.py",
    "benchmarks/preprocessing/movetk_cpp/run_benchmarks.py",
]
SHARED_NAMES = {
    "tex_escape", "write_latex_table", "write_csv_rows", "detect_cpu_info", "build_env_slug", "cpu_slug",
    "atomic_write_json", "write_json", "size_label", "case_size_label", "fmt_seconds", "fmt_memory", "fmt_pair", "fmt_speedup",
}


@pytest.mark.parametrize("relative", OWNED_RUNNERS)
def test_runners_do_not_redefine_shared_helpers(relative):
    tree = ast.parse((REPO_ROOT / relative).read_text(encoding="utf-8"))
    defined = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert not defined & SHARED_NAMES


def test_no_placeholder_table_names_or_personal_paths_in_runners():
    for relative in OWNED_RUNNERS:
        text = (REPO_ROOT / relative).read_text(encoding="utf-8")
        assert "placeholder" not in text, relative
        assert "/mnt/raid5" not in text and "/home/gustavo" not in text, relative
        assert "FASTMOB_ROOT" not in text, relative
