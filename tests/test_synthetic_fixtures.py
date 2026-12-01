"""The synthetic fixtures are deterministic and follow the sorted/unsorted file-pair convention."""
from __future__ import annotations

import pandas as pd

from benchmarks._common import datasets
from tests import synthetic


def test_generators_are_deterministic():
    pd.testing.assert_frame_equal(synthetic.brightkite_like(seed=3), synthetic.brightkite_like(seed=3))
    pd.testing.assert_frame_equal(synthetic.geolife_like(seed=3), synthetic.geolife_like(seed=3))
    pd.testing.assert_frame_equal(synthetic.yjmob_like(seed=3), synthetic.yjmob_like(seed=3))
    assert not synthetic.geolife_like(seed=1).equals(synthetic.geolife_like(seed=2))


def test_schemas():
    bk, gl, yj = synthetic.brightkite_like(), synthetic.geolife_like(), synthetic.yjmob_like()
    assert list(bk.columns) == ["user", "check-in_time", "latitude", "longitude", "location_id"]
    assert list(gl.columns) == ["user", "check-in_time", "latitude", "longitude"]
    assert list(yj.columns) == ["uid", "timestamp", "lat", "lon"]
    assert bk["user"].is_monotonic_increasing and gl["user"].is_monotonic_increasing
    assert gl["user"].iloc[0] == "000"
    # the real YJMob parquet carries datetimes: runners add pl.duration(...) to it, which fails on epoch integers
    assert pd.api.types.is_datetime64_any_dtype(yj["timestamp"])
    assert yj.groupby("uid")["timestamp"].apply(lambda t: t.is_monotonic_increasing).all()


def test_fixture_set_pairs_have_same_rows_in_different_order(synthetic_data_dir):
    for sorted_name in ("brightkite_sorted_4M.csv", "geolife_sorted_full.csv"):
        sorted_path = synthetic_data_dir / sorted_name
        unsorted_path = datasets.unsorted_counterpart(sorted_path)
        a, b = pd.read_csv(sorted_path, dtype=str), pd.read_csv(unsorted_path, dtype=str)
        assert len(a) == len(b)
        assert not a.equals(b)
        cols = list(a.columns)
        pd.testing.assert_frame_equal(
            a.sort_values(cols).reset_index(drop=True), b.sort_values(cols).reset_index(drop=True)
        )
        assert b["user"].is_monotonic_increasing is False
    assert (synthetic_data_dir / "yjmob_wgs84_simple.parquet").is_file()


def test_raw_inputs_roundtrip(brightkite_raw_gz, geolife_plt_root):
    raw = pd.read_csv(brightkite_raw_gz, sep="\t", header=None)
    assert raw.shape[1] == 5 and raw.isna().any().any()  # includes the blank-coordinate row
    assert len(list(geolife_plt_root.glob("*/Trajectory/*.plt"))) == 8
