"""Campaign exports read fixture JSONs without running subjects."""

from __future__ import annotations

import csv
import json
import math

import pytest

from benchmarks._common import results_export as rx
from scripts import export_results

HOST = "py312_testcpu_8c"
FASTMOB = "fastmob-0.3.4+abc"
NEW = "fastmob-0.3.5+def"
SKMOB = "scikit-mobility-1.3.1+xyz"
CODE = "code-v1"
TEST_HOST = {"cpu_model": "Test CPU", "logical_cores": 8, "cpu_governor": "performance"}


def _write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj), encoding="utf-8")


def _ck(root, name, library, backend, env_id, seconds, *, rung="b1412", order="raw", **fields):
    subject = f"{library}-{backend}" if backend else library
    path = root / "runs" / HOST / "default" / "measures" / "checkpoints" / subject / env_id / f"{name}_{rung}_{order}.json"
    _write(path, {
        "status": "ok", "library": library, "backend": backend, "env_id": env_id, "code_hash": CODE,
        "name": name, "order": order, "rung": rung, "size": 1000 if rung == "b1412" else 4000,
        "data_file_sha256": rung + order, "average_seconds": seconds, "times_seconds": [seconds] if seconds is not None else [],
        "output_digest": {"kind": "table", "rows": 4, "columns": 2, "numeric_sum": 1.0}, "threads": "default",
        "host": TEST_HOST, "mean_ci95_seconds": [1.0, 2.0], "cpu_ratio": 1.5,
        "provenance": {"versions": {"fastmob": "0.3.4", "scikit-mobility": "1.3.1"}},
        **fields,
    })
    return path


def _verdicts(root, env_id, *, passed=True, host=HOST):
    rows = []
    for operation in ("jump_lengths", "radius_of_gyration"):
        for backend in ("pandas", "polars"):
            rows.append({
                "suite": "measures", "operation": operation, "library": "skmob",
                "env_id": SKMOB, "backend": backend, "order": "raw",
                "correctness": "pass" if passed or operation == "jump_lengths" else "fail",
            })
    _write(root / "correctness" / host / env_id / "verdicts.json", {
        "status": "pass", "host": host, "code_hash": CODE, "fastmob_env_id": env_id, "verdicts": rows,
    })


def _fixture(root):
    for env_id in (FASTMOB, NEW):
        _verdicts(root, env_id, passed=False)
        for backend, seconds in (("pandas", 2.0), ("polars", 1.0)):
            _ck(root, "jump_lengths", "fastmob", backend, env_id, seconds, memory_modes={
                "cold": {"status": "ok", "delta_mb": 10.0}, "steady": {"status": "ok", "delta_mb": 5.0},
            })
            _ck(root, "jump_lengths", "fastmob", backend, env_id, seconds, rung="b51406")
        _ck(root, "radius_of_gyration", "fastmob", "polars", env_id, 1.5)
    _ck(root, "jump_lengths", "skmob", None, SKMOB, 10.0, measured_with_fastmob_env_id=FASTMOB, memory_modes={
        "cold": {"status": "ok", "delta_mb": 40.0}, "steady": {"status": "ok", "delta_mb": 10.0},
    })
    _ck(root, "jump_lengths", "skmob", None, SKMOB, None, rung="b51406", status="timeout")
    _ck(root, "radius_of_gyration", "skmob", None, SKMOB, 20, output_digest={"kind": "table", "rows": 99})
    _ck(root, "jump_lengths", "humobi", None, "humobi-0.1+abc", 1.0)
    return rx.collect([root])


def test_rows_flatten_suite_host_versions_and_diagnostics(tmp_path):
    rows, samples = _fixture(tmp_path)
    assert len(rows) == 14 and len(samples) == 13
    row = next(r for r in rows if r["library"] == "skmob" and r["operation"] == "jump_lengths")
    assert (row["suite"], row["host"], row["order"], row["size"], row["library_version"]) == ("measures", HOST, "indexed", "1k", "1.3.1")
    assert row["env_id"] == SKMOB and row["code_hash"] == CODE and row["cpu_ratio"] == 1.5
    assert row["mean_ci95_lower_seconds"] == 1 and row["mean_ci95_upper_seconds"] == 2


