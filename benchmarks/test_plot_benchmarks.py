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
plot_measures_largest_case = plot_benchmarks.plot_measures_largest_case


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


def test_measures_plot_filters_fastmob_only_and_writes_pdf(tmp_path: Path):
    rows = [
        {"operation": "distance_straight_line", "scale": "1M", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 1.0, "memory": 2.0},
        {"operation": "distance_straight_line", "scale": "full", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 3.0, "memory": 4.0},
        {"operation": "distance_straight_line", "scale": "full", "library": "skmob", "backend": None, "cpu": "CPU", "runtime": 5.0, "memory": 6.0},
        {"operation": "work_location", "scale": "full", "library": "fastmob", "backend": "pandas", "cpu": "CPU", "runtime": 7.0, "memory": 8.0},
    ]
    output = tmp_path / "individual.pdf"
    assert plot_measures_largest_case(rows, output, "runtime", "individual")
    assert output.exists() and output.stat().st_size > 0


def test_load_rows_recognizes_archived_comparison_checkpoint(tmp_path: Path):
    root = tmp_path / "py313_cpu"
    archive = root / "checkpoints_pre_u32_migration_20260814"
    archive.mkdir(parents=True)
    path = archive / "measures_humobi_jump_lengths.json"
    path.write_text(json.dumps({
        "library": "humobi", "name": "jump_lengths", "rows": 4000000,
        "average_seconds": 2.5, "operation_memory_mb": 128.0,
        "times_seconds": [2.4, 2.5, 2.6], "status": "ok",
    }))
    rows = load_json_rows(path, root)
    assert rows[0]["library"] == "humobi"
    assert rows[0]["operation"] == "jump_lengths"
    assert rows[0]["scale"] == "4000000"


def test_measure_groups_cover_original_comparable_table():
    expected = {
        "distance_straight_line", "home_location", "work_location", "k_radius_of_gyration",
        "radius_of_gyration", "max_distance_from_home", "maximum_distance", "number_of_locations",
        "number_of_visits", "waiting_times", "random_entropy", "real_entropy", "uncorrelated_entropy",
        "trajectory_entropy", "trajectory_predictability", "location_frequency", "frequency_rank",
        "recency_rank", "individual_mobility_network", "regularity", "mean_square_displacement",
        "visits_per_location", "homes_per_location", "visits_per_time_unit", "random_location_entropy",
        "uncorrelated_location_entropy", "od_matrix",
    }
    grouped = {
        operation
        for groups in plot_benchmarks.MEASURES_GROUPS.values()
        for _, operations in groups
        for operation in operations
    }
    assert expected <= grouped
