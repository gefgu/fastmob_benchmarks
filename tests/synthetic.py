"""Deterministic synthetic stand-ins for the benchmark datasets.

Small, seeded (``numpy.random.default_rng``) frames that reproduce the *schema*
of the real inputs, so tests never read ``data/`` and never need the (license-
encumbered) Brightkite/GeoLife derivatives:

* Brightkite-like: ``user, check-in_time, latitude, longitude, location_id``
* GeoLife-like:    ``user, check-in_time, latitude, longitude`` (zero-padded string users)
* YJMob-like:      ``uid, timestamp, lat, lon``

``write_fixture_set`` writes the sorted/unsorted file pairs under the names the
harnesses expect (``brightkite_sorted_4M.csv`` / ``brightkite_unsorted_4M.csv``,
``geolife_sorted_full.csv`` / ``geolife_unsorted_full.csv``, ...). The unsorted
file is the sorted one with rows shuffled by ``sample(frac=1.0, random_state=42)``,
exactly the rule ``scripts/build_derived_data.py`` applies to the real data.
"""
from __future__ import annotations

import gzip
from pathlib import Path

import numpy as np
import pandas as pd

from benchmarks._common import datasets

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location_id"]
GEOLIFE_COLUMNS = ["user", "check-in_time", "latitude", "longitude"]
SHUFFLE_SEED = 42


def _location_ids(rng: np.random.Generator, n_places: int) -> list[str]:
    return [f"{int(rng.integers(0, 2**62)):016x}{i:016x}" for i in range(n_places)]


def brightkite_raw_frame(n_users: int = 12, max_rows: int = 40, seed: int = 0) -> pd.DataFrame:
    """Brightkite rows in *raw file order* (users in order, newest check-in first per user)."""
    rng = np.random.default_rng(seed)
    places = _location_ids(rng, 30)
    centres = np.column_stack([rng.uniform(25, 50, 30), rng.uniform(-120, -75, 30)])
    frames = []
    for user in range(n_users):
        n = int(rng.integers(3, max_rows + 1))
        start = pd.Timestamp("2009-02-01", tz="UTC") + pd.Timedelta(days=int(rng.integers(0, 30)))
        offsets = np.sort(rng.choice(400 * 3600, size=n, replace=False))
        stamps = start + pd.to_timedelta(offsets, unit="s")
        idx = rng.integers(0, len(places), n)
        frames.append(
            pd.DataFrame(
                {
                    "user": user,
                    "check-in_time": stamps.strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "latitude": np.round(centres[idx, 0] + rng.normal(0, 0.002, n), 6),
                    "longitude": np.round(centres[idx, 1] + rng.normal(0, 0.002, n), 6),
                    "location_id": [places[i] for i in idx],
                }
            ).iloc[::-1]  # SNAP lists each user's check-ins newest-first
        )
    return pd.concat(frames, ignore_index=True)[BRIGHTKITE_COLUMNS]


def brightkite_like(n_users: int = 12, max_rows: int = 40, seed: int = 0) -> pd.DataFrame:
    """Cleaned Brightkite frame stable-sorted by (user, check-in_time)."""
    raw = brightkite_raw_frame(n_users, max_rows, seed)
    key = pd.to_datetime(raw["check-in_time"], utc=True)
    return raw.assign(_k=key).sort_values(["user", "_k"], kind="mergesort").drop(columns="_k").reset_index(drop=True)


def geolife_like(n_users: int = 6, rows_per_user: int = 60, seed: int = 0) -> pd.DataFrame:
    """Dense 5-second GPS random walks near Beijing, sorted by (user, time); users are '000', '001', ..."""
    rng = np.random.default_rng(seed)
    frames = []
    for u in range(n_users):
        n = int(rows_per_user + rng.integers(0, 20))
        start = pd.Timestamp("2008-10-23 02:53:04") + pd.Timedelta(seconds=int(rng.integers(0, 10**6)))
        stamps = start + pd.to_timedelta(np.arange(n) * 5, unit="s")
        steps = rng.normal(0, 2e-4, (n, 2)).cumsum(axis=0)
        frames.append(
            pd.DataFrame(
                {
                    "user": f"{u:03d}",
                    "check-in_time": stamps.strftime("%Y-%m-%d %H:%M:%S"),
                    "latitude": np.round(39.98 + steps[:, 0], 6),
                    "longitude": np.round(116.32 + steps[:, 1], 6),
                }
            )
        )
    return pd.concat(frames, ignore_index=True)[GEOLIFE_COLUMNS]


def yjmob_like(n_users: int = 8, rows_per_user: int = 50, seed: int = 0) -> pd.DataFrame:
    """YJMob100K-shaped frame: ``uid, timestamp (datetime), lat, lon`` over a small Tokyo-area box."""
    rng = np.random.default_rng(seed)
    n = n_users * rows_per_user
    uid = np.repeat(np.arange(n_users), rows_per_user)
    ts = pd.to_datetime(np.tile(np.arange(rows_per_user), n_users) * 1800 + 1_600_000_000, unit="s")  # 30-minute grid
    return pd.DataFrame(
        {
            "uid": uid.astype("int64"),
            "timestamp": ts,
            "lat": np.round(35.65 + rng.normal(0, 0.03, n), 6),
            "lon": np.round(139.70 + rng.normal(0, 0.03, n), 6),
        }
    )


