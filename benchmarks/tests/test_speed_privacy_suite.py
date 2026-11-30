from __future__ import annotations

import json
import sys
import types
from pathlib import Path

import pytest
from benchmarks.privacy import speed_suite as suite


def test_attack_registry_contains_expected_privacy_attacks():
    assert [spec.name for spec in suite.PRIVACY_ATTACKS] == [
        "location_kl2",
        "location_sequence_kl2",
        "location_time_kl2",
        "unique_location_kl2",
        "location_frequency_kl2",
        "location_probability_kl2",
        "location_proportion_kl2",
        "home_work",
    ]
    assert [spec.class_name for spec in suite.PRIVACY_ATTACKS] == [
        "LocationAttack",
        "LocationSequenceAttack",
        "LocationTimeAttack",
        "UniqueLocationAttack",
        "LocationFrequencyAttack",
        "LocationProbabilityAttack",
        "LocationProportionAttack",
        "HomeWorkAttack",
    ]


def test_output_path_matches_library_backend_and_timing_mode(tmp_path: Path):
    assert (
        suite.build_output_path(tmp_path, "fastmob", "prebuilt_tdf", "pandas")
        == tmp_path / "fastmob_privacy_speed_pandas.json"
    )
    assert (
        suite.build_output_path(tmp_path, "fastmob", "prebuilt_tdf", "polars")
        == tmp_path / "fastmob_privacy_speed_polars.json"
    )
    assert (
        suite.build_output_path(tmp_path, "skmob", "prebuilt_tdf") == tmp_path / "skmob_privacy_speed_prebuilt_tdf.json"
    )
    assert (
        suite.build_output_path(tmp_path, "fastmob", "prebuilt_tdf", "pandas", input_order="sorted")
        == tmp_path / "fastmob_privacy_speed_sorted_pandas.json"
    )
    assert (
        suite.build_output_path(tmp_path, "skmob", "prebuilt_tdf", input_order="sorted")
        == tmp_path / "skmob_privacy_speed_sorted_prebuilt_tdf.json"
    )


def test_parse_args_defaults_to_both_fastmob_backends():
    args = suite.parse_args(["--library", "fastmob"])
    assert args.backend == "both"
    assert args.input_order == "raw"
    assert tuple(suite.concrete_backends(args)) == ("pandas", "polars")
    assert tuple(suite.concrete_input_orders(args)) == ("raw",)
    assert args.repeat_dataset == 1000


def test_parse_args_expands_both_input_orders():
    args = suite.parse_args(["--library", "fastmob", "--input-order", "both"])
    assert tuple(suite.concrete_input_orders(args)) == ("raw", "sorted")


def test_write_json_serializes_payload(tmp_path: Path):
    output_path = suite.write_json({"metadata": {"library": "fastmob"}, "results": []}, tmp_path / "result.json")

    assert output_path == tmp_path / "result.json"
    assert json.loads(output_path.read_text(encoding="utf-8")) == {
        "metadata": {"library": "fastmob"},
        "results": [],
    }


def test_repeat_privacy_toy_offsets_user_ids():
    pd = pytest.importorskip("pandas")
    df = pd.DataFrame(
        {
            "lat": [1.0, 2.0],
            "lng": [3.0, 4.0],
            "datetime": pd.to_datetime(["2020-01-01", "2020-01-02"]),
            "uid": [1, 2],
        }
    )

    repeated = suite.repeat_privacy_toy_pandas(df, 3)

    assert len(repeated) == 6
    assert repeated["uid"].tolist() == [1, 2, 3, 4, 5, 6]


def test_canonicalize_privacy_h3_cells_replaces_coordinates_with_centers():
    pytest.importorskip("h3")
    pd = pytest.importorskip("pandas")
    source = pd.DataFrame({"lat": [37.769377], "lng": [-122.388519]})

    result = suite.canonicalize_privacy_h3_cells(source)

    assert (result.loc[0, "lat"], result.loc[0, "lng"]) != (source.loc[0, "lat"], source.loc[0, "lng"])


def test_benchmark_attack_records_import_skip(monkeypatch):
    spec = suite.BenchmarkSpec("missing", "MissingAttack", {}, {})

    def raise_skip(_spec, _library):
        raise suite.SkippedAttack("not installed")

    monkeypatch.setattr(suite, "import_attack", raise_skip)

    result = suite.benchmark_attack(spec, "skmob", lambda: object(), iterations=1, sleep_seconds=0.0)

    assert result["status"] == "skipped"
    assert result["reason"] == "not installed"
    assert result["times_seconds"] == []
    assert result["average_seconds"] is None
    assert result["minimum_seconds"] is None


