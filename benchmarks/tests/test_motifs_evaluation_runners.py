"""Smoke tests for the motifs and evaluation runners (one case, one iteration, tiny synthetic inputs)."""

from __future__ import annotations

import json
import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from benchmarks._common import measure, visits
from tests.e2e_helpers import stub_clock
from benchmarks.evaluation import run_table_benchmarks as evaluation
from benchmarks.motifs import run_table_benchmarks as motifs


def _write_tiny_brightkite(path: Path) -> Path:
    lines = []
    for user in range(4):
        for i in range(10):
            lines.append(f"{user}\t2010-01-{1 + i // 3:02d}T{8 + (i % 3) * 5:02d}:00:00Z\t40.{i}\t-74.{i}\tloc{i % 4}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _child_result(capsys, runner, argv: list[str]) -> dict:
    assert runner.main(argv) == 0
    out = capsys.readouterr().out
    line = next(line for line in out.splitlines() if line.startswith(runner.RESULT_MARKER))
    return json.loads(line[len(runner.RESULT_MARKER):])


def test_make_visit_input_renames_sorts_and_adds_columns(tmp_path: Path):
    raw = visits.load_brightkite_pandas(_write_tiny_brightkite(tmp_path / "bk.txt"))

    result = visits.make_visit_input(raw.sample(frac=1.0, random_state=1))

    assert {"user_id", "start_timestamp", "end_timestamp", "location_id", "purpose", "area"} <= set(result.columns)
    assert result[["user_id", "start_timestamp"]].equals(result[["user_id", "start_timestamp"]].sort_values(["user_id", "start_timestamp"]))
    assert (result["end_timestamp"] - result["start_timestamp"]).dt.total_seconds().eq(1800).all()


def test_motif_child_runs_one_iteration_on_tiny_brightkite(tmp_path: Path, capsys, monkeypatch):
    stub_clock(monkeypatch, measure)
    data = _write_tiny_brightkite(tmp_path / "bk.txt")
    monkeypatch.setattr(motifs, "motif_callable", lambda: (lambda frame: frame.groupby("user_id").size(), {}))

    payload = _child_result(
        capsys, motifs,
        ["--child-mode", "run", "--motif-dataset", "brightkite", "--backend", "pandas", "--size", "40",
         "--iterations", "1", "--data-path", str(data)],
    )

    assert payload["status"] == "ok" and payload["rows"] == 40
    assert payload["iterations_completed"] == 1 and payload["average_seconds"] >= 0


def test_motif_tables_render_from_results(tmp_path: Path):
    ok = {"status": "ok", "average_seconds": 0.5, "operation_memory_mb": 12.0}
    payload = {
        "results": [
            {"library": "fastmob", "backend": "pandas", "size": 1000, **ok},
            {"library": "fastmob", "backend": "polars", "size": 1000, **ok, "average_seconds": 0.25},
        ]
    }

    motifs.write_tables(payload, tmp_path)

    assert "1k,0.5000 / 12.0,0.2500 / 12.0" in (tmp_path / "motif_creation_table.csv").read_text(encoding="utf-8")
    assert (tmp_path / "motif_creation_table.tex").is_file()


def test_evaluation_cases_cover_nine_metrics_for_both_libraries():
    args = evaluation.parse_args(["--sizes", "1000", "2000"])

    cases = evaluation.build_cases(args)

    assert len(cases) == 9 * 2 * 2
    assert {case.library for case in cases} == {"fastmob", "skmob"}
    assert [m for m, _ in evaluation.METRICS][:3] == [
        "common_part_of_commuters", "common_part_of_links", "common_part_of_commuters_distance"
    ]


def test_evaluation_child_runs_one_iteration_with_numpy_metric(capsys, monkeypatch):
    stub_clock(monkeypatch, measure)
    import numpy as np
    monkeypatch.setattr(evaluation, "metric_callable", lambda case: lambda a, b: float(np.sqrt(np.mean((a - b) ** 2))))

    payload = _child_result(
        capsys, evaluation,
        ["--child-mode", "run", "--library", "skmob", "--metric", "rmse", "--size", "500", "--iterations", "1"],
    )

    assert payload["status"] == "ok" and payload["rows"] == 500 and payload["iterations_completed"] == 1
    assert payload["input_kind"] == "array_pair"


def test_evaluation_tables_render_speedup(tmp_path: Path):
    def row(library, seconds):
        return {"library": library, "operation": "rmse", "size": 1000, "status": "ok",
                "average_seconds": seconds, "operation_memory_mb": 1.0}

    evaluation.write_tables({"results": [row("skmob", 1.0), row("fastmob", 0.25)]}, tmp_path)

    assert "1k,rmse,1.0000 / 1.0,0.2500 / 1.0,4.0x" in (tmp_path / "evaluation_table.csv").read_text(encoding="utf-8")
