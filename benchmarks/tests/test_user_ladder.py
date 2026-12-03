from __future__ import annotations

import csv
from collections import Counter

import pytest

from benchmarks._common import datasets
from benchmarks.measures import run_table_benchmarks as measures
from benchmarks.preprocessing import run_table_benchmarks as preprocessing
from scripts.build_user_ladder import DatasetSpec, build_user_ladder
from tests.e2e_helpers import read_checkpoints
from tests.synthetic import brightkite_like, geolife_like


@pytest.fixture
def ladder_inputs(tmp_path):
    data = tmp_path / "data"
    data.mkdir()
    geo = geolife_like(n_users=6, rows_per_user=20)
    geo.to_csv(data / "geolife_sorted_full.csv", index=False)
    geo.sample(frac=1, random_state=7).to_csv(data / "geolife_unsorted_full.csv", index=False)
    brightkite_like(n_users=12).to_csv(data / "brightkite_users_full.csv", index=False)
    specs = (
        DatasetSpec("geolife", "geolife_sorted_full.csv", "geolife_unsorted_full.csv", (2, 4, 6), (("gsmoke", 25, 100),)),
        DatasetSpec("brightkite", "brightkite_users_full.csv", None, (3, 6, 12), (("bsmoke", 15, None),)),
    )
    return data, specs


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.reader(handle)
        user_col = next(rows).index("user")
        return user_col, [tuple(row) for row in rows]


def test_ladder_is_nested_reproducible_and_preserves_rows_across_orders(tmp_path, ladder_inputs):
    data, specs = ladder_inputs
    original = {path.name: datasets.file_sha256(path) for path in data.iterdir()}
    first = build_user_ladder(data, tmp_path / "first" / "ladder", 42, specs)
    second = build_user_ladder(data, tmp_path / "second" / "ladder", 42, specs)
    assert first.read_bytes() == second.read_bytes()
    assert build_user_ladder(data, first.parent, 42, specs) == first
    assert {path.name: datasets.file_sha256(path) for path in data.iterdir()} == original

    manifest = datasets.read_ladder(first)
    for name, info in manifest["datasets"].items():
        previous = set()
        for rung in info["measured_rungs"]:
            sorted_source = datasets.resolve_ladder_input(first, name, rung, "sorted")
            raw_source = datasets.resolve_ladder_input(first, name, rung, "raw")
            user_col, ordered = read_rows(sorted_source.path)
            _, raw = read_rows(raw_source.path)
            users = {row[user_col] for row in ordered}
            assert previous < users
            assert len(users) == sorted_source.users
            assert len(ordered) == sorted_source.rows
            assert ordered != raw
            assert Counter(ordered) == Counter(raw)
            assert datasets.file_sha256(raw_source.path) == raw_source.sha256
            assert datasets.file_sha256(sorted_source.path) == sorted_source.sha256
            assert info["rungs"][rung]["seed"] == 42
            assert len(info["rungs"][rung]["permutation_sha256"]) == 64
            assert len(info["rungs"][rung]["user_id_set_sha256"]) == 64
            previous = users
    assert datasets.resolve_ladder_input(first, "brightkite", "b12", "raw").path.parent == first.parent
    assert datasets.resolve_ladder_input(first, "brightkite", "b12", "sorted").path == data / "brightkite_users_full.csv"


@pytest.mark.parametrize(("runner", "dataset", "names", "rungs"), [
    (preprocessing, "geolife", ["--operations", "filter"], ["g2", "g4", "g6"]),
    (measures, "brightkite", ["--names", "jump_lengths"], ["b3", "b6", "b12"]),
])
def test_runner_resolves_rung_identity_and_censors_larger_only_after_timeout(
    tmp_path, ladder_inputs, monkeypatch, runner, dataset, names, rungs,
):
    data, specs = ladder_inputs
    ladder = build_user_ladder(data, tmp_path / "campaign" / "ladder", 42, specs)
    calls = []

    def fake_child(case, mode, args):
        calls.append((case.rung, mode))
        assert mode == "run"
        if runner is preprocessing:
            path = runner.data_file_for(case, args)
        else:
            path, shuffled = runner.case_input_path(case, args)
            assert not shuffled
        assert path == datasets.resolve_ladder_input(ladder, dataset, case.rung, "raw").path
        if case.rung == rungs[0]:
            return {"status": "error", "reason": "OOM"}
        return {"status": "timeout", "reason": "case timed out"}

    monkeypatch.setattr(runner, "run_timed_child", fake_child)
    monkeypatch.setattr(runner.common_metadata, "subject_environment_id", lambda library, python: "fastmob-1+fixture")
    out = tmp_path / "out"
    assert runner.main([
        *names, "--order", "raw", "--case-libraries", "fastmob", "--phase", "speed",
        "--output-dir", str(out), "--ladder", str(ladder), "--rungs", *rungs,
    ]) == 0
    rows = list(read_checkpoints(out / "checkpoints").values())
    assert len(calls) == 4
    for rung, status in zip(rungs, ("error", "timeout", "skipped"), strict=True):
        source = datasets.resolve_ladder_input(ladder, dataset, rung, "raw")
        assert sum(row["rung"] == rung for row in rows) == 2
        for row in (row for row in rows if row["rung"] == rung):
            assert row["status"] == status
            assert row["data_file_sha256"] == source.sha256
            assert row["data_order"] == "unsorted_file"
            assert row["censored_by_rung"] == (rungs[1] if status == "skipped" else None)
