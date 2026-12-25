"""Verify the MoveTK C++ drivers against fastmob on the benchmark inputs. Nothing here is timed.

For each operation the MoveTK driver and the fastmob function run on the same input, and the outputs are compared:

- outliers (greedy, zheng): the kept row indices of every user, on the 4M-row GeoLife slice and on the 440-row Brightkite
  slice of ``benchmarks/outliers/movetk_cpp``.
- simplify (Douglas-Peucker): the kept row indices of every user on the 4M-row GeoLife slice. Chan-Chin and Imai-Iri
  are other algorithms that fastmob does not implement, so only their kept-point counts are recorded.
- distances (discrete Frechet, Hausdorff): the distance in km of the two trajectories of ``benchmarks/preprocessing/movetk_cpp``.

Run under the campaign lock (it starts fastmob):
    python3 benchmarks/_common/campaign_lock.py -- .venv/bin/python scripts/movetk_verification.py
Writes ``results/movetk_verification/verification.json`` and ``verification.md`` (git-ignored).
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "movetk" / "build" / "examples"
OUT = ROOT / "results" / "movetk_verification"
OUTL = ROOT / "benchmarks" / "outliers" / "movetk_cpp" / "data"
SIMP = ROOT / "benchmarks" / "simplify" / "movetk_cpp" / "data" / "geolife_4M.csv"
PREP = ROOT / "benchmarks" / "preprocessing" / "movetk_cpp" / "data"
EPSILON_KM = 0.05
MAX_SPEED = 100.0


def run_driver(name: str, *args: str) -> dict:
    with tempfile.TemporaryDirectory(dir="/mnt/raid5/tmp") as td:
        out = Path(td) / "out.json"
        subprocess.run([str(BUILD / name), *args, str(out)], check=True, capture_output=True, timeout=3600)
        return json.loads(out.read_text())


def kept_sets(df: pd.DataFrame, uid: str = "uid", idx: str = "row_index") -> dict[str, set[int]]:
    return {str(u): set(map(int, g[idx])) for u, g in df.groupby(uid)}


def compare_sets(movetk: dict[str, list[int]], fastmob: dict[str, set[int]], users: list[str]) -> dict:
    exact = 0
    inter = union = m_total = f_total = 0
    worst = []
    for u in users:
        m, f = set(movetk.get(u, [])), fastmob.get(u, set())
        m_total += len(m)
        f_total += len(f)
        inter += len(m & f)
        union += len(m | f)
        if m == f:
            exact += 1
        elif len(worst) < 5:
            worst.append({"user": u, "movetk": len(m), "fastmob": len(f), "only_movetk": len(m - f), "only_fastmob": len(f - m)})
    return {"users": len(users), "users_identical": exact, "kept_movetk": m_total, "kept_fastmob": f_total,
            "jaccard": inter / union if union else 1.0, "examples_of_difference": worst}


def fastmob_frame(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["datetime"] = pd.to_datetime(df["timestamp_s"], unit="s")
    return df


def outliers(path: Path, label: str, results: list[dict]) -> None:
    from fastmob import preprocessing as pp

    df = fastmob_frame(path)
    users = [str(u) for u in df.uid.unique()]
    for method, driver_args in (("greedy", ["100.0"]), ("zheng", ["100.0", "1"])):
        mt = run_driver(f"outliers_{method}", str(path), *driver_args)
        kwargs = {"max_speed_kmh": MAX_SPEED, "method": method}
        if method == "zheng":
            kwargs["min_seg_size"] = 1
        res = pp.filter(df, uid_col="uid", lat_col="lat", lng_col="lon", datetime_col="datetime", **kwargs)
        res = pd.DataFrame(res) if not isinstance(res, pd.DataFrame) else res
        if "row_index" not in res.columns:
            res = df.merge(res[["uid", "lat", "lon"]].drop_duplicates(), on=["uid", "lat", "lon"])
        results.append({"operation": f"outlier_{method}", "input": label, "rows": len(df), **compare_sets(mt, kept_sets(res), users)})
        print(results[-1]["operation"], label, {k: v for k, v in results[-1].items() if k != "examples_of_difference"}, flush=True)


def simplify(results: list[dict]) -> None:
    from fastmob import preprocessing as pp

    src = ROOT / "data" / "geolife_sorted_full.csv"
    n = int(sum(1 for _ in open(SIMP)) - 1)
    raw = pd.read_csv(src, nrows=n)
    cols = list(raw.columns)
    sim = pd.read_csv(SIMP, usecols=["uid", "row_index"])
    ucol, tcol, la, lo = cols[0], cols[1], cols[2], cols[3]
    raw = raw.assign(uid=sim.uid.to_numpy(), row_index=sim.row_index.to_numpy())
    raw[tcol] = pd.to_datetime(raw[tcol])
    users = [str(u) for u in raw.uid.unique()]
    mt = run_driver("simplify_douglas_peucker", str(SIMP), str(EPSILON_KM))
    res = pp.simplify(raw, method="douglas_peucker", epsilon_km=EPSILON_KM, uid_col="uid", lat_col=la, lng_col=lo, datetime_col=tcol)
    res = pd.DataFrame(res)
    results.append({"operation": "simplify_douglas_peucker", "input": "geolife_4M", "rows": len(raw), **compare_sets(mt, kept_sets(res), users)})
    print(results[-1]["operation"], {k: v for k, v in results[-1].items() if k != "examples_of_difference"}, flush=True)
    for name in ("chan_chin", "imai_iri"):
        other = run_driver(f"simplify_{name}", str(SIMP), str(EPSILON_KM))
        kept = sum(len(v) for v in other.values())
        results.append({"operation": f"simplify_{name}", "input": "geolife_4M", "rows": len(raw), "kept_movetk": kept,
                        "note": "algorithm not implemented in fastmob; only the kept count is recorded"})
        print(results[-1], flush=True)


def distances(results: list[dict]) -> None:
    from fastmob.trajectory import trajectory_distance

    a = pd.read_csv(PREP / "trajectory_a.csv")
    b = pd.read_csv(PREP / "trajectory_b.csv")
    for frame in (a, b):  # the distances use only the order of the points; fastmob requires a datetime column
        frame["datetime"] = pd.Timestamp("2008-01-01") + pd.to_timedelta(np.arange(len(frame)), unit="s")
    for method in ("frechet", "hausdorff"):
        mt = run_driver(f"distance_{method}", str(PREP / "trajectory_a.csv"), str(PREP / "trajectory_b.csv"))["distance_km"]
        fm = float(trajectory_distance(a, b, method=method, lat_col_a="lat", lng_col_a="lon", datetime_col_a="datetime", lat_col_b="lat", lng_col_b="lon", datetime_col_b="datetime"))
        rel = abs(mt - fm) / max(abs(fm), 1e-12)
        results.append({"operation": f"distance_{method}", "input": "trajectory_a/b", "movetk_km": mt, "fastmob_km": fm, "relative_difference": rel})
        print(results[-1], flush=True)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    results: list[dict] = []
    steps = [lambda: outliers(OUTL / "brightkite.csv", "brightkite_440", results),
             lambda: outliers(OUTL / "geolife_4M.csv", "geolife_4M", results), lambda: simplify(results), lambda: distances(results)]
    for step in steps:
        try:
            step()
        except Exception as exc:  # keep going: one failing comparison must not hide the others
            results.append({"operation": getattr(step, "__name__", "step"), "error": f"{type(exc).__name__}: {exc}"})
            print("ERROR", results[-1], flush=True)
    (OUT / "verification.json").write_text(json.dumps(results, indent=2))
    lines = ["| Operation | Input | Result |", "|---|---|---|"]
    for r in results:
        if "error" in r:
            res = f"error: {r['error']}"
        elif "jaccard" in r:
            res = f"{r['users_identical']}/{r['users']} users identical, kept {r['kept_movetk']} (MoveTK) vs {r['kept_fastmob']} (fastmob), Jaccard {r['jaccard']:.6f}"
        elif "relative_difference" in r:
            res = f"MoveTK {r['movetk_km']:.5f} km, fastmob {r['fastmob_km']:.5f} km, relative difference {r['relative_difference']:.2e}"
        else:
            res = f"kept {r['kept_movetk']} points ({r['note']})"
        lines.append(f"| {r['operation']} | {r.get('input', '')} | {res} |")
    (OUT / "verification.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
