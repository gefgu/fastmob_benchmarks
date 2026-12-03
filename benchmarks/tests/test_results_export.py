"""The CSV / RESULTS.md export reads checkpoints only: flattening, host split, headline maths, disagreeing outputs."""

from __future__ import annotations

import csv
import json
import math

from benchmarks._common import results_export as rx


def _ck(root, suite, slug, name, library, backend, seconds, rows=4, order="raw", memory=10.0, size=1000):
    path = root / suite / "results" / slug / "checkpoints" / f"{suite}_{library}_{backend}_{name}_{order}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "status": "ok", "library": library, "backend": backend, "name": name, "order": order, "size": size,
        "average_seconds": seconds, "times_seconds": [seconds, seconds], "operation_memory_mb": memory,
        "output_digest": {"rows": rows, "columns": 2, "numeric_sum": 1.0}, "threads": "default",
        "host": {"cpu_model": "Test CPU", "logical_cores": 8, "cpu_governor": "performance"},
        "provenance": {"versions": {"fastmob": "0.3.4", "scikit-mobility": "1.3.1"}},
    }), encoding="utf-8")


def _fixture(tmp_path):
    slug = "py312_testcpu_8c"
    _ck(tmp_path, "measures", slug, "jump_lengths", "fastmob", "pandas", 2.0)
    _ck(tmp_path, "measures", slug, "jump_lengths", "fastmob", "polars", 1.0)
    _ck(tmp_path, "measures", slug, "jump_lengths", "skmob", "", 10.0, memory=40.0)
    _ck(tmp_path, "measures", slug, "radius_of_gyration", "fastmob", "polars", 1.0)
    _ck(tmp_path, "measures", slug, "radius_of_gyration", "skmob", "", 40.0, memory=10.0)
    _ck(tmp_path, "measures", slug, "waiting_times", "fastmob", "polars", 1.0)
    _ck(tmp_path, "measures", slug, "waiting_times", "skmob", "", 0.1, rows=99)  # different answer: excluded
    return rx.collect([tmp_path])


def test_rows_are_flattened_with_suite_host_and_labels(tmp_path):
    rows, samples = _fixture(tmp_path)
    assert len(rows) == 7 and len(samples) == 14
    row = next(r for r in rows if r["library"] == "skmob" and r["operation"] == "jump_lengths")
    assert (row["suite"], row["host"], row["order"], row["size"], row["library_version"]) == ("measures", "py312_testcpu_8c", "indexed", "1k", "1.3.1")


def test_headline_uses_fastest_backend_geomean_and_drops_disagreeing_outputs(tmp_path):
    rows, _ = _fixture(tmp_path)
    head = rx.headline(rx.comparisons(rows))
    assert head["cases"] == 2 and head["fastest_cases"] == 2 and head["excluded_disagreeing_output"] == 1
    sk = head["per_library"]["skmob"]
    assert math.isclose(sk["geomean_speedup"], math.sqrt(10.0 * 40.0))  # vs polars (the faster fastmob backend)
    assert math.isclose(sk["geomean_memory_ratio"], math.sqrt(4.0 * 1.0))


def test_files_and_markdown_are_written(tmp_path):
    rows, samples = _fixture(tmp_path / "in")
    written = rx.write_csvs(rows, samples, tmp_path / "pub")
    names = sorted(p.name for p in written)
    assert names == ["measures.csv", "measures_samples.csv"]
    with open(tmp_path / "pub" / "py312_testcpu_8c" / "measures.csv", newline="", encoding="utf-8") as handle:
        assert len(list(csv.DictReader(handle))) == 7
    md = rx.results_markdown(rows, rx.comparisons(rows), commit="abc1234")
    assert "fastest library on **2 of 2**" in md and "Test CPU" in md and "abc1234" in md and "excluded" in md
    svg = rx.bar_svg("t", "s", [("skmob", 20.0)])
    assert svg.startswith("<svg") and "20.00x" in svg


def test_no_comparisons_gives_an_honest_empty_report(tmp_path):
    _ck(tmp_path, "measures", "py312_x_8c", "jump_lengths", "fastmob", "polars", 1.0)
    rows, _ = rx.collect([tmp_path])
    assert "No case has both" in rx.results_markdown(rows, rx.comparisons(rows))