def shuffled(df: pd.DataFrame, seed: int = SHUFFLE_SEED) -> pd.DataFrame:
    """The repo's rule for the "Indexed" ordering: same rows, ``sample(frac=1.0, random_state=42)``."""
    return df.sample(frac=1.0, random_state=seed).reset_index(drop=True)


def with_location_id(df: pd.DataFrame, precision: int = 3) -> pd.DataFrame:
    """GeoLife ``*_locid.csv`` rule: ``round(lat, p)_round(lon, p)`` as strings."""
    out = df.copy()
    out["location_id"] = out["latitude"].round(precision).astype(str) + "_" + out["longitude"].round(precision).astype(str)
    return out


def write_brightkite_raw_gz(path: Path, n_users: int = 12, max_rows: int = 40, seed: int = 0) -> Path:
    """Write a SNAP-format (tab separated, no header, newest-first) gzip, incl. one row with a missing latitude."""
    raw = brightkite_raw_frame(n_users, max_rows, seed)
    lines = ["\t".join(str(v) for v in row) for row in raw.itertuples(index=False)]
    lines.append(f"{n_users - 1}\t2009-03-01T00:00:00Z\t\t\t")  # a blank-coordinate row the loader must drop
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    return path


def write_geolife_plt_tree(root: Path, n_users: int = 4, files_per_user: int = 2, rows: int = 20, seed: int = 0) -> Path:
    """Write ``<root>/<NNN>/Trajectory/<stamp>.plt`` files in the real GeoLife layout; returns ``root`` (the Data/ dir)."""
    rng = np.random.default_rng(seed)
    root = Path(root)
    for u in range(n_users):
        traj_dir = root / f"{u:03d}" / "Trajectory"
        traj_dir.mkdir(parents=True, exist_ok=True)
        for f in range(files_per_user):
            start = pd.Timestamp("2008-10-23 02:53:04") + pd.Timedelta(days=int(f) + 3 * u)
            steps = rng.normal(0, 2e-4, (rows, 2)).cumsum(axis=0)
            header = ["Geolife trajectory", "WGS 84", "Altitude is in Feet", "Reserved 3", "0,2,255,My Track,0,0,2,8421376", "0"]
            body = []
            for i in range(rows):
                t = start + pd.Timedelta(seconds=5 * i)
                body.append(
                    f"{39.98 + steps[i, 0]:.6f},{116.32 + steps[i, 1]:.6f},0,492,"
                    f"{39744 + i / 17280:.10f},{t:%Y-%m-%d},{t:%H:%M:%S}"
                )
            (traj_dir / f"{start:%Y%m%d%H%M%S}.plt").write_text("\n".join(header + body) + "\n", encoding="utf-8")
    return root


def write_fixture_set(directory: Path, seed: int = 0) -> dict[str, Path]:
    """Write sorted/unsorted dataset pairs under ``directory`` using the production file names."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    out: dict[str, Path] = {}

    bk = brightkite_like(seed=seed)
    heads = {"1k": 40, "10k": 120, "100k": 240, "1M": 360, "4M": len(bk)}
    for label, rows in heads.items():  # tiny stand-ins: every tier is a prefix of the same sorted frame
        out[f"brightkite_sorted_{label}"] = directory / f"brightkite_sorted_{label}.csv"
        bk.head(rows).to_csv(out[f"brightkite_sorted_{label}"], index=False)
    bk_users = bk["user"].unique()
    for n_users, label in ((500, "n500"), (2_000, "n2000"), (2_757, "n2757_1M"), (8_000, "n8000"), (20_000, "n20000"), (51_406, "full")):
        out[f"brightkite_users_{label}"] = directory / f"brightkite_users_{label}.csv"
        bk[bk["user"].isin(set(bk_users[:n_users]))].to_csv(out[f"brightkite_users_{label}"], index=False)
    out["brightkite_unsorted_4M"] = directory / "brightkite_unsorted_4M.csv"
    shuffled(bk).to_csv(out["brightkite_unsorted_4M"], index=False)

    gl = geolife_like(seed=seed)
    out["geolife_sorted_full"] = directory / "geolife_sorted_full.csv"
    gl.to_csv(out["geolife_sorted_full"], index=False)
    out["geolife_unsorted_full"] = directory / "geolife_unsorted_full.csv"
    shuffled(gl).to_csv(out["geolife_unsorted_full"], index=False)
    users = gl["user"].unique()
    for n_users, label in ((5, "n5"), (20, "n20"), (60, "n60")):  # user-prefix tiers, clamped like the real builder
        out[f"geolife_sorted_{label}"] = directory / f"geolife_sorted_{label}.csv"
        gl[gl["user"].isin(set(users[:n_users]))].to_csv(out[f"geolife_sorted_{label}"], index=False)
    out["geolife_full_locid"] = directory / "geolife_full_locid.csv"
    with_location_id(gl).to_csv(out["geolife_full_locid"], index=False)

    yj = yjmob_like(seed=seed)
    out["yjmob_parquet"] = directory / datasets.yjmob_path().name
    yj.to_parquet(out["yjmob_parquet"], index=False)
    out["yjmob_csv"] = directory / "yjmob_wgs84_simple.csv"
    yj.to_csv(out["yjmob_csv"], index=False)
    return out
