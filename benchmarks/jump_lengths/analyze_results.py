"""Parse hyperfine JSON exports, subtract baseline from full per (library,
size), merge in fastmob's own already-computed (cited, not re-run) numbers,
and emit the final CSV + Markdown deliverable pair.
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
# RESULTS_ROOT mirrors run_hyperfine.sh's own env var, so a per-host run's
# results/<slug>/raw/*.json can be analyzed without touching the committed
# host-unknown results/ output (see results_notes.md).
RESULTS_DIR = HERE / os.environ.get("RESULTS_ROOT", "results")
RESULTS_RAW = RESULTS_DIR / "raw"

SIZE_LABELS = {
    "brightkite_sorted_1k.csv": (1_000, "1k"),
    "brightkite_sorted_10k.csv": (10_000, "10k"),
    "brightkite_sorted_100k.csv": (100_000, "100k"),
    "brightkite_sorted_1M.csv": (1_000_000, "1M"),
    "brightkite_sorted_4M.csv": (4_000_000, "4M"),
}

LIBRARIES = [
    "humobi",
    "movingpandas",
    "ptrail",
    "scikitmobility",
    "trackintel",
    "tracktable",
    "transbigdata",
    "movetk",
]

# fastmob's own already-computed, cited (not re-run) numbers -- transcribed
# from an earlier fastmob in-process run (fastmob_spatial_speed_sorted_{pandas,polars}.json),
# jump_lengths metric, sorted/presorted input order. See the top-of-README
# caveat: these come from an in-process perf_counter() loop, NOT hyperfine
# subprocess timing, so they have no process-startup/import overhead baked
# in, unlike the other 8 libraries here (which have that overhead measured
# and subtracted out via the baseline design).
FASTMOB_CITED = {
    "fastmob-pandas": {
        1_000: (0.011890, 0.006337),
        10_000: (0.006743, 0.006621),
        100_000: (0.023377, 0.012879),
        1_000_000: (0.042533, 0.039564),
        4_000_000: (0.403902, 0.326401),
    },
    "fastmob-polars": {
        1_000: (0.009091, 0.006859),
        10_000: (0.011713, 0.009349),
        100_000: (0.014178, 0.010810),
        1_000_000: (0.035348, 0.033824),
        4_000_000: (0.159926, 0.153460),
    },
}


def size_from_command(command: str):
    for filename, (size, label) in SIZE_LABELS.items():
        if filename in command:
            return size, label
    raise ValueError(f"could not determine size from command: {command}")


def load_hyperfine_json(path: Path):
    """Return {size: {"mean": ..., "min": ...}} from a hyperfine --export-json file."""
    if not path.exists():
        return {}
    data = json.loads(path.read_text())
    out = {}
    for r in data["results"]:
        size, _ = size_from_command(r["command"])
        out[size] = {"mean": r["mean"], "min": r["min"]}
    return out


def load_library(lib: str):
    """Merge all result-file variants for a library (tiered libs have
    multiple baseline/full files covering different size subsets)."""
    baseline = {}
    full = {}
    for f in sorted(glob.glob(str(RESULTS_RAW / f"{lib}_*_baseline.json"))):
        baseline.update(load_hyperfine_json(Path(f)))
    for f in sorted(glob.glob(str(RESULTS_RAW / f"{lib}_*_full.json"))):
        full.update(load_hyperfine_json(Path(f)))
    return baseline, full


def main():
    rows = []

    for lib in LIBRARIES:
        baseline, full = load_library(lib)
        for size, label in sorted(SIZE_LABELS.values()):
            b = baseline.get(size)
            f = full.get(size)
            if b is None or f is None:
                rows.append(
                    {
                        "library": lib,
                        "size": size,
                        "size_label": label,
                        "baseline_mean_s": None,
                        "full_mean_s": None,
                        "adjusted_mean_s": None,
                        "baseline_min_s": None,
                        "full_min_s": None,
                        "adjusted_min_s": None,
                        "status": "skipped_no_data",
                    }
                )
                continue
            rows.append(
                {
                    "library": lib,
                    "size": size,
                    "size_label": label,
                    "baseline_mean_s": round(b["mean"], 6),
                    "full_mean_s": round(f["mean"], 6),
                    "adjusted_mean_s": round(f["mean"] - b["mean"], 6),
                    "baseline_min_s": round(b["min"], 6),
                    "full_min_s": round(f["min"], 6),
                    "adjusted_min_s": round(f["min"] - b["min"], 6),
                    "status": "ok",
                }
            )

    for fastmob_lib, sizes in FASTMOB_CITED.items():
        for size, (avg, mn) in sorted(sizes.items()):
            label = SIZE_LABELS[
                next(fn for fn, (s, _) in SIZE_LABELS.items() if s == size)
            ][1]
            rows.append(
                {
                    "library": fastmob_lib,
                    "size": size,
                    "size_label": label,
                    "baseline_mean_s": None,
                    "full_mean_s": None,
                    "adjusted_mean_s": round(avg, 6),
                    "baseline_min_s": None,
                    "full_min_s": None,
                    "adjusted_min_s": round(mn, 6),
                    "status": "cited_not_measured",
                }
            )

    write_csv(rows)
    write_md(rows)
    print(f"Wrote {RESULTS_DIR / 'jump_lengths_benchmark.csv'}")
    print(f"Wrote {RESULTS_DIR / 'jump_lengths_benchmark.md'}")


def write_csv(rows):
    columns = [
        "library",
        "size",
        "size_label",
        "baseline_mean_s",
        "full_mean_s",
        "adjusted_mean_s",
        "baseline_min_s",
        "full_min_s",
        "adjusted_min_s",
        "status",
    ]
    write_csv_rows(RESULTS_DIR / "jump_lengths_benchmark.csv", [{column: row.get(column) for column in columns} for row in rows])


def fmt(v):
    return f"{v:.5f}" if v is not None else "—"


def write_md(rows):
    by_size = {}
    for r in rows:
        by_size.setdefault(r["size"], []).append(r)

    lib_order = LIBRARIES + list(FASTMOB_CITED.keys())

    lines = []
    lines.append("# jump_lengths Benchmark: Cross-Library Comparison\n")
    lines.append(
        "**Methodology caveat (read this first):** the 8 libraries below "
        "(everything except the two `fastmob-*` rows) were measured with "
        "`hyperfine` timing a whole subprocess (interpreter startup + "
        "imports + data loading + compute), then had a per-library "
        "**baseline** subtracted (same interpreter, same data load, no "
        "compute) to isolate compute-only time — see "
        "`benchmarks/jump_lengths/README.md` for the full design. The "
        "**`fastmob-pandas`/`fastmob-polars`** rows are **cited, not "
        "re-run** — copied as-is from fastmob's own already-published "
        "results (an earlier in-process run, "
        "`fastmob_spatial_speed_sorted_{pandas,polars}.json`), which use an in-process `perf_counter()` "
        "loop, not subprocess/hyperfine timing. fastmob's numbers therefore "
        "have **zero process-startup/import overhead baked in**, unlike "
        "the other 8 rows which have that overhead measured and "
        "subtracted out but not eliminated as cleanly as fastmob's "
        "in-process loop does. **Do not read the fastmob rows as directly "
        "apples-to-apples with the other 8** — they are the closest "
        "available comparison, not a perfectly matched one.\n"
    )
    lines.append(
        "All 5 sizes and the sort/\"presorted\" input order mirror "
        "fastmob's own in-process benchmark suite (its default size ladder and "
        "sorted-input-order concept "
        "— fastmob's codebase has no separate \"indexed\" concept at all, "
        "only \"raw\" and \"sorted\"/\"presorted\"; this report treats "
        "the user's \"indexed/presorted\" request as referring to that "
        "sorted/presorted variant).\n"
    )

    for size, size_label in sorted(SIZE_LABELS.values()):
        lines.append(f"## Size: {size_label} ({size:,} rows)\n")
        lines.append(
            "| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |"
        )
        lines.append("|---|---:|---:|---:|---:|---|")
        by_lib = {r["library"]: r for r in by_size.get(size, [])}
        for lib in lib_order:
            r = by_lib.get(lib)
            if r is None:
                continue
            lines.append(
                f"| {lib} | {fmt(r['baseline_mean_s'])} | {fmt(r['full_mean_s'])} | "
                f"**{fmt(r['adjusted_mean_s'])}** | {fmt(r['adjusted_min_s'])} | {r['status']} |"
            )
        lines.append("")

    lines.append("## Notes\n")
    lines.append(
        "- All times in seconds. `—` means no data (skipped or not applicable).\n"
        "- A negative or near-zero adjusted value (e.g. Tracktable at 1k, "
        "-0.012s) is measurement noise, not a real negative compute time — "
        "it happens when actual compute is small relative to "
        "process-startup variance between the separately-run baseline and "
        "full hyperfine invocations; treat any |adjusted| below ~0.02s as "
        "\"too fast to distinguish from baseline noise at this sample "
        "size\" rather than a precise number.\n"
        "- `baseline`/`full` columns are hyperfine's **mean** wall-clock time "
        "for that command across its configured run count; `adjusted` = "
        "`full - baseline`, computed separately for mean and min (never "
        "cross-subtracted).\n"
        "- Tracktable at 1M/4M used fewer hyperfine runs (`--warmup 0 "
        "--min-runs 3`) than the other sizes/libraries (`--warmup 1 "
        "--min-runs 10`) because its jump-lengths path is an unvectorized "
        "per-row Python object-construction loop — confirmed via a "
        "pre-sweep timed trial (~20s at 1M, ~79s at 4M) before committing "
        "to a run count, to keep total sweep time bounded.\n"
        "- HuMobi used `--min-runs 5` (vs. the default tier's 10) since it "
        "pulls in TensorFlow transitively, and process-startup/import time "
        "dominates and is low-variance run-to-run.\n"
        "- MovingPandas at 1M/4M used only **2 runs** (hyperfine's minimum "
        "possible), discovered live during the sweep: its geodesic-distance "
        "path (`add_distance`, via geopy) is not vectorized and turned out "
        "far slower than every other library here — ~109s per run at 1M, "
        "~432s per run at 4M. It also raised on a handful of Brightkite rows "
        "with out-of-range lat/lon (a real data-quality issue affecting 4 "
        "rows at 1M, 109 at 4M out of the total) since geopy validates "
        "coordinate ranges strictly where every other library here doesn't; "
        "those rows are filtered in `compute_movingpandas.py` before "
        "geometry construction, the same category of library-specific "
        "preprocessing as the geometry construction itself.\n"
    )

    (RESULTS_DIR / "jump_lengths_benchmark.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
