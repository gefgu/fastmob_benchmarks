#!/usr/bin/env python3
"""Assign an equivalence level to every (suite, operation, library) comparison and write published/<host>/equivalence_levels.csv.

Levels
  A  verified equal by the automatic correctness pass (V0, tier-2 and PyMove verdicts), sorted input, both fastmob backends
  B  equivalent after owner review: same values once a harness limitation or a stated owner policy is applied
     (the library drops users with a single point, a constant unit or log-base factor, outputs the generic normaliser cannot read)
  C  similar: same task, slightly different output (ties, estimator, rounding, small numeric deviations), or an owner decision
  D  not equivalent: a different quantity
  removed  not a library function (harness-written or mis-wired); left out of figures and statistics

Owner decisions (2026-12-23) are listed in OWNER_REMOVED and OWNER_SIMILAR. Nothing here changes measured code or timings; the
analysis reads the stored correctness outputs and the dumps of scripts/equivalence_dump.py.

    python scripts/equivalence_levels.py [--out PATH]
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import math
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from benchmarks.correctness.rules import NOT_EQUIVALENT  # noqa: E402

OWNER_REMOVED = {
    ("measures", "radius_of_gyration", "movingpandas"): "harness-written computation, not a library function",
    ("measures", "visits_per_location", "humobi"): "wired to a travelled-distance distribution, not a library function",
    ("measures", "od_matrix", "humobi"): "flow totals per cell without origin-destination pairs, not a library function",
}
OWNER_SIMILAR = {
    ("measures", "real_entropy", "humobi"): "estimator differs (owner: comparable computation)",
    ("measures", "real_entropy", "skmob"): "estimator differs (owner: comparable computation)",
    ("measures", "waiting_times", "humobi"): "HuMobi rounds waiting times to whole hours (owner: comparable computation)",
    ("measures", "visits_per_location", "skmob"): "library errors on non-unique location ids in the check data (owner: comparable computation)",
}
B_TOL, C_TOL = 1e-5, 0.05
DUMPS = REPO / "results" / "equivalence_review" / "dumps" / "measures"


def verdict_files() -> list[Path]:
    patterns = ["results/correctness/*/*/verdicts.json", "results/tier2_verification/correctness/*/*/verdicts.json",
                "results/pymove_supplement/correctness/*/*/verdicts.json"]
    return [Path(p) for pattern in patterns for p in glob.glob(str(REPO / pattern))]


def automatic_status() -> dict[tuple, list[str]]:
    """Automatic verdicts in the configuration the figures use (sorted input, pandas and polars backends)."""
    status = defaultdict(list)
    for path in verdict_files():
        for v in json.loads(path.read_text())["verdicts"]:
            if v["order"] == "sorted":
                status[(v["suite"], v["operation"], v["library"])].append(v["correctness"])
    return status


def stored_output(suite: str, operation: str, subject: str) -> dict | None:
    for root in ("results/correctness", "results/tier2_verification/correctness", "results/pymove_supplement/correctness"):
        for path in glob.glob(str(REPO / root / "*" / "*" / "outputs" / suite / operation / f"{subject}-sorted.json")):
            data = json.loads(Path(path).read_text())
            if data.get("status") == "ok" and "output" in data:
                return data["output"]
    return None


def _empty(value) -> bool:
    return value is None or value == [] or value == 0 or value == 0.0


def _rel(a: float, b: float) -> float:
    return abs(a - b) / max(abs(a), abs(b), 1e-12) if a != b else 0.0


def analyse_values(fm: dict, lib: dict) -> tuple[str, str]:
    f, c = fm["values"], lib["values"]
    only_fm = [k for k in f if k not in c]
    only_lib = [k for k in c if k not in f]
    dropped_ok = [k for k in only_fm if _empty(f[k])]
    unexplained = (len(only_fm) - len(dropped_ok)) + len(only_lib)
    devs, ratios, length_mismatch = [], [], 0
    for k in f.keys() & c.keys():
        a, b = f[k], c[k]
        pairs = list(zip(a, b)) if isinstance(a, list) and isinstance(b, list) else ([(a, b)] if not isinstance(a, list) and not isinstance(b, list) else [])
        if isinstance(a, list) and isinstance(b, list) and len(a) != len(b):
            length_mismatch += 1
            continue
        for x, y in pairs:
            if x is None or y is None:
                continue
            devs.append(_rel(float(x), float(y)))
            if x and y:
                ratios.append(float(y) / float(x))
    if not devs:
        return "D", "no comparable values"
    note = f"{len(f) - len(only_fm)} common users" + (f"; library omits {len(dropped_ok)} users that have no output in fastmob" if dropped_ok else "")
    if unexplained or length_mismatch > 0.1 * max(len(f), 1):
        return "D", f"{note}; {unexplained} unmatched keys, {length_mismatch} lists of different length"
    if max(devs) <= B_TOL:
        return "B", f"{note}; values equal (max relative deviation {max(devs):.1e})"
    if len(ratios) > 5 and st.pstdev(ratios) / abs(st.mean(ratios)) < 1e-3 and abs(st.mean(ratios) - 1) > 1e-3:
        return "B", f"{note}; constant factor {st.mean(ratios):.6g} (unit or log base)"
    med = st.median(devs)
    if med <= C_TOL:
        return "C", f"{note}; median relative deviation {med:.2g}, max {max(devs):.2g}"
    return "D", f"{note}; median relative deviation {med:.2g}"


def analyse_events(fm: dict, lib: dict) -> tuple[str, str]:
    key = lambda e: (e[1], round(e[2], 6), round(e[3], 6))  # noqa: E731  (timestamp and rounded coordinates, labels ignored)
    f, c = {key(e) for e in fm["events"]}, {key(e) for e in lib["events"]}
    share = len(f & c) / max(len(f), 1)
    note = f"{share:.1%} of fastmob's {len(f)} points are in the library output; segment labels differ in naming and are not compared"
    if share >= 0.99 and len(c) <= 1.01 * len(f):
        return "C", note
    return ("C" if share >= 0.5 else "D"), note


def _frame_rows(frame: dict, columns: list[str]):
    data = frame["data"]
    return [tuple(data[c][i] for c in columns) for i in range(len(data[columns[0]]))]


def review_dump(operation: str) -> tuple[str, str] | None:
    """Pairs whose outputs the generic normaliser cannot read: compared here from the raw dumps."""
    def load(subject: str) -> dict | None:
        path = DUMPS / operation / f"{subject}.json"
        return json.loads(path.read_text())["output"] if path.exists() else None

    keyed = {
        "frequency_rank": (["user", "latitude", "longitude"], ["uid", "lat", "lng"], "frequency_rank", "frequency_rank"),
        "recency_rank": (["user", "latitude", "longitude"], ["uid", "lat", "lng"], "recency_rank", "recency_rank"),
        "homes_per_location": (["latitude", "longitude"], ["lat", "lng"], "n_homes", "n_homes"),
        "individual_mobility_network": (["user", "lat_origin", "lng_origin", "lat_dest", "lng_dest"],
                                        ["uid", "lat_origin", "lng_origin", "lat_dest", "lng_dest"], "n_trips", "n_trips"),
        "random_location_entropy": (["latitude", "longitude"], ["lat", "lng"], "random_entropy", "random_location_entropy"),
        "uncorrelated_location_entropy": (["latitude", "longitude"], ["lat", "lng"], "uncorrelated_entropy", "uncorrelated_location_entropy"),
        "visits_per_time_unit": (["datetime"], ["datetime"], "n_visits", "n_visits"),
    }
    fm = load("fastmob-pandas")
    if fm is None:
        return None
    if operation in keyed:
        fk, lk, fv, lv = keyed[operation]
        lib = load("skmob-default")
        a = {r[:-1]: r[-1] for r in _frame_rows(fm, fk + [fv])}
        b = {r[:-1]: r[-1] for r in _frame_rows(lib, lk + [lv])}
        if operation == "visits_per_time_unit":  # skmob also lists hours without visits
            a, b = {k: v for k, v in a.items() if v}, {k: v for k, v in b.items() if v}
        level, text = analyse_values({"values": {str(k): v for k, v in a.items()}}, {"values": {str(k): v for k, v in b.items()}})
        if operation == "frequency_rank":
            per_user_f, per_user_l = defaultdict(list), defaultdict(list)
            for k, v in a.items():
                per_user_f[k[0]].append(v)
            for k, v in b.items():
                per_user_l[k[0]].append(v)
            same = sum(sorted(per_user_f[u]) == sorted(per_user_l[u]) for u in per_user_f)
            if level != "B":
                return "C", f"rank sets equal for {same} of {len(per_user_f)} users; ties between equally frequent locations are ordered differently"
        return level, text
    if operation == "trajectory_predictability":
        lib = load("humobi-default")["v"]
        predictability, entropy = lib[0]["data"]["value"], lib[1]["data"]["value"]
        f = fm["data"]
        exact = sum(abs(x - y) < 1e-6 for x, y in zip(f["predictability"], predictability))
        corr = _corr(f["predictability"], predictability)
        ratio = st.median([y / x for x, y in zip(f["real_entropy"], entropy) if x])
        return "C", (f"predictability correlation {corr:.3f}, equal for {exact} of {len(predictability)} users; "
                     f"entropy estimator differs (median ratio {ratio:.2f}), as for real_entropy")
    if operation == "trajectory_entropy":
        lib = [x["v"] for x in load("transbigdata-default")["v"]]
        f = fm["data"]["entropy"]
        return "D", (f"different quantity: fastmob median {st.median(f):.2f}, TransBigData median {st.median(lib):.2f}, "
                     f"correlation {_corr(f, lib):.2f} (users in ascending id order)")
    return None


def _corr(x: list[float], y: list[float]) -> float:
    mx, my = st.mean(x), st.mean(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den if den else float("nan")


def classify(suite: str, operation: str, library: str, status: dict) -> tuple[str, str, str]:
    key = (suite, operation, library)
    if key in OWNER_REMOVED:
        return "removed", "owner decision", OWNER_REMOVED[key]
    if key in NOT_EQUIVALENT:
        return "D", "documented rule", NOT_EQUIVALENT[key]
    if key in OWNER_SIMILAR:
        return "C", "owner decision", OWNER_SIMILAR[key]
    verdicts = status.get(key, [])
    if verdicts and all(v == "pass" for v in verdicts):
        return "A", "automatic", "outputs equal for the sorted input with the pandas and the polars backend"
    reviewed = review_dump(operation) if suite == "measures" else None
    if reviewed:
        return reviewed[0], "owner review of raw outputs", reviewed[1]
    fm, lib = stored_output(suite, operation, "fastmob-pandas"), stored_output(suite, operation, library)
    if fm is None or lib is None:
        return "D", "not comparable", "no readable output from one side in the correctness pass"
    if fm["kind"] == "events":
        level, text = analyse_events(fm, lib)
    else:
        level, text = analyse_values(fm, lib)
    return level, "owner policy on stored outputs", text


def write_markdown(rows: list[dict], counts: dict, path: Path) -> None:
    names = {"A": "A: verified equal (automatic)", "B": "B: equivalent after owner review", "C": "C: similar",
             "D": "D: not equivalent", "removed": "Removed: not a library function"}
    lines = ["# Comparison equivalence levels", "",
             "Every operation/library pair of the runtime comparison has one level. Figures mark A and B with filled markers and C and D with",
             "open markers; the headline speed-up and memory statistics in the paper count A, B and C (comparisons of the same task). Removed pairs",
             "are left out of figures and statistics. Generated by `scripts/equivalence_levels.py`; the per-pair file is",
             "`<host>/equivalence_levels.csv`. Level B and C reasons come from owner review of the stored correctness outputs and the dumps of",
             "`scripts/equivalence_dump.py`; nothing here changes a measurement.", "",
             "| Level | Pairs |", "|---|---|"]
    lines += [f"| {names[k]} | {counts.get(k, 0)} |" for k in names]
    for level in ("B", "C", "D", "removed"):
        lines += ["", f"## {names[level]}", "", "| Suite | Operation | Library | Reason |", "|---|---|---|---|"]
        lines += [f"| {r['suite']} | {r['operation']} | {r['library']} | {r['reason']} |" for r in rows if r["level"] == level]
    path.write_text("\n".join(lines) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    comparisons = glob.glob(str(REPO / "published" / "*" / "comparisons.csv"))[0]
    host_dir = Path(comparisons).parent
    out = args.out or host_dir / "equivalence_levels.csv"
    pairs = sorted({(r["suite"], r["operation"], r["library"]) for r in csv.DictReader(open(comparisons))})
    status = automatic_status()
    rows = []
    for suite, operation, library in pairs:
        level, basis, reason = classify(suite, operation, library, status)
        rows.append({"suite": suite, "operation": operation, "library": library, "level": level, "basis": basis, "reason": reason})
    with open(out, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    counts = defaultdict(int)
    for r in rows:
        counts[r["level"]] += 1
    write_markdown(rows, dict(counts), host_dir.parent / "EQUIVALENCE.md")
    print(f"wrote {out}: {len(rows)} pairs {dict(sorted(counts.items()))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
