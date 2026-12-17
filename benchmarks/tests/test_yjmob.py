import json

import pandas as pd
import pytest

from scripts import verify_yjmob


def test_reconversion_matches_by_content_and_changed_rows_do_not(tmp_path):
    frame = pd.DataFrame({"uid": [0, 1], "timestamp": pd.to_datetime(["2019-09-15 00:30", "2019-09-16 01:00"]),
                          "lat": [35.1, 35.2], "lon": [137.1, 137.2]})
    reference, again, other = (tmp_path / name for name in ("a.parquet", "b.parquet", "c.parquet"))
    frame.to_parquet(reference, compression="zstd")
    frame.assign(lat=frame.lat + 1e-12).to_parquet(again, compression="snappy")
    frame.assign(lat=frame.lat + 1e-3).to_parquet(other)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"sources": [{"name": "yjmob100k", "sha256": verify_yjmob.file_sha256(reference),
                                                 "content_sha256": verify_yjmob.content_sha256(reference)}]}))
    assert verify_yjmob.verify(reference, manifest) == "file"
    assert verify_yjmob.verify(again, manifest) == "content"
    with pytest.raises(ValueError, match="not the reference"):
        verify_yjmob.verify(other, manifest)
