import json
import shutil

from scripts import campaign, campaign_paths
from scripts.build_user_ladder import DatasetSpec, build_user_ladder


def test_paths_round_trip_and_old_checkouts_are_translated(tmp_path):
    repo = tmp_path / "repo"
    bases = [("root", repo / "results"), ("data", repo / "data"), ("repo", repo)]
    value = {f"{repo}/results/a.json": [f"{repo}/data/x.csv", f"{repo}/scripts", "See /elsewhere", 3, None]}
    encoded = campaign_paths.encode(value, bases)
    assert encoded == {"{root}/a.json": ["{data}/x.csv", "{repo}/scripts", "See /elsewhere", 3, None]}
    assert campaign_paths.decode(encoded, bases) == value
    old = {"checkpoint": "/old/checkout/results/a.json"}
    assert campaign_paths.decode(old, bases, "/old/checkout", repo) == {"checkpoint": f"{repo}/results/a.json"}


def test_moved_checkout_keeps_its_ledger_and_data_lock(tmp_path):
    spec = DatasetSpec("toy", "toy_sorted.csv", None, (1, 2), ())
    first = tmp_path / "first"
    data = first / "data"
    data.mkdir(parents=True)
    (data / "toy_sorted.csv").write_text("user,x\n" + "".join(f"{u},{i}\n" for u in "ab" for i in range(20)))
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"schema_version": 1, "wave": 1, "iterations": 5, "timeout_seconds": 1800}))

    def opened(checkout):
        item = campaign.Campaign(plan, checkout / "results", checkout / "data")
        build_user_ladder(item.data_dir, item.ladder.parent, 42, (spec,))
        return item

    before = opened(first)
    before.data_lock()
    before.ledger["units"]["u"] = {"cases": [{"checkpoint": str(first / "results" / "runs" / "c.json")}]}
    before.save()
    assert str(first) not in before.ledger_path.read_text() + before.lock_path.read_text()

    second = tmp_path / "deeper" / "second"
    shutil.copytree(first, second)
    shutil.rmtree(first)
    after = opened(second)
    assert after.ledger["units"]["u"]["cases"][0]["checkpoint"] == str(second / "results" / "runs" / "c.json")
    lock = after.data_lock()
    campaign.verify_data_lock(lock, after.plan_sha)
    assert str(second / "data" / "toy_sorted.csv") in lock["files"]


def test_absolute_ledger_from_older_code_is_migrated(tmp_path):
    root = tmp_path / "results"
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"schema_version": 1, "wave": 1, "iterations": 5, "timeout_seconds": 1800}))
    item = campaign.Campaign(plan, root, tmp_path / "data")
    item.state.mkdir(parents=True)
    item.ledger["smoke_resume"] = {"checkpoints": {str(root / "a.json"): "sha"}}
    item.ledger_path.write_text(json.dumps(item.ledger))
    campaign.Campaign(plan, root, tmp_path / "data").migrate()
    assert json.loads(item.ledger_path.read_text())["smoke_resume"]["checkpoints"] == {"{root}/a.json": "sha"}
