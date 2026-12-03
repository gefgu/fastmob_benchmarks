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
import hashlib
from collections import defaultdict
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

    if any(rx.is_smoke_path(root) for root in args.roots):
        parser.error("results_smoke is reserved for G0 and cannot be exported")
    rows, samples = rx.collect(args.roots)
    if not rows:
        print("no checkpoints found", file=sys.stderr)
        return 1
    records = rx.comparisons(rows, rx.collect_verdicts(args.roots))
    rx.attach_case_verdicts(rows, records)
    written = rx.write_csvs(rows, samples, args.out)
    written.extend(rx.write_comparisons(records, args.out))
    charts = {}
    series = defaultdict(list)
    for row in rx.headline(records):
        key = tuple(row[k] for k in ("host", "code_hash", "threads", "order", "fastmob_env_id", "fastmob_backend"))
        label = row["library_env_id"] or row["library"]
        series[key].append((label, row["geomean_speedup"]))
    for key, bars in series.items():
        host, code, threads, order, environment, backend = key
        digest = hashlib.sha256(repr(key).encode()).hexdigest()[:12]
        chart_path = f"speedup_{digest}.svg"
        title = f"Fastmob {backend} geometric-mean speedup"
        subtitle = f"{host} · {environment} · {order} · threads {threads} · {code[:12]}"
        (args.out / chart_path).write_text(rx.bar_svg(title, subtitle, bars), encoding="utf-8")
        charts[f"{title}, {subtitle}"] = chart_path
    (args.out / "RESULTS.md").write_text(rx.results_markdown(rows, records, commit=harness_commit(), charts=charts), encoding="utf-8")
    print(f"{len(rows)} cases, {len(samples)} samples -> {args.out} ({len(written)} CSV files, RESULTS.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
