from pathlib import Path

from benchmarks._common import runner
from benchmarks.measures import run_table_benchmarks as ms
from benchmarks.preprocessing import run_table_benchmarks as pp
from benchmarks.sparkmobility import run_table_benchmarks as spark
from scripts import campaign

REPO = Path(__file__).resolve().parents[2]


def test_wave1_documented_runner_flags_and_defaults():
    coverage = (REPO / "docs/coverage_matrix.md").read_text(encoding="utf-8")
    methodology = (REPO / "METHODOLOGY.md").read_text(encoding="utf-8")
    assert all(flag in coverage for flag in ("--phase speed|memory|all", "--rungs", "--ladder", "--order both", "--list-cases"))
    for module in (pp, ms):
        args = module.parse_args([
            "--phase", "memory", "--rungs", "test", "--ladder", "ladder.json", "--order", "both", "--list-cases",
        ])
        assert (args.phase, args.rungs, args.ladder.name, args.order, args.list_cases) == ("memory", ["test"], "ladder.json", "both", True)
        assert args.iterations == runner.DEFAULT_ITERATIONS == 5
        assert args.case_timeout_seconds == runner.DEFAULT_CHILD_TIMEOUT == 1800
    args = spark.parse_args(["--threads", "1"])
    assert args.case_timeout_seconds == args.stage_timeout_seconds == 1800 and args.spark_cores == 1
    assert all(variable in methodology for variable in runner.THREAD_LIMIT_ENV)
    assert runner.STEADY_MEMORY_DECAY in methodology


def test_documented_campaign_commands_parse_and_rungs_follow_frozen_plan():
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    coverage = (REPO / "docs/coverage_matrix.md").read_text(encoding="utf-8")
    for command in ("preflight", "smoke", "status", "estimate", "run"):
        assert f"scripts/campaign.py {command}" in readme
        assert campaign.parse_args([command]).command == command
    assert campaign.parse_args(["estimate", "--accept", "owner approval"]).accept == "owner approval"
    assert campaign.parse_args(["status", "--smoke"]).smoke
    for rungs in campaign.frozen_plan(42)["measured_rungs"].values():
        assert ", ".join(rungs) in coverage
