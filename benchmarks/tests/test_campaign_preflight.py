from types import SimpleNamespace

import pytest

from benchmarks._common import env, metadata, runner
from benchmarks.sparkmobility import run_table_benchmarks as sparkmobility
from scripts import campaign_preflight
from tests.e2e_helpers import stub_clock


def test_cpu_governor_turbo_smt_and_counter_use_stubbed_files(tmp_path):
    for name, value in {
        "cpu0/cpufreq/scaling_governor": "performance",
        "cpu1/cpufreq/scaling_governor": "schedutil",
        "intel_pstate/no_turbo": "0",
        "smt/control": "on",
    }.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value + "\n")
    (tmp_path / "cpu2").mkdir()
    assert metadata.cpu_policy_facts(tmp_path) == {
        "cpu_governors": {"cpu0": "performance", "cpu1": "schedutil", "cpu2": None},
        "turbo": {"intel_pstate_no_turbo": "0", "cpufreq_boost": None},
        "smt": "on",
    }
    assert not metadata.clear_refs_available(tmp_path / "absent" / "clear_refs")
    assert metadata.clear_refs_available(tmp_path / "clear_refs")


def test_interpreter_inventory_and_pin_validation(tmp_path, monkeypatch):
    pins = tmp_path / "skmob.txt"
    pins.write_text("# python 3.11\nscikit_mobility==1.3.1\nNumPy==1.26.4\n")
    python = tmp_path / "env" / "bin" / "python"
    monkeypatch.setattr(env, "resolve_python", lambda library, warn: python)
    installed = (("numpy", "1.26.4"), ("scikit-mobility", "1.3.1"))
    monkeypatch.setattr(metadata, "interpreter_inventory", lambda target: ("3.11.15", installed))
    result = metadata.preflight_environment("skmob", pins)
    assert result["env_id"].startswith("scikit-mobility-1.3.1+")
    assert result["python"] == str(python)
    assert result["versions"] == dict(installed)
    with pytest.raises(ValueError, match="expected Python 3.11"):
        metadata.verify_environment_pins(pins, "3.12.0", installed)
    with pytest.raises(ValueError, match="missing=.*numpy"):
        metadata.verify_environment_pins(pins, "3.11.15", installed[1:])
    with pytest.raises(ValueError, match="extra=.*pandas"):
        metadata.verify_environment_pins(pins, "3.11.15", (*installed, ("pandas", "2.0")))


def test_spark_threads1_limits_python_and_spark_argv(tmp_path, monkeypatch):
    python = tmp_path / "env" / "bin" / "python"
    monkeypatch.setattr(sparkmobility, "venv_python", lambda library: python)
    monkeypatch.setattr(sparkmobility, "RAW_CSV", tmp_path / "missing.csv")
    stub_clock(monkeypatch, sparkmobility)
    seen = {}

    def fake_popen(cmd, *, env, **kwargs):
        seen.update(argv=cmd, env=env)
        return SimpleNamespace(
            returncode=0,
            communicate=lambda **kwargs: (sparkmobility.RESULT_MARKER + '{"status":"ok"}', ""),
        )

    subprocess = SimpleNamespace(**vars(sparkmobility.subprocess))
    subprocess.Popen = fake_popen
    monkeypatch.setattr(sparkmobility, "subprocess", subprocess)
    args = sparkmobility.parse_args(["--threads", "1", "--spark-cores", "40"])
    result = sparkmobility.run_timed_child(sparkmobility.Case("fastmob", "stay_grid", "pandas", "raw"), "run", args)
    assert result["status"] == "ok"
    assert seen["argv"][seen["argv"].index("--spark-cores") + 1] == "1"
    assert {key: seen["env"][key] for key in runner.THREAD_LIMIT_ENV} == runner.THREAD_LIMIT_ENV
    assert {"NUMEXPR_NUM_THREADS", "NUMBA_NUM_THREADS"} <= runner.THREAD_LIMIT_ENV.keys()


def test_resource_requirements_scale_with_the_inputs(tmp_path):
    with pytest.raises(campaign_preflight.PreflightError, match="no campaign input"):
        campaign_preflight.resource_requirements(tmp_path)
    (tmp_path / "geolife_sorted_full.csv").write_bytes(b"x" * 100)
    (tmp_path / "brightkite_users_full.csv").write_bytes(b"x" * 40)
    assert campaign_preflight.resource_requirements(tmp_path) == {
        "memory_required_bytes": 100 * campaign_preflight.RAM_PER_LARGEST_INPUT_BYTE,
        "disk_required_bytes": 140 * campaign_preflight.DISK_PER_INPUT_BYTE,
    }


@pytest.mark.parametrize("memory,refused", [(10**12, False), (1, True)])
def test_preflight_records_governor_and_resources(tmp_path, monkeypatch, memory, refused):
    (tmp_path / "geolife_sorted_full.csv").write_bytes(b"x" * 100)
    monkeypatch.setattr(metadata, "host_provenance", lambda model: {
        "cpu_governors": {"cpu0": "powersave"}, "turbo": {}, "smt": "on"})
    monkeypatch.setattr(metadata, "clear_refs_available", lambda *args: True)
    monkeypatch.setattr(campaign_preflight, "environment_facts", lambda version: ({}, {}))
    monkeypatch.setattr(campaign_preflight, "memory_available", lambda: memory)
    monkeypatch.setattr(campaign_preflight, "sample_cpu_load", lambda: [])
    run = lambda: campaign_preflight.preflight(tmp_path / "root", "0.3.4", data_dir=tmp_path)
    if refused:
        with pytest.raises(campaign_preflight.PreflightError, match="available RAM"):
            run()
    else:
        facts, _ = run()
        assert facts["cpu_governor_performance"] is False
        assert facts["memory_required_bytes"] == 2000


def test_only_named_foreign_commands_are_ignored():
    from scripts import campaign_preflight as pf

    sample = [{"pid": 1, "command": "md126_resync", "cpu_percent": 23.0},
              {"pid": 2, "command": "rustc", "cpu_percent": 40.0},
              {"pid": 3, "command": "bash", "cpu_percent": 1.0}]
    heavy, ignored = pf.split_foreign_load(sample, {"md126_resync"})
    assert [row["command"] for row in heavy] == ["rustc"]
    assert [row["command"] for row in ignored] == ["md126_resync"]


def test_foreign_command_patterns_may_end_with_a_star():
    from scripts import campaign_preflight as pf

    sample = [{"pid": 1, "command": "kworker/4:1H-kblockd", "cpu_percent": 7.0},
              {"pid": 2, "command": "kworkerish", "cpu_percent": 9.0}]
    heavy, ignored = pf.split_foreign_load(sample, {"kworker/*"})
    assert [row["command"] for row in heavy] == ["kworkerish"] and len(ignored) == 1
