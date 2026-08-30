import json
import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).with_name("plot_benchmarks.py")
_SPEC = importlib.util.spec_from_file_location("plot_benchmarks", _SCRIPT)
plot_benchmarks = importlib.util.module_from_spec(_SPEC)
assert _SPEC.loader is not None
_SPEC.loader.exec_module(plot_benchmarks)

architecture_label = plot_benchmarks.architecture_label
finite_positive = plot_benchmarks.finite_positive
load_json_rows = plot_benchmarks.load_json_rows
load_rows = plot_benchmarks.load_rows
plot_preprocessing_largest_case = plot_benchmarks.plot_preprocessing_largest_case


def test_architecture_label_uses_recorded_cpu_metadata():
    assert architecture_label({"cpu_model": "AMD Ryzen 9 9950X3D", "cpu_cores": 32}) == "AMD Ryzen 9 9950X3D (32c)"


def test_finite_positive_rejects_log_axis_invalid_values():
    assert finite_positive(2) == 2.0
    assert finite_positive(0) is None
    assert finite_positive(-1) is None
    assert finite_positive("n/a") is None


def test_load_json_rows_extracts_runtime_and_memory(tmp_path: Path):
    root = tmp_path / "py313_cpu"
    root.mkdir()
    path = root / "results.json"
    path.write_text(json.dumps({
        "cpu_model": "Intel Xeon Silver 4316",
        "cpu_cores": 40,
        "results": [{
            "library": "fastmob", "backend": "polars", "operation": "filter",
            "size": 1000000, "average_seconds": 2.5,
            "operation_memory_mb": 128.0, "status": "ok",
        }],
    }))
    rows = load_json_rows(path, root)
    assert rows[0]["cpu"] == "Intel Xeon Silver 4316 (40c)"
    assert rows[0]["series"] == "Intel Xeon Silver 4316 (40c) / fastmob polars"
    assert rows[0]["runtime"] == 2.5
    assert rows[0]["memory"] == 128.0


def test_load_rows_reads_wide_social_csv(tmp_path: Path):
    root = tmp_path / "legacy"
    root.mkdir()
    (root / "social.csv").write_text("size,fastmob_pandas_seconds,fastmob_polars_seconds\n1M,2.0,1.0\n")
    rows = load_rows("social_recast", [root])
    assert {row["series"] for row in rows} == {"Unknown CPU / fastmob pandas", "Unknown CPU / fastmob polars"}
    assert sorted(row["runtime"] for row in rows) == [1.0, 2.0]


def test_preprocessing_largest_case_is_single_figure(tmp_path: Path):
    rows = [
        {"operation": "filter", "scale": "1M", "series": "CPU / fastmob pandas", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 1.0, "memory": 2.0},
        {"operation": "filter", "scale": "full", "series": "CPU / fastmob pandas", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 3.0, "memory": 4.0},
        {"operation": "simplify", "scale": "full", "series": "CPU / fastmob pandas", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 5.0, "memory": 6.0},
    ]
    output = tmp_path / "preprocessing.pdf"
    assert plot_preprocessing_largest_case(rows, output, "runtime")
    assert output.exists()