def test_independent_backends_versions_and_censored_rungs(tmp_path):
    rows, _ = _fixture(tmp_path)
    records = rx.comparisons(rows, rx.collect_verdicts([tmp_path]))
    summary = rx.headline(records)
    assert len(summary) == 4
    assert {(r["fastmob_env_id"], r["fastmob_backend"]) for r in summary} == {
        (env_id, backend) for env_id in (FASTMOB, NEW) for backend in ("pandas", "polars")
    }
    for row in summary:
        assert row["cases"] == row["wins"] == 1
        assert math.isclose(row["geomean_speedup"], 5 if row["fastmob_backend"] == "pandas" else 10)
        assert math.isclose(row["geomean_cold_memory_ratio"], 4)
        assert math.isclose(row["geomean_steady_memory_ratio"], 2)
    assert len([r for r in rows if r["library"] == "skmob" and r["operation"] == "jump_lengths" and r["status"] == "ok"]) == 1
    assert any(r["comparison_reused"] for r in records if r["fastmob_env_id"] == NEW)
    assert {r["correctness"] for r in records if r["library"] == "humobi"} == {"not equivalent"}
    assert all(r["digest_disagreement"] and r["correctness"] == "fail"
               for r in records if r["operation"] == "radius_of_gyration")
    censored = rx.censored_list(records)
    assert len(censored) == 4 and all(row["originating_rung"] == "b51406" and row["speedup"] is None for row in censored)


def test_files_markdown_and_threads1_reuse(tmp_path):
    root = tmp_path / "in"
    _fixture(root)
    _write(root / "campaign_state" / "ledger.json", {"multi_threaded_libraries": ["fastmob", "humobi"]})
    rows, samples = rx.collect([root])
    assert {r["library"] for r in rows if r["threads1_reused"]} == {"skmob"}
    assert all(r["threads"] == "1" for r in samples if r["threads1_reused"])
    records = rx.comparisons(rows, rx.collect_verdicts([root]))
    rx.attach_case_verdicts(rows, records)
    assert next(r for r in rows if r["library"] == "humobi")["correctness"] == "not equivalent"
    written = [*rx.write_csvs(rows, samples, tmp_path / "pub"), *rx.write_comparisons(records, tmp_path / "pub")]
    assert sorted(p.name for p in written) == ["comparisons.csv", "measures.csv", "measures_samples.csv"]
    with (tmp_path / "pub" / HOST / "measures.csv").open(newline="", encoding="utf-8") as handle:
        assert len(list(csv.DictReader(handle))) == len(rows)
    md = rx.results_markdown(rows, records, commit="abc1234")
    assert all(token in md for token in ("pandas", "polars", "0.3.5", "Test CPU", "abc1234", "excluded", "not equivalent"))
    assert "Timeouts and larger-rung skips" in md and "at least" not in md


def test_export_refuses_smoke_and_parent_search_ignores_it(tmp_path, capsys):
    smoke = tmp_path / "results_smoke"
    _ck(smoke, "jump_lengths", "fastmob", "pandas", FASTMOB, 1)
    assert rx.collect([tmp_path]) == ([], [])
    with pytest.raises(SystemExit) as exc:
        export_results.main([str(smoke), "--out", str(tmp_path / "published")])
    assert exc.value.code == 2 and "reserved for G0" in capsys.readouterr().err
    assert not (tmp_path / "published").exists()


def test_unverified_pair_is_visible_but_not_headlined(tmp_path):
    _ck(tmp_path, "jump_lengths", "fastmob", "polars", FASTMOB, 1.0)
    _ck(tmp_path, "jump_lengths", "skmob", None, SKMOB, 2.0)
    rows, _ = rx.collect([tmp_path])
    records = rx.comparisons(rows)
    assert len(records) == 1 and records[0]["correctness"] == "unverified"
    assert "No comparison has a completed speed pair" in rx.results_markdown(rows, records)
