"""Keep synthetic runner tests on a test-only lock file."""

import pytest


@pytest.fixture(autouse=True)
def isolated_campaign_lock(tmp_path, monkeypatch):
    monkeypatch.setenv("FASTMOB_BENCH_LOCK", str(tmp_path / "benchmark.lock"))
    monkeypatch.delenv("FASTMOB_BENCH_LOCK_FD", raising=False)
    monkeypatch.delenv("FASTMOB_BENCH_LOCK_TOKEN", raising=False)