def test_benchmark_attack_warms_up_then_records_iterations(monkeypatch):
    calls = {"func": 0}
    spec = suite.BenchmarkSpec("fake", "FakeAttack", {}, {"targets": [1]})

    def fake_assess(input_value, show_progress=False, targets=None):
        calls["func"] += 1
        assert show_progress is False
        assert targets == [1]
        return input_value

    monkeypatch.setattr(suite, "import_attack", lambda _spec, _library: fake_assess)

    result = suite.benchmark_attack(spec, "fastmob", lambda: object(), iterations=2, sleep_seconds=0.0)

    assert result["status"] == "ok"
    assert result["iterations_completed"] == 2
    assert calls["func"] == 3


def test_skmob_prebuilt_tdf_builds_once_outside_timing(monkeypatch):
    calls = _install_fake_skmob(monkeypatch)

    result = suite.benchmark_skmob(
        _tiny_privacy_df(),
        sys.modules["skmob"],
        timing_mode="prebuilt_tdf",
        iterations=2,
        sleep_seconds=0.0,
    )

    assert result["metrics"]["location_kl2"]["status"] == "ok"
    assert calls["tdf"] == 1
    assert calls["metric"] == 3


def test_skmob_workflow_tdf_builds_inside_each_timed_run(monkeypatch):
    calls = _install_fake_skmob(monkeypatch)

    result = suite.benchmark_skmob(
        _tiny_privacy_df(),
        sys.modules["skmob"],
        timing_mode="workflow_tdf",
        iterations=2,
        sleep_seconds=0.0,
    )

    assert result["metrics"]["location_kl2"]["status"] == "ok"
    assert calls["tdf"] == 3
    assert calls["metric"] == 3


def test_fastmob_smoke_with_tiny_pandas_dataframe(monkeypatch, tmp_path: Path):
    pytest.importorskip("fastmob")
    pytest.importorskip("h3")
    tiny = _tiny_privacy_df()
    data_path = tmp_path / "privacy_toy.csv"
    data_path.write_text("placeholder", encoding="utf-8")

    monkeypatch.setattr(suite, "load_privacy_toy_pandas", lambda _path: tiny)
    monkeypatch.setattr(
        suite,
        "PRIVACY_ATTACKS",
        (suite.BenchmarkSpec("location_kl2", "LocationAttack", {"knowledge_length": 2}, {}),),
    )

    args = suite.parse_args(
        [
            "--library",
            "fastmob",
            "--backend",
            "pandas",
            "--iterations",
            "1",
            "--sleep",
            "0",
            "--data-path",
            str(data_path),
            "--output-dir",
            str(tmp_path),
        ]
    )
    payload = suite.run_suite(args, backend="pandas")

    assert payload["metadata"]["library"] == "fastmob"
    assert payload["metadata"]["backend"] == "pandas"
    assert payload["results"][0]["metrics"]["location_kl2"]["status"] == "ok"


def test_fastmob_sorted_smoke_with_tiny_pandas_dataframe(monkeypatch, tmp_path: Path):
    pytest.importorskip("fastmob")
    pytest.importorskip("h3")
    tiny = _tiny_privacy_df()
    data_path = tmp_path / "privacy_toy.csv"
    data_path.write_text("placeholder", encoding="utf-8")

    monkeypatch.setattr(suite, "load_privacy_toy_pandas", lambda _path: tiny)
    monkeypatch.setattr(
        suite,
        "PRIVACY_ATTACKS",
        (suite.BenchmarkSpec("location_kl2", "LocationAttack", {"knowledge_length": 2}, {}),),
    )

    args = suite.parse_args(
        [
            "--library",
            "fastmob",
            "--backend",
            "pandas",
            "--input-order",
            "sorted",
            "--iterations",
            "1",
            "--sleep",
            "0",
            "--data-path",
            str(data_path),
            "--output-dir",
            str(tmp_path),
        ]
    )
    payload = suite.run_suite(args, backend="pandas")

    assert payload["metadata"]["input_order"] == "sorted"
    assert payload["results"][0]["metrics"]["location_kl2"]["status"] == "ok"


def _install_fake_skmob(monkeypatch):
    calls = {"tdf": 0, "metric": 0}

    class FakeTrajDataFrame:
        def __init__(self, df, latitude=None, longitude=None, datetime=None, user_id=None):
            calls["tdf"] += 1
            self.df = df
            self.latitude = latitude
            self.longitude = longitude
            self.datetime = datetime
            self.user_id = user_id

    class FakeAttack:
        def __init__(self, knowledge_length=1):
            self.knowledge_length = knowledge_length

        def assess_risk(self, tdf, show_progress=False):
            calls["metric"] += 1
            return {"rows": len(tdf.df), "show_progress": show_progress}

    skmob_module = types.ModuleType("skmob")
    skmob_module.__path__ = []
    skmob_module.TrajDataFrame = FakeTrajDataFrame
    privacy_module = types.ModuleType("skmob.privacy")
    privacy_module.__path__ = []
    attacks_module = types.ModuleType("skmob.privacy.attacks")
    attacks_module.LocationAttack = FakeAttack

    monkeypatch.setitem(sys.modules, "skmob", skmob_module)
    monkeypatch.setitem(sys.modules, "skmob.privacy", privacy_module)
    monkeypatch.setitem(sys.modules, "skmob.privacy.attacks", attacks_module)
    monkeypatch.setattr(
        suite,
        "PRIVACY_ATTACKS",
        (suite.BenchmarkSpec("location_kl2", "LocationAttack", {"knowledge_length": 2}, {}),),
    )
    return calls


