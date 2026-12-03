"""Java discovery / skip logic and prepare_geolife's failure message (no Spark or Java needed)."""

from __future__ import annotations

import importlib.util
import stat
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SPARK_DIR = REPO_ROOT / "benchmarks" / "sparkmobility"


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SPARK_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def runner():
    return _load("extras_spark_runner", "run_table_benchmarks.py")


def _fake_jdk(root: Path, name: str, version: str = "11.0.21") -> Path:
    home = root / name
    (home / "bin").mkdir(parents=True)
    java = home / "bin" / "java"
    java.write_text(f'#!/bin/sh\necho \'openjdk version "{version}" 2024-01-01\' >&2\n')
    java.chmod(java.stat().st_mode | stat.S_IXUSR)
    return home


def _fake_java_on_path(directory: Path, version: str) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    java = directory / "java"
    java.write_text(f'#!/bin/sh\necho \'openjdk version "{version}" 2024-01-01\' >&2\n')
    java.chmod(java.stat().st_mode | stat.S_IXUSR)


def test_env_variables_take_precedence(runner, tmp_path):
    spark_home = _fake_jdk(tmp_path, "spark")
    java_home = _fake_jdk(tmp_path, "other")
    env = {"SPARKMOBILITY_JAVA_HOME": str(spark_home), "JAVA_HOME": str(java_home), "PATH": ""}
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") == spark_home
    env.pop("SPARKMOBILITY_JAVA_HOME")
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") == java_home


def test_java_home_must_be_version_11_but_explicit_var_is_trusted(runner, tmp_path):
    jdk17 = _fake_jdk(tmp_path, "jdk17", "17.0.9")
    env = {"JAVA_HOME": str(jdk17), "PATH": ""}
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") is None
    env["SPARKMOBILITY_JAVA_HOME"] = str(jdk17)
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") == jdk17


def test_toolchain_skip_is_not_checkpointed(runner, tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "find_java_home", lambda *a, **k: None)
    args = runner.parse_args(["--output-dir", str(tmp_path / "out"), "--stage-dir", str(tmp_path / "stage"),
                              "--names", "stay_count", "--orders", "sorted", "--case-libraries", "sparkmobility"])
    assert runner.run_suite(args) == 0
    assert list((tmp_path / "out" / "checkpoints").glob("*.json")) == []


def test_invalid_env_falls_through_to_glob(runner, tmp_path):
    jvm = tmp_path / "jvm"
    expected = _fake_jdk(jvm, "java-11-openjdk-amd64")
    _fake_jdk(jvm, "java-17-openjdk-amd64")
    env = {"JAVA_HOME": str(tmp_path / "missing"), "PATH": ""}
    assert runner.find_java_home(env, jvm_root=jvm) == expected


def test_path_java_must_be_version_11(runner, tmp_path):
    bin_dir = tmp_path / "jdk" / "bin"
    _fake_java_on_path(bin_dir, "17.0.9")
    env = {"PATH": str(bin_dir)}
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") is None
    _fake_java_on_path(bin_dir, "11.0.21")
    assert runner.find_java_home(env, jvm_root=tmp_path / "none") == bin_dir.parent


def test_no_java_returns_none_and_case_is_skipped(runner, tmp_path, monkeypatch):
    for var in ("SPARKMOBILITY_JAVA_HOME", "JAVA_HOME"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(runner, "find_java_home", lambda *a, **k: None)
    assert "Java 11 not found" in runner.sparkmobility_skip_reason()
    case = runner.Case("sparkmobility", "stay_count", None, "sorted")
    args = type("A", (), {})()
    monkeypatch.setattr(runner, "venv_python", lambda library: Path(sys.executable))
    result = runner.run_timed_child(case, "run", args)
    assert result["status"] == "skipped"
    assert "Java 11 not found" in result["reason"]


def test_default_stage_dir_is_not_machine_specific(runner, monkeypatch, tmp_path):
    monkeypatch.delenv("SPARKMOBILITY_STAGE_DIR", raising=False)
    assert runner.default_stage_dir(tmp_path) == tmp_path / "stage/sparkmobility"
    monkeypatch.setenv("SPARKMOBILITY_STAGE_DIR", "/somewhere/else")
    assert runner.default_stage_dir(tmp_path) == Path("/somewhere/else")
    assert runner.default_stage_dir(tmp_path, campaign_root=tmp_path) == tmp_path / "stage/sparkmobility"
    assert "/mnt/raid5" not in (SPARK_DIR / "run_table_benchmarks.py").read_text()


def test_smoke_stage_uses_its_own_input_hash_directory(runner, monkeypatch, tmp_path):
    source = tmp_path / "input.csv"
    source.write_text("user\na\n")
    monkeypatch.setattr(runner, "RAW_CSV", source)
    monkeypatch.setenv("SPARKMOBILITY_STAGE_DIR", str(tmp_path / "legacy"))
    smoke = tmp_path / "results_smoke"
    real = tmp_path / "results"
    smoke_base = runner.default_stage_dir(smoke / "runs/host/default/sparkmobility")
    real_base = runner.default_stage_dir(real, campaign_root=real)
    old = runner.case_stage_dir(smoke_base, "fastmob", "raw")
    assert old.parent == smoke / "stage/sparkmobility"
    assert runner.case_stage_dir(real_base, "fastmob", "raw") == real / "stage/sparkmobility" / old.name
    replacement = source.with_suffix(".new")
    replacement.write_text("user\nb\n")
    replacement.replace(source)
    assert runner.case_stage_dir(smoke_base, "fastmob", "raw") != old
    with pytest.raises(SystemExit):
        runner.parse_args(["--output-dir", str(smoke / "sparkmobility"), "--stage-dir", str(real_base)])


def test_prepare_geolife_fails_with_pointer_when_inputs_missing(tmp_path, capsys):
    prepare = _load("extras_spark_prepare", "prepare_geolife.py")
    assert prepare.main(data_dir=tmp_path) == 1
    err = capsys.readouterr().err
    assert "scripts/fetch_data.sh --full" in err
    assert "geolife_sorted_full.csv" in err
    assert list(tmp_path.iterdir()) == []  # nothing is written or rewritten


def test_prepare_geolife_writes_only_parquet_and_meta(tmp_path):
    import pandas as pd
    prepare = _load("extras_spark_prepare2", "prepare_geolife.py")
    rows = pd.DataFrame(
        {
            "user": ["000", "000", "001"],
            "check-in_time": ["2008-10-23 02:53:04", "2008-10-23 02:53:10", "2008-10-24 02:53:04"],
            "latitude": [39.9, 39.91, 40.0],
            "longitude": [116.3, 116.31, 116.4],
        }
    )
    rows.to_csv(tmp_path / "geolife_sorted_full.csv", index=False)
    rows.iloc[::-1].to_csv(tmp_path / "geolife_unsorted_full.csv", index=False)
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    assert prepare.main(data_dir=tmp_path) == 0
    for name, content in before.items():
        assert (tmp_path / name).read_bytes() == content
    assert (tmp_path / "geolife_sparkmobility_sorted.parquet").exists()
    assert (tmp_path / "geolife_sparkmobility_unsorted.parquet").exists()
    assert (tmp_path / "geolife_sparkmobility_meta.json").exists()
