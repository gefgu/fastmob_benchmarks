#!/usr/bin/env python3
"""Flatten benchmark checkpoints into published CSVs, ``RESULTS.md`` and SVG charts. Reads result JSON only; runs nothing.

    python scripts/export_results.py RESULTS_DIR [RESULTS_DIR ...] [--out published]

Layout written under ``--out`` (default ``published/``, the tracked, human-readable results):
    RESULTS.md                      headline, per-library geomean speedups, per-suite table, setup
    speedup_overall.svg             geometric-mean speedup per comparison library
    speedup_<suite>.svg             the same per suite
    <host>/<suite>.csv              one row per case (every library/backend/order/size/thread setting)
    <host>/<suite>_samples.csv      one row per timed iteration
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from benchmarks._common import results_export as rx  # noqa: E402


def harness_commit() -> str:
    try:
        head = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no"], capture_output=True, text=True, check=True).stdout.strip()
        return head + ("+dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("roots", nargs="+", type=Path, help="directories searched recursively for checkpoints/*.json")
    parser.add_argument("--out", type=Path, default=REPO / "published")
    args = parser.parse_args(argv)

    rows, samples = rx.collect(args.roots)
    if not rows:
        print("no checkpoints found", file=sys.stderr)
        return 1
    written = rx.write_csvs(rows, samples, args.out)
    records = rx.comparisons(rows)
    head = rx.headline(records)
    hosts = sorted({r["cpu_model"] for r in rows if r["cpu_model"]}) or ["unknown host"]
    charts: dict[str, str] = {}
    bars = [(lib, s["geomean_speedup"]) for lib, s in head["per_library"].items() if s["geomean_speedup"]]
    if bars:
        (args.out / "speedup_overall.svg").write_text(
            rx.bar_svg("fastmob speedup over each library (geometric mean)", f"{', '.join(hosts)}; mean seconds, higher is better for fastmob", sorted(bars, key=lambda b: -b[1])),
            encoding="utf-8")
        charts["overall"] = "speedup_overall.svg"
    for suite in sorted({r["suite"] for r in records}):
        sub = rx.headline([r for r in records if r["suite"] == suite])["per_library"]
        suite_bars = [(lib, s["geomean_speedup"]) for lib, s in sub.items() if s["geomean_speedup"]]
        if suite_bars:
            (args.out / f"speedup_{suite}.svg").write_text(
                rx.bar_svg(f"{suite}: fastmob speedup (geometric mean)", ", ".join(hosts), sorted(suite_bars, key=lambda b: -b[1])), encoding="utf-8")
    (args.out / "RESULTS.md").write_text(rx.results_markdown(rows, records, commit=harness_commit(), charts=charts), encoding="utf-8")
    print(f"{len(rows)} cases, {len(samples)} samples -> {args.out} ({len(written)} CSV files, RESULTS.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