def _tiny_privacy_df():
    pd = pytest.importorskip("pandas")
    return pd.DataFrame(
        {
            "lat": [0.0, 0.0, 1.0, 1.0],
            "lng": [0.0, 1.0, 1.0, 2.0],
            "datetime": pd.to_datetime(
                ["2020-01-01 00:00:00", "2020-01-01 01:00:00", "2020-01-01 00:00:00", "2020-01-01 01:00:00"]
            ),
            "uid": [1, 1, 2, 2],
        }
    )


def test_builtin_privacy_toy_is_written_and_loadable(tmp_path: Path):
    pd = pytest.importorskip("pandas")
    path = suite.write_builtin_privacy_toy(tmp_path / "inputs" / "privacy_toy.csv")

    df = suite.load_privacy_toy_pandas(path)

    assert list(df.columns) == ["lat", "lng", "datetime", "uid"]
    assert len(df) == 23 and df["uid"].nunique() == 7
    assert pd.api.types.is_datetime64_any_dtype(df["datetime"])
    assert len(suite.repeat_privacy_toy_pandas(df, 3)) == 69


def test_sorted_order_is_a_stable_sort_by_user_and_time():
    pd = pytest.importorskip("pandas")
    shuffled = pd.DataFrame(
        {"uid": [2, 1, 2, 1], "datetime": pd.to_datetime(["2020-01-02", "2020-01-02", "2020-01-01", "2020-01-01"]),
         "lat": [1.0, 2.0, 3.0, 4.0], "lng": [0.0] * 4}
    )

    result = suite.stable_sort_by_user_time(shuffled)

    assert result["lat"].tolist() == [4.0, 2.0, 3.0, 1.0]


def test_main_without_data_path_uses_builtin_toy_end_to_end(tmp_path: Path):
    """Real fastmob run on the built-in toy, one attack, one iteration (skipped where fastmob/h3 are missing)."""
    pytest.importorskip("fastmob")
    pytest.importorskip("h3")
    pytest.importorskip("pandas")
    code = suite.main(
        ["--library", "fastmob", "--backend", "pandas", "--iterations", "1", "--sleep", "0",
         "--repeat-dataset", "2", "--output-dir", str(tmp_path)]
    )
    assert code == 0
    payload = json.loads((tmp_path / "fastmob_privacy_speed_pandas.json").read_text(encoding="utf-8"))
    assert payload["results"][0]["rows"] == 46
    assert payload["results"][0]["metrics"]["location_kl2"]["status"] == "ok"
    assert (tmp_path / "inputs" / "privacy_toy.csv").is_file()


def test_runner_renders_tables_from_result_files(tmp_path: Path):
    from benchmarks.privacy import run_table_benchmarks as runner

    def write(library, backend, seconds):
        path = tmp_path / runner.result_name(library, "speed", "raw", backend)
        metrics = {a: {"status": "ok", "average_seconds": seconds} for a in runner.ATTACKS}
        path.write_text(json.dumps({"results": [{"metrics": metrics}]}), encoding="utf-8")

    write("skmob", None, 2.0)
    write("fastmob", "pandas", 0.5)
    write("fastmob", "polars", 0.25)
    runner.render_order(tmp_path, tmp_path / "tables", "raw", "indexed")

    csv_text = (tmp_path / "tables" / "privacy_comparison_table.csv").read_text(encoding="utf-8")
    assert "location_kl2,2.0000,0.5000,0.2500,8.0x" in csv_text
    assert (tmp_path / "tables" / "privacy_comparison_table.tex").read_text(encoding="utf-8").count("kl2") >= 1


def test_raw_and_sorted_orders_differ_but_hold_the_same_rows(tmp_path: Path):
    pytest.importorskip("pandas")
    data = suite.write_builtin_privacy_toy(tmp_path / "toy.csv")
    kwargs = {"data_path": data, "backend": "pandas", "repeat_dataset": 5}

    raw = suite.load_privacy_toy_for_order(input_order="raw", **kwargs)
    ordered = suite.load_privacy_toy_for_order(input_order="sorted", **kwargs)

    assert not raw.equals(ordered)
    assert ordered.equals(ordered.sort_values(["uid", "datetime"], kind="mergesort").reset_index(drop=True))
    key = ["uid", "datetime", "lat", "lng"]
    assert raw.sort_values(key).reset_index(drop=True).equals(ordered.sort_values(key).reset_index(drop=True))
    again = suite.load_privacy_toy_for_order(input_order="raw", **kwargs)
    assert raw.equals(again)
