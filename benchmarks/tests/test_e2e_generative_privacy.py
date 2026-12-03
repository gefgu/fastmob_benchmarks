"""End-to-end tests for the generative_models and privacy table wrappers (fastmob real, comparison library faked)."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.e2e_helpers import load_module, stub_clock, stub_peak_rss


@pytest.fixture()
def gen(monkeypatch, tmp_path):
    """The generative table wrapper, children on the test interpreter, no earlier-campaign result directories."""
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)
    mod = load_module("benchmarks/generative_models/run_table_benchmarks.py", "e2e_generative")
    monkeypatch.setattr(mod, "LEGACY_RESULTS_DIRS", [tmp_path / "no_legacy"])
    monkeypatch.setattr(mod, "NEXT_LOC_RAW_DIR", tmp_path / "no_next_location")
    def canned_process(cmd, **kwargs):
        flag = lambda name: cmd[cmd.index(name) + 1]  # noqa: E731
        sizes = cmd[cmd.index("--sizes") + 1:cmd.index("--iterations")]
        inv = {"library": flag("--library"), "mode": flag("--mode"), "profile": flag("--profile")}
        path = mod.gen_output_path(Path(flag("--output-dir")), inv)
        metrics = {name: {"status": "ok", "average_seconds": 1.0, "warmup_seconds": 0.5}
                   for name in cmd[cmd.index("--metrics") + 1:]}
        path.write_text(json.dumps({
            "metadata": {"input_type": "synthetic_seeded"},
            "results": [{"size": int(size), "metrics": metrics} for size in sizes],
        }), encoding="utf-8")
        return SimpleNamespace(returncode=0, communicate=lambda **kwargs: ("", None))

    subprocess = SimpleNamespace(**vars(mod.subprocess))
    subprocess.Popen = canned_process
    monkeypatch.setattr(mod, "subprocess", subprocess)
    stub_clock(monkeypatch, mod)
    return mod


def _tiny_invocation(**overrides):
    return {"name": "tiny", "library": "fastmob", "mode": "location", "profile": "speed", "sizes": [20],
            "metrics": ["gravity_flows"], "iterations": 1, "timeout": 120, **overrides}


def test_generative_gap_invocation_runs_reuses_and_remeasures_stale(gen, tmp_path, capsys):
    out = tmp_path / "gen"
    out.mkdir()
    inv = _tiny_invocation()
    first = gen.run_gen_invocation(inv, out, rerun=False)

    expected = gen.gen_output_path(out, inv)
    assert first["status"] == "ok", first
    assert expected.name == "fastmob_models_speed_location_large_scale.json"
    payload = json.loads(expected.read_text(encoding="utf-8"))
    assert payload["metadata"]["input_type"] == "synthetic_seeded"
    metric = payload["results"][0]["metrics"]["gravity_flows"]
    assert metric["status"] == "ok" and metric["average_seconds"] > 0 and "warmup_seconds" in expected.read_text(encoding="utf-8")

    capsys.readouterr()
    assert gen.run_gen_invocation(inv, out, rerun=False)["status"] == "reused"
    assert "reused" in capsys.readouterr().out

    # an older-methodology file (no warm-up recorded) is not trusted and is measured again
    expected.write_text(json.dumps({"metadata": {"input_type": "synthetic_seeded"}, "results": []}), encoding="utf-8")
    assert gen.run_gen_invocation(inv, out, rerun=False)["status"] == "ok"
    assert "stale" in capsys.readouterr().out
    assert json.loads(expected.read_text(encoding="utf-8"))["results"]


def _gravity_table_from_fresh_speed_result(gen, tmp_path):
    out = tmp_path / "gen"
    out.mkdir()
    inv = _tiny_invocation(sizes=[1000], metrics=["gravity_flows", "radiation_flows"])
    assert gen.run_gen_invocation(inv, out, rerun=False)["status"] == "ok"
    seconds = json.loads(gen.gen_output_path(out, inv).read_text(encoding="utf-8"))["results"][0]["metrics"]["gravity_flows"]["average_seconds"]
    assert gen.main(["--tables-from", str(out)]) == 0
    rows = json.loads((out / "tables" / "model_generation_table.json").read_text(encoding="utf-8"))["rows"]
    cell = next(r for r in rows if r["algorithm"] == "Gravity" and r["scale"] == "1,000 locations")
    return out, rows, cell, seconds


def test_generative_table_is_built_from_a_fresh_gap_result(gen, tmp_path):
    out, rows, cell, seconds = _gravity_table_from_fresh_speed_result(gen, tmp_path)

    assert cell["fastmob"].startswith(f"{seconds:.2f} / ")  # the measured mean, formatted
    assert cell["competitor"] == "n/a"  # no skmob result exists: n/a, never an invented number
    other = next(r for r in rows if r["algorithm"] == "Gravity" and r["scale"] == "10,000 locations")
    assert other["fastmob"] == "n/a"  # a size nobody measured
    tex = (out / "tables" / "model_generation_table.tex").read_text(encoding="utf-8")
    assert r"\begin{tabular}" in tex and "Gravity" in tex and "-1" not in tex


def test_generative_table_has_no_placeholder_for_an_unmeasured_half(gen, tmp_path):
    _, _, cell, _ = _gravity_table_from_fresh_speed_result(gen, tmp_path)
    assert "X.XX" not in cell["fastmob"], cell


def test_next_location_memory_child_measures_fastmob(gen, tmp_path, monkeypatch, capsys, synthetic_data_dir):
    import shutil

    data = tmp_path / "data"
    data.mkdir()
    shutil.copy(synthetic_data_dir / "brightkite_users_n2000.csv", data / gen.NEXT_LOCATION_TIERS["1M"])
    monkeypatch.setattr(gen, "NEXT_LOC_DATA_DIR", data)

    stub_peak_rss(monkeypatch, gen.common_measure)
    assert gen.main(["--child-mode", "next_location_memory", "--library", "fastmob", "--tier", "1M"]) == 0
    child = gen.parse_child_result(capsys.readouterr().out)

    assert child["status"] == "ok", child
    assert child["memory_method"] == "vmhwm_reset" and child["operation_memory_mb"] >= 0
    assert child["gross_max_rss_mb"] > 0 and child["provenance"]["versions"]["fastmob"]
