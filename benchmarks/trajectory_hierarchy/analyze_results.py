"""Parse results/raw/*.json (written by compute_trackintel.py/compute_fastmob.py) into the
final CSV + Markdown deliverable pair. Unlike jump_lengths' analyze_results.py, there is no
hyperfine baseline-subtraction step here -- these are already in-process, compute-only
per-stage timings (see the module docstrings of the two compute_*.py scripts and the
"Timing method" section of README.md for why).
"""
import glob
import json
import os
from pathlib import Path
import sys

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from benchmarks._common.output import write_csv_rows  # noqa: E402

HERE = Path(__file__).resolve().parent
# RESULTS_ROOT mirrors compute_trackintel.py/compute_fastmob.py's own
# --output-dir default so a per-host run's results/<slug>/raw/*.json can be
# analyzed without touching the committed host-unknown results/raw/ output.
RESULTS_DIR = HERE / os.environ.get("RESULTS_ROOT", "results")
RESULTS_RAW = RESULTS_DIR / "raw"

STAGES = [
    "generate_staypoints",
    "create_activity_flag",
    "generate_locations",
    "generate_triplegs",
    "generate_trips",
    "generate_tours",
]

TIER_ORDER = ["n5", "n20", "n60", "full"]


def library_key(payload: dict) -> str:
    meta = payload["metadata"]
    if meta["library"] == "fastmob":
        return f"fastmob-{meta['backend']}"
    return meta["library"]


def load_all():
    rows = []
    for path in sorted(glob.glob(str(RESULTS_RAW / "*.json"))):
        payload = json.loads(Path(path).read_text())
        meta = payload["metadata"]
        lib = library_key(payload)
        label = meta["label"]
        n_rows = meta["n_positionfixes"]
        for stage in STAGES:
            stage_result = payload["stages"].get(stage)
            if stage_result is None:
                continue
            status = stage_result.get("status")
            avg_s = stage_result.get("average_seconds")
            min_s = stage_result.get("minimum_seconds")
            rows.append(
                {
                    "library": lib,
                    "tier": label,
                    "n_positionfixes": n_rows,
                    "stage": stage,
                    "status": status,
                    "average_seconds": round(avg_s, 6) if avg_s is not None else None,
                    "minimum_seconds": round(min_s, 6) if min_s is not None else None,
                    "rows_per_second": round(n_rows / avg_s, 1) if avg_s else None,
                    "reason": stage_result.get("reason", ""),
                }
            )
    return rows


def write_csv(rows):
    columns = [
        "library",
        "tier",
        "n_positionfixes",
        "stage",
        "status",
        "average_seconds",
        "minimum_seconds",
        "rows_per_second",
        "reason",
    ]
    write_csv_rows(RESULTS_DIR / "trajectory_hierarchy_benchmark.csv", [{column: row.get(column) for column in columns} for row in rows])


def fmt(v):
    return f"{v:.5f}" if v is not None else "—"


def write_md(rows):
    libraries = sorted({r["library"] for r in rows})
    tiers_present = [t for t in TIER_ORDER if any(r["tier"] == t for r in rows)]

    lines = []
    lines.append("# trajectory_hierarchy Benchmark: trackintel vs. fastmob (nightly)\n")
    lines.append(
        "Positionfixes -> Staypoints -> Triplegs -> Trips -> Tours (+ Locations), timed "
        "per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see "
        "README.md's \"Timing method\" section for why this differs from "
        "`benchmarks/jump_lengths`). Dataset: real GeoLife GPS traces, tiered by complete "
        "user count (not row count -- see README.md's \"Sizing\" section), from 5 users "
        "(~1.46M rows) up to the full 182-user dataset (~24.9M rows).\n"
    )
    lines.append(
        "**Read the README's \"Findings\" section before comparing triplegs/trips/tours "
        "numbers across libraries** -- fastmob nightly's `generate_triplegs` does not yet "
        "implement gap-based splitting (its own docstring marks `gap_threshold_min` "
        "\"reserved for future\" work), so its tripleg/trip counts are **not directly "
        "comparable** to trackintel's on a real dataset with tracking gaps like GeoLife. "
        "Staypoints/Locations counts, by contrast, matched closely in testing (see README).\n"
    )

    for tier in tiers_present:
        tier_rows = [r for r in rows if r["tier"] == tier]
        n_rows = tier_rows[0]["n_positionfixes"] if tier_rows else None
        lines.append(f"## Tier: {tier} ({n_rows:,} positionfixes)\n" if n_rows else f"## Tier: {tier}\n")
        lines.append("| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |")
        lines.append("|---|---|---:|---:|---:|---|")
        for lib in libraries:
            for stage in STAGES:
                r = next((x for x in tier_rows if x["library"] == lib and x["stage"] == stage), None)
                if r is None:
                    continue
                lines.append(
                    f"| {lib} | {stage} | {fmt(r['average_seconds'])} | {fmt(r['minimum_seconds'])} | "
                    f"{r['rows_per_second'] if r['rows_per_second'] else '—'} | {r['status']} |"
                )
        lines.append("")

    lines.append("## Notes\n")
    lines.append(
        "- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter_ns()` "
        "loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup "
        "overhead to subtract here, unlike `jump_lengths`.\n"
        "- `rows_per_second` is `n_positionfixes / average_seconds` for every stage, even "
        "though later stages (triplegs/trips/tours) operate on much smaller per-stage tables "
        "than the raw positionfixes count -- this is deliberately the *pipeline's* throughput "
        "relative to its original input size, not each stage's own table size, so stages are "
        "comparable to each other on one consistent axis.\n"
        "- A `—` rows/sec or blank row means that stage was skipped or errored for that "
        "library/tier -- see the `reason`/`status` column (or `results/trajectory_hierarchy_"
        "benchmark.csv`) for why.\n"
    )

    (RESULTS_DIR / "trajectory_hierarchy_benchmark.md").write_text("\n".join(lines))


def main():
    rows = load_all()
    if not rows:
        raise SystemExit(f"No result JSON files found under {RESULTS_RAW}")
    write_csv(rows)
    write_md(rows)
    print(f"Wrote {RESULTS_DIR / 'trajectory_hierarchy_benchmark.csv'}")
    print(f"Wrote {RESULTS_DIR / 'trajectory_hierarchy_benchmark.md'}")


if __name__ == "__main__":
    main()
