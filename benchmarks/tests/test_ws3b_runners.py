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


def test_generative_models_suite_runs_fastmob_on_synthetic_inputs(tmp_path, monkeypatch):
    from benchmarks.generative_models import speed_suite

    from benchmarks._common import measure
    from tests.e2e_helpers import stub_clock

    stub_clock(monkeypatch, measure)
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


def test_generative_models_skmob_is_skipped_when_absent(monkeypatch):
    from benchmarks.generative_models import speed_suite, synthetic_inputs

    for module in ("skmob", "skmob.models.gravity", "skmob.models.radiation", "skmob.models.markov_diary_generator",
                   "skmob.models.epr", "skmob.models.geosim", "skmob.models.sts_epr"):
        monkeypatch.setitem(sys.modules, module, None)  # simulate skmob not installed
    tessellation, diary = synthetic_inputs.load_model_inputs(n_rows=500)
    result = speed_suite.benchmark_model(speed_suite.MODEL_BENCHMARKS[0], "skmob", tessellation, diary, iterations=1, sleep_seconds=0)
    assert result["status"] == "skipped"


def test_generative_table_ignores_payloads_from_other_inputs(tmp_path, capsys):
    import json

    mod = _load("benchmarks/generative_models/run_table_benchmarks.py", "ws3b_gen_table")
    old = tmp_path / "old.json"
    old.write_text(json.dumps({"metadata": {"input_type": "cached_skmob_model_reference"}, "results": [{"size": 12, "metrics": {}}]}))
    new = tmp_path / "new.json"
    new.write_text(json.dumps({"metadata": {"input_type": "synthetic_seeded"}, "results": [{"size": 12, "metrics": {"epr": {}}}]}))
    assert mod.load_synthetic_json(old) is None
    assert "ignoring" in capsys.readouterr().out
    assert mod.load_synthetic_json(new) is not None


def test_synthetic_diary_matches_reference_shape():
    from benchmarks.generative_models import synthetic_inputs as syn

    diary = syn.make_diary_training()
    assert diary.uid.nunique() == 2 and 200_000 < len(diary) < 230_000
    assert diary.cluster.nunique() == 89
    assert 0.90 < (diary.cluster == 0).mean() < 0.95
    assert (diary.datetime.max() - diary.datetime.min()).days > 140


def test_synthetic_model_inputs_are_deterministic_and_schema_stable():
    from benchmarks.generative_models import synthetic_inputs as syn

    t1, d1 = syn.load_model_inputs(n_rows=500)
    t2, d2 = syn.load_model_inputs(n_rows=500)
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


def test_preprocessing_mixed_sizes_rank_full_as_largest(tmp_path):
    mod = _load("benchmarks/preprocessing/run_table_benchmarks.py", "ws3b_preprocessing_mixed")
    results = [
        _ok(library="fastmob", backend=backend, operation="filter", size=size, order="raw")
        for backend in ("pandas", "polars")
        for size in (100, FULL_SIZE)
    ]
    assert mod.select_largest_size(results) == FULL_SIZE
    mod.write_tables({"results": results}, tmp_path)
    assert "on the full dataset" in (tmp_path / "preprocessing_table.tex").read_text()


def test_measures_checkpoint_requires_matching_size(tmp_path):
    import argparse
    import json

    mod = _load("benchmarks/measures/run_table_benchmarks.py", "ws3b_measures_ckpt")
    data = tmp_path / "brightkite_sorted_4M.csv"
    data.write_text("user,check-in_time,latitude,longitude,location_id\n" + "".join(f"{i},2009-01-01T00:00:00Z,1.0,2.0,x\n" for i in range(5)))
    case = mod.Case("fastmob", "jump_lengths", "pandas", "sorted")
    ckpt = tmp_path / "c.json"
    ckpt.write_text(json.dumps({"data_order": "sorted_file", "memory_method": "vmhwm_reset", "threads": "default",
                                "fresh_input_per_call": True, "size": 100}))
    args = argparse.Namespace(data_path=data, size=100, threads="default", no_fresh_input=False)
    assert mod.checkpoint_is_current(ckpt, case, args)
    args.size = FULL_SIZE
    assert not mod.checkpoint_is_current(ckpt, case, args)  # different size -> rerun


def test_measures_tables_from_synthetic_payload(tmp_path):
    mod = _load("benchmarks/measures/run_table_benchmarks.py", "ws3b_measures_tables")
    rows = []
    for name, libs in (("jump_lengths", ["skmob", "humobi"]), ("radius_of_gyration", ["skmob"]), ("diversity", [])):
        for backend in ("pandas", "polars"):
            rows.append(_ok(library="fastmob", backend=backend, name=name, order="raw", output_digest={"kind": "table", "rows": 1}))
        for lib in libs:
            rows.append(_ok(library=lib, backend=None, name=name, order="raw", output_digest={"kind": "table", "rows": 2 if lib == "humobi" else 1}))
    rows.append({"library": "skmob", "backend": None, "name": "jump_lengths", "order": "raw", "status": "timeout"})
    mod.write_tables({"results": rows}, tmp_path)
    names = {p.name for p in tmp_path.iterdir()}
    assert {"measures_comparable_table.tex", "measures_fastmob_only_table.tex", "measures_jump_lengths_table.tex"} <= names
    assert ">timeout" in (tmp_path / "measures_jump_lengths_table.tex").read_text()
    assert "radius" in (tmp_path / "measures_comparable_table.tex").read_text()
    assert "/ 12.0*" in (tmp_path / "measures_jump_lengths_table.tex").read_text()  # humobi row count differs
    _assert_no_full_sentinel(tmp_path)


def test_no_renamed_copies_of_shared_helpers_in_touched_files():
    """Heuristic: private re-implementations (any function name) are recognisable by their bodies."""
    touched = [
        path
        for pattern in ("generative_models/*.py", "measures/*.py", "mobility_laws/*.py", "social_recast/*.py", "stvd_emd/*.py",
                        "next_location/*.py", "trajectory_hierarchy/*.py", "jump_lengths/*.py", "network/run_table_benchmarks.py",
                        "preprocessing/run_table_benchmarks.py", "*/movetk_cpp/run_benchmarks.py")
        for path in (REPO_ROOT / "benchmarks").glob(pattern)
        if path.name != "test_plot_comparison.py"
    ]
    assert len(touched) > 20
    forbidden = ('.replace("&"', "/proc/cpuinfo", "csv.DictWriter", "\\begin{table}[htbp]")
    for path in touched:
        text = path.read_text(encoding="utf-8")
        for needle in forbidden:
            if needle == "\\begin{table}[htbp]" and path.name in {"run_table_benchmarks.py", "analyze_results.py"} and path.parent.name in {"network", "generative_models", "next_location", "trajectory_hierarchy"}:
                continue  # bespoke grouped layouts (documented)
            assert needle not in text, f"{path.relative_to(REPO_ROOT)} contains {needle!r}"
        tree = ast.parse(text)
        defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
        assert not defined & SHARED_NAMES, path
