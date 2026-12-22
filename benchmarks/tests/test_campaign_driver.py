from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from benchmarks._common import campaign_lock, datasets
from benchmarks.measures import run_table_benchmarks as ms
from benchmarks.preprocessing import run_table_benchmarks as pp
from scripts import campaign


def test_tiers_partition_actual_specs_and_frozen_plan_cannot_be_overwritten(tmp_path):
    path = tmp_path / "plan.json"
    campaign.freeze(path, 42)
    plan = json.loads(path.read_text())
    for name, suite, specs in (("preprocessing", pp, pp.PREPROCESSING_METRICS), ("measures", ms, ms.ALL_METRICS)):
        tiers = plan["suites"][name]
        expected = {spec.name for spec in specs}
        assert set(tiers["tier1"]) | set(tiers["tier2"]) == expected
        assert not (set(tiers["tier1"]) & set(tiers["tier2"]))
        assert set(tiers["tier1"]) == {spec.name for spec in specs if len(suite.comparison_libraries(spec.name)) >= 2} | campaign.CANONICAL[name]
        assert tiers["tier1"] == sorted(tiers["tier1"], key=lambda operation: (-len(suite.comparison_libraries(operation)), operation))
    with pytest.raises(FileExistsError):
        campaign.freeze(path, 11)


def test_campaign_refuses_smoke_as_real_and_changed_plan_sha(tmp_path):
    root = tmp_path / "results"
    smoke = tmp_path / "results_smoke"
    data = tmp_path / "data"
    plan = tmp_path / "plan.json"
    campaign.freeze(plan, 42)
    with pytest.raises(campaign.CampaignError, match="refuse results_smoke"):
        campaign.Campaign(plan, smoke, data)
    ledger = campaign.Campaign(plan, root, data)
    ledger.save()
    plan.write_text(plan.read_text() + "\n")
    with pytest.raises(campaign.CampaignError, match="frozen plan SHA"):
        campaign.Campaign(plan, root, data)


def test_g2_amendment_preserves_failed_gate_and_original_plan(tmp_path):
    plan = tmp_path / "plan.json"
    campaign.freeze(plan, 42)
    original = plan.read_bytes()
    context = campaign.Campaign(plan, tmp_path / "results", tmp_path / "data")
    failed = {"status": "fail", "probes": [{"repeat": []}]}
    context.ledger["gates"]["G2-initial"] = failed
    context.amend_g2("owner approved replacement probes")
    reloaded = campaign.Campaign(plan, tmp_path / "results", tmp_path / "data")
    amendment = reloaded.ledger["g2_probe_amendment"]
    assert amendment["previous_gate"] == failed
    assert [p["backend"] for p in amendment["probes"][:2]] == ["pandas", "polars"]
    assert all(p["rung"] == "g182" for p in amendment["probes"][:2])
    assert "G2-initial" not in reloaded.ledger["gates"]
    assert plan.read_bytes() == original
    with pytest.raises(campaign.CampaignError):
        reloaded.amend_g2("again")


def test_final_g2_waiver_needs_a_failed_final_gate_and_lets_the_campaign_finish(tmp_path):
    plan = tmp_path / "plan.json"
    campaign.freeze(plan, 42)
    context = campaign.Campaign(plan, tmp_path / "results", tmp_path / "data")
    failed = {"status": "fail", "probes": [{"repeat": []}]}
    with pytest.raises(campaign.CampaignError):
        context.waive_g2("no failed gate yet", final=True)
    context.ledger["gates"]["G2-final"] = failed
    with pytest.raises(campaign.CampaignError):
        context.require_gate("G2-final")
    context.waive_g2("owner approved: governor is schedutil", final=True)
    assert context.require_gate("G2-final")["failed_gate"] == failed
    assert "G2-initial" not in context.ledger["gates"]
    with pytest.raises(campaign.CampaignError):
        context.waive_g2("", final=True)


def test_final_g1_waiver_needs_a_failed_gate_and_a_reason_and_keeps_the_flags(tmp_path):
    plan = tmp_path / "plan.json"
    campaign.freeze(plan, 42)
    context = campaign.Campaign(plan, tmp_path / "results", tmp_path / "data")
    with pytest.raises(campaign.CampaignError):
        context.waive_g1("no failed gate yet")
    failed = {"status": "fail", "flagged": [{"library": "transbigdata", "operation": "jump_lengths"}]}
    context.ledger["gates"]["G1-final"] = failed
    with pytest.raises(campaign.CampaignError):
        context.require_gate("G1-final")
    with pytest.raises(campaign.CampaignError):
        context.waive_g1("  ")
    context.waive_g1("owner reviewed the flagged pairs")
    assert context.require_gate("G1-final")["failed_gate"] == failed
    context.ledger["gates"]["G1-initial"] = failed
    with pytest.raises(campaign.CampaignError):
        context.require_gate("G1-initial")


