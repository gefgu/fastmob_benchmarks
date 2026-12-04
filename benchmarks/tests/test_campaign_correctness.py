from types import SimpleNamespace

import pandas as pd

from benchmarks.correctness import run
from benchmarks.correctness.compare import compare_outputs
from benchmarks.correctness.normalize import normalize
from benchmarks.measures.run_table_benchmarks import _humobi_waiting_times, _movingpandas_reduce_distance


def test_humobi_waiting_times_preserves_interleaved_duplicate_index(monkeypatch):
    from pandas.core.groupby import SeriesGroupBy

    monkeypatch.setattr(SeriesGroupBy, "progress_apply", SeriesGroupBy.apply, raising=False)
    start = pd.Timestamp("2020-01-01")
    later = start + pd.Timedelta(hours=1)
    index = pd.MultiIndex.from_tuples([(1, later), (2, later), (1, start), (2, start), (2, start), (1, start)])
    frame = pd.DataFrame({"geometry": list("AABBCC")}, index=index)
    result = _humobi_waiting_times(frame, time_unit="s")
    values = result.dropna().tolist()
    assert len(result) == 6 and result.isna().sum() == 2
    assert [v.total_seconds() if hasattr(v, "total_seconds") else v for v in values] == [-3600, 0, -3600, 0]


def test_distance_units_and_value_tolerance_on_synthetic_frames():
    raw = pd.DataFrame({
        "user": [1, 1, 2, 2],
        "check-in_time": pd.date_range("2020-01-01", periods=4, freq="h"),
    })
    fastmob = pd.DataFrame({"uid": [1, 2], "jump_lengths": [[2.0], [0.000001]]})
    reference = normalize("measures", "jump_lengths", "fastmob", fastmob)
    alternative = normalize("measures", "jump_lengths", "transbigdata", [2001.9, float("nan"), 0.001, float("nan")], raw)
    assert compare_outputs("jump_lengths", reference, alternative).passed
    wrong = normalize("measures", "jump_lengths", "transbigdata", [2002.1, float("nan"), 0.001, float("nan")], raw)
    assert compare_outputs("jump_lengths", reference, wrong).reason == 'value differs at ["1"]'
    users = normalize("measures", "jump_lengths", "fastmob", fastmob.assign(uid=[1, 3]))
    assert compare_outputs("jump_lengths", reference, users).reason == "user sets differ"


def test_comparator_uses_exact_counts_and_millisecond_intervals():
    ref = {"kind": "values", "users": ["1"], "values": {"1": 8}}
    assert not compare_outputs("number_of_locations", ref, {**ref, "values": {"1": 8.0000001}}).passed
    assert compare_outputs("waiting_times", ref, {**ref, "values": {"1": 8.00099}}).passed
    assert not compare_outputs("waiting_times", ref, {**ref, "values": {"1": 8.00101}}).passed
    assert compare_outputs("random_entropy", ref, {**ref, "values": {"1": 8.000007}}).passed
    assert not compare_outputs("random_entropy", ref, {**ref, "values": {"1": 8.000009}}).passed


def test_events_match_one_to_one_with_spatial_and_temporal_limits():
    origin = pd.Timestamp("2020-01-01T00:00:00Z")
    frame = pd.DataFrame({
        "user": ["001", "001"], "check-in_time": [origin, origin + pd.Timedelta(seconds=1)],
        "latitude": [0, 0], "longitude": [0, 0],
    })
    reference = normalize("preprocessing", "compress", "fastmob", frame)
    # The first candidate fits either reference. The second fits only the first reference.
    candidate = frame.assign(
        **{"check-in_time": [origin + pd.Timedelta(milliseconds=100), origin - pd.Timedelta(milliseconds=900)]},
        longitude=0.000008,
    )
    normalized = normalize("preprocessing", "compress", "skmob", candidate)
    assert compare_outputs("compress", reference, normalized).passed
    wrong = normalize("preprocessing", "compress", "skmob", candidate.assign(longitude=0.000011))
    assert not compare_outputs("compress", reference, wrong).passed
    duplicate = normalize("preprocessing", "compress", "skmob", pd.concat([candidate.iloc[1:]] * 2))
    assert not compare_outputs("compress", reference, duplicate).passed


def test_movingpandas_distance_reductions_call_library_and_reduce_per_user():
    calls = []
    trajectory = SimpleNamespace(id=1, df=pd.DataFrame({"distance": [0, 2, 5]}), get_distance_col=lambda: "distance")
    collection = SimpleNamespace(trajectories=[trajectory])

    def add_distance(**kwargs):
        calls.append(kwargs)
        return collection

    collection.add_distance = add_distance
    for operation, reduction, expected in (("distance_straight_line", "sum", 7), ("maximum_distance", "max", 5)):
        result = _movingpandas_reduce_distance(collection, operation=operation, reduction=reduction, units="km")
        assert result.to_dict("records") == [{"user": 1, operation: expected}]
    assert calls == [{"units": "km"}, {"units": "km"}]


def test_v0_keeps_non_equivalent_pairs_and_flags_bad_values(tmp_path, monkeypatch):
    seen = []
    source = SimpleNamespace(path=tmp_path / "fixture.csv", sha256="fixture")

    def fake_subject(suite, operation, library, backend, order, path, environment):
        seen.append((library, backend, order))
        value = 2 if library == "movingpandas" else 1
        return {"status": "ok", "output": {"kind": "values", "users": ["0"], "values": {"0": value}}}

    monkeypatch.setattr(run, "subject_child", fake_subject)
    libraries = ["humobi", "movingpandas"]
    verdicts, checks = run.verify_operation(
        "measures", "radius_of_gyration", libraries, {name: {"env_id": name} for name in ["fastmob", *libraries]},
        {"raw": source, "sorted": source}, tmp_path,
    )
    assert len(seen) == 8 and all(row["passed"] for row in checks)
    assert {row["correctness"] for row in verdicts} == {"not equivalent"}
    verdicts, checks = run.verify_operation(
        "measures", "maximum_distance", ["movingpandas"], {"fastmob": {"env_id": "a"}, "movingpandas": {"env_id": "b"}},
        {"raw": source, "sorted": source}, tmp_path,
    )
    assert all(row["correctness"] == "fail" for row in verdicts)
    assert all(row["passed"] for row in checks)
