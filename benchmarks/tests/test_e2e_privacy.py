"""End-to-end tests for the privacy table wrapper (real fastmob engine, faked skmob interpreter)."""

from __future__ import annotations

import json
import re
import sys

import pytest

from tests.e2e_helpers import load_module

FAKE_SKMOB = '''#!{python}
"""Stands in for the skmob interpreter: writes the result file the real speed_suite would write, records its argv."""
import json, sys
from pathlib import Path
argv = sys.argv[2:]
flags = {{a: argv[i + 1] for i, a in enumerate(argv) if a.startswith("--") and i + 1 < len(argv)}}
order = "" if flags["--input-order"] == "raw" else "sorted_"
path = Path(flags["--output-dir"]) / f"skmob_privacy_{{flags['--profile']}}_{{order}}prebuilt_tdf.json"
metrics = {{a: {{"status": "ok", "average_seconds": 2.0, "warmup_seconds": 2.0, "memory_method": "vmhwm_reset"}}
           for a in {attacks!r}}}
path.write_text(json.dumps({{"argv": argv, "results": [{{"metrics": metrics}}]}}))
'''


def _plant(path, runner, seconds, *, current):
    payload = {"results": [{"metrics": {a: {"status": "ok", "average_seconds": seconds} for a in runner.ATTACKS}}],
               "memory_method": "vmhwm_reset"}
    if current:
        payload["warmup_seconds"] = 0.1
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path.read_text(encoding="utf-8")


def test_privacy_wrapper_reuses_current_results_remeasures_stale_and_calls_skmob_per_order(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)
    runner = load_module("benchmarks/privacy/run_table_benchmarks.py", "e2e_privacy")
    out = tmp_path / "out"
    out.mkdir()
    fake = tmp_path / "skmobvenv" / "bin" / "python"
    fake.parent.mkdir(parents=True)
    fake.write_text(FAKE_SKMOB.format(python=sys.executable, attacks=runner.ATTACKS), encoding="utf-8")
    fake.chmod(0o755)

    seconds = {"pandas": 0.5, "polars": 0.25}
    planted = {}
    for backend in ("pandas", "polars"):
        for profile in ("speed", "memory"):
            for order in ("raw", "sorted"):
                path = out / runner.result_name("fastmob", profile, order, backend)
                stale = (backend, profile, order) == ("polars", "speed", "raw")
                planted[path.name] = _plant(path, runner, seconds[backend], current=not stale)

    assert runner.main(["--skmob-venv", str(fake.parents[1]), "--output-dir", str(out), "--iterations", "1", "--sleep", "0",
                        "--repeat-dataset", "2"]) == 0
    log = capsys.readouterr().out

    # the stale file (no warm-up recorded) was measured again by the real engine; the others were kept byte-for-byte
    assert log.count("Stale (older methodology)") == 1 and "fastmob_privacy_speed_polars.json" in log
    assert log.count("Reusing:") == 7
    remeasured = json.loads((out / "fastmob_privacy_speed_polars.json").read_text(encoding="utf-8"))
    assert remeasured["results"][0]["rows"] == 46 and "warmup_seconds" in json.dumps(remeasured)
    for name, text in planted.items():
        if name != "fastmob_privacy_speed_polars.json":
            assert (out / name).read_text(encoding="utf-8") == text
    # skmob is invoked once per (profile, order) with the matching input order, in its own interpreter
    assert sorted(p.name for p in out.glob("skmob_privacy_*.json")) == [
        "skmob_privacy_memory_prebuilt_tdf.json", "skmob_privacy_memory_sorted_prebuilt_tdf.json",
        "skmob_privacy_speed_prebuilt_tdf.json", "skmob_privacy_speed_sorted_prebuilt_tdf.json",
    ]
    sorted_argv = json.loads((out / "skmob_privacy_speed_sorted_prebuilt_tdf.json").read_text(encoding="utf-8"))["argv"]
    assert sorted_argv[sorted_argv.index("--input-order") + 1] == "sorted" and "--backend" not in sorted_argv

    # tables: the sorted order is fully planted -> speedup is exactly skmob 2.0 / fastest fastmob 0.25
    tables = out / "tables"
    assert "location_kl2,2.0000,0.5000,0.2500,8.0x" in (tables / "privacy_comparison_sorted_table.csv").read_text(encoding="utf-8")
    raw_csv = (tables / "privacy_comparison_table.csv").read_text(encoding="utf-8")
    row = next(line for line in raw_csv.splitlines() if line.startswith("location_kl2,"))
    assert re.fullmatch(r"location_kl2,2\.0000,0\.5000,\d+\.\d{4},\d+\.\dx", row), row  # polars cell is the fresh run
    assert {p.name for p in tables.iterdir()} == {
        "privacy_comparison_table.csv", "privacy_comparison_table.tex",
        "privacy_comparison_sorted_table.csv", "privacy_comparison_sorted_table.tex",
    }


def test_privacy_wrapper_fails_loudly_when_the_comparison_interpreter_is_missing(tmp_path, monkeypatch):
    monkeypatch.setenv("FASTMOB_PYTHON", sys.executable)
    runner = load_module("benchmarks/privacy/run_table_benchmarks.py", "e2e_privacy2")
    out = tmp_path / "out"
    out.mkdir()
    for backend in ("pandas", "polars"):
        for profile in ("speed", "memory"):
            for order in ("raw", "sorted"):
                _plant(out / runner.result_name("fastmob", profile, order, backend), runner, 1.0, current=True)
    with pytest.raises(SystemExit, match="Benchmark Python not found"):
        runner.main(["--skmob-venv", str(tmp_path / "nowhere"), "--output-dir", str(out)])
    assert not (out / "tables").exists()  # no table is rendered from a half-run suite