def test_lock_refuses_competitor_but_child_mode_is_exempt(tmp_path, monkeypatch):
    monkeypatch.setenv(campaign_lock.LOCK_PATH, str(tmp_path / "host.lock"))
    cmd = [sys.executable, "-m", "benchmarks._common.campaign_lock"]
    with campaign_lock.campaign_lock() as fd:
        assert campaign_lock.lock_fds() == (fd,)
        with campaign_lock.campaign_lock() as nested:
            assert nested == fd
        other = {key: value for key, value in os.environ.items() if key not in {campaign_lock.LOCK_TOKEN, campaign_lock.LOCK_FD}}
        result = subprocess.run([*cmd, "--", sys.executable, "-c", "raise AssertionError"], env=other, capture_output=True, text=True)
        assert result.returncode == 2 and "another benchmark holds" in result.stderr
        result = subprocess.run([*cmd, "--check"], pass_fds=(fd,), check=False)
        assert result.returncode == 0
        checked = []
        tester = campaign_lock.campaign_entrypoint(lambda argv: checked.append(argv))
        monkeypatch.delenv(campaign_lock.LOCK_TOKEN)
        assert tester(["--child-mode", "run"]) is None
        assert checked == [["--child-mode", "run"]]
    assert subprocess.run([*cmd, "--", sys.executable, "-c", "pass"], check=False).returncode == 0


def test_kill_after_three_and_resume_from_checkpoint_files(tmp_path, monkeypatch):
    plan = tmp_path / "plan.json"
    campaign.freeze(plan, 42)
    context = campaign.Campaign(plan, tmp_path / "results_smoke", tmp_path / "data", smoke=True)
    context.ledger["code_hash"] = "code"
    unit = campaign.UNITS[0]
    cases = []
    for number in range(5):
        cases.append({
            "case_file": f"{number}.json", "checkpoint": str(tmp_path / "checks" / f"{number}.json"),
            "code_hash": "code", "data_file_sha256": "data", "iterations_requested": 5, "threads": "default",
            "data_order": "sorted_file", "fresh_input_per_call": True, "timeout_seconds": 1800,
        })
    spec = tmp_path / "cases.json"
    spec.write_text(json.dumps(cases))
    script = tmp_path / "fake_runner.py"
    script.write_text(
        "import json, os, signal, sys\n"
        "from pathlib import Path\n"
        "for i, row in enumerate(json.loads(Path(sys.argv[1]).read_text()), 1):\n"
        "    path = Path(row['checkpoint'])\n"
        "    if not path.exists():\n"
        "        path.parent.mkdir(exist_ok=True)\n"
        "        path.write_text(json.dumps({**row, 'status': 'ok'}))\n"
        "        with open(sys.argv[2], 'a') as log: log.write(str(i) + '\\n')\n"
        "    if i == int(os.environ.get('FASTMOB_BENCH_SMOKE_INTERRUPT_AFTER', 0)):\n"
        "        os.kill(os.getpid(), signal.SIGKILL)\n"
    )
    observed = tmp_path / "calls.log"
    ctx_env = {"fastmob": {"env_id": "fixture"}}
    monkeypatch.setenv(campaign_lock.LOCK_PATH, str(tmp_path / "host.lock"))
    with campaign_lock.campaign_lock():
        context.run_unit(unit, cases, [sys.executable, str(script), str(spec), str(observed)], ctx_env, "code")
    assert observed.read_text().splitlines() == ["1", "2", "3", "4", "5"]
    assert context.ledger["smoke_resume"]["status"] == "pass"
    assert context.status()["units"][unit.name]["status"] == "done"
    Path(cases[-1]["checkpoint"]).unlink()
    assert context.status()["units"][unit.name]["status"] == "partial"


def test_data_lock_refuses_changed_input(tmp_path):
    path = tmp_path / "synthetic.csv"
    path.write_text("user\n01\n")
    lock = {"plan_sha256": "plan", "files": {
        str(path): {**campaign.file_signature(path), "sha256": datasets.file_sha256(path)},
    }}
    campaign.verify_data_lock(lock, "plan", rehash=True)
    path.write_text("user\n001\n")
    with pytest.raises(campaign.CampaignError, match="locked input changed"):
        campaign.verify_data_lock(lock, "plan")


def test_estimate_clips_sublinear_growth_and_censors_after_predicted_timeout():
    assert campaign.forecast([(100, 10), (1000, 20)], [1000, 2000, 10_000, 20_000], 180) == pytest.approx(240)
    assert campaign.forecast([(100, 10), (1000, None)], [1000, 2000], 180) == 360


def test_threads1_passes_each_runner_only_libraries_it_accepts(tmp_path):
    driver = campaign.Campaign(campaign.PLAN_FILE, tmp_path / "results", datasets.DATA_DIR)
    driver.ledger["multi_threaded_libraries"] = ["fastmob", "humobi", "movingpandas", "skmob", "trackintel"]
    for stage, runner in (("A1", pp), ("B1", ms)):
        command, _ = driver.arguments(campaign.Unit(stage, "1", "speed"), "host")
        options = runner.parse_args(command[2:])
        assert set(options.case_libraries) == set(driver.ledger["multi_threaded_libraries"]) & set(runner.LIBRARIES)
