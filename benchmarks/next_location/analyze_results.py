"""Parse results/raw/*.json (written by compute_humobi.py/compute_fastmob.py) into
the final CSV + Markdown + LaTeX deliverables. Like ../trajectory_hierarchy/
analyze_results.py, there is no hyperfine baseline-subtraction step here -- these
are already in-process, compute-only per-stage timings (see the module docstrings
of the two compute_*.py scripts and README.md's "Timing method" section).

Two dataset families, kept clearly separate throughout (never mixed in one
row/axis -- see README.md's "Two dataset families" note):
- Brightkite, tiered by real complete-user count (`prepare_data.py`): n500..full,
  topping out at Brightkite's entire ~4.75M-row dataset.
- YJMob100K, tiered by row count (`prepare_yjmob_data.py`) up to the 100M-row
  scale `../social_recast`/`../mobility_laws` already use -- Brightkite alone
  can't reach 100M rows.

Produces, per dataset family: a primary order=2 sweep across every tier, and
(Brightkite only) a secondary order in {1, 2, 3} sweep at the n8000 tier.
"""
import csv
import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.fmt import fmt_seconds, tex_escape  # noqa: E402

RESULTS_RAW = HERE / "results" / "raw"
RESULTS_DIR = HERE / "results"

STAGES = ["fit", "predict"]
BRIGHTKITE_TIER_ORDER = ["n500", "n2000", "n2757_1M", "n8000", "n20000", "full"]
YJMOB_TIER_ORDER = ["yjmob100k", "yjmob1M", "yjmob10M", "yjmob100M", "yjmobfull"]


def dataset_of(tier: str) -> str:
    return "yjmob" if tier.startswith("yjmob") else "brightkite"


def tier_order_for(dataset: str) -> list[str]:
    return YJMOB_TIER_ORDER if dataset == "yjmob" else BRIGHTKITE_TIER_ORDER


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
        tier = meta["label"]
        for stage in STAGES:
            stage_result = payload["stages"].get(stage)
            if stage_result is None:
                continue
            status = stage_result.get("status")
            avg_s = stage_result.get("average_seconds")
            min_s = stage_result.get("minimum_seconds")
            n_rows = meta["n_rows"]
            rows.append(
                {
                    "dataset": dataset_of(tier),
                    "library": lib,
                    "tier": tier,
                    "order": meta["order"],
                    "n_rows": n_rows,
                    "n_users": meta["n_users"],
                    "stage": stage,
                    "status": status,
                    "average_seconds": round(avg_s, 6) if avg_s is not None else None,
                    "minimum_seconds": round(min_s, 6) if min_s is not None else None,
                    "rows_per_second": round(n_rows / min_s, 1) if min_s else None,
                    "reason": stage_result.get("reason", ""),
                }
            )
    return rows


def write_csv(rows):
    columns = [
        "dataset",
        "library",
        "tier",
        "order",
        "n_rows",
        "n_users",
        "stage",
        "status",
        "average_seconds",
        "minimum_seconds",
        "rows_per_second",
        "reason",
    ]
    with open(RESULTS_DIR / "next_location_benchmark.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        for row in rows:
            w.writerow(row)


def fmt(v):
    return f"{v:.5f}" if v is not None else "—"


def write_dataset_section(lines, dataset: str, dataset_label: str, primary, libraries):
    tiers_present = [t for t in tier_order_for(dataset) if any(r["tier"] == t for r in primary if r["dataset"] == dataset)]
    if not tiers_present:
        return
    lines.append(f"## {dataset_label}: order=2, by tier\n")
    for tier in tiers_present:
        tier_rows = [r for r in primary if r["dataset"] == dataset and r["tier"] == tier]
        n_rows = tier_rows[0]["n_rows"] if tier_rows else None
        n_users = tier_rows[0]["n_users"] if tier_rows else None
        header = f"### Tier: {tier}"
        if n_rows and n_users:
            header += f" ({n_rows:,} rows, {n_users:,} users)"
        lines.append(f"{header}\n")
        lines.append("| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |")
        lines.append("|---|---|---:|---:|---:|---|")
        for lib in libraries:
            for stage in STAGES:
                r = next((x for x in tier_rows if x["library"] == lib and x["stage"] == stage), None)
                if r is None:
                    lines.append(f"| {lib} | {stage} | — | — | — | not run |")
                    continue
                lines.append(
                    f"| {lib} | {stage} | {fmt(r['average_seconds'])} | {fmt(r['minimum_seconds'])} | "
                    f"{r['rows_per_second'] if r['rows_per_second'] else '—'} | {r['status']} |"
                )
        lines.append("")


def write_md(rows):
    primary = [r for r in rows if r["order"] == 2]
    secondary = [r for r in rows if r["order"] != 2 and r["tier"] == "n8000"]
    libraries = sorted({r["library"] for r in rows})

    lines = []
    lines.append("# next_location Benchmark: HuMobi vs. fastmob (nightly)\n")
    lines.append(
        "`NextLocationPredictor.fit()`/`.predict()` (fastmob) vs. per-user "
        "`predictors.markov.MarkovChain` fit + `.move_from_build()` (HuMobi), timed "
        "per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- "
        "see README.md's \"Timing method\" section).\n"
    )
    lines.append(
        "**Two dataset families, never mixed in one row/axis:** real Brightkite "
        "check-ins tiered by complete user count (500 users / ~257k rows up to the "
        "full 51,406-user / ~4.75M-row dataset -- see `prepare_data.py`), and "
        "YJMob100K tiered by row count (100k up to the full ~111.5M-row dataset -- "
        "see `prepare_yjmob_data.py`), added to reach the 100M-row scale "
        "`../social_recast`/`../mobility_laws` already use, since Brightkite alone "
        "tops out at ~4.75M rows. See README.md's \"Two dataset families\" section "
        "for why they're kept separate rather than one combined size axis.\n"
    )
    lines.append(
        "**Read README.md's \"Findings\" section before comparing predicted "
        "locations row-for-row** -- fastmob's `predict()` is a deterministic "
        "top-1-by-count argmax, while HuMobi's `.move()`/`.move_from_build()` is a "
        "*stochastic* draw weighted by transition frequency; the two are not "
        "expected to agree pointwise even given identical transition counts.\n"
    )

    write_dataset_section(lines, "brightkite", "Brightkite (real check-ins, tiered by user count)", primary, libraries)
    write_dataset_section(lines, "yjmob", "YJMob100K (tiered by row count, up to 100M rows)", primary, libraries)

    if secondary:
        lines.append("## Secondary sweep: order 1/2/3 at the Brightkite n8000 tier\n")
        lines.append("| Library | Order | Stage | Avg (s) | Min (s) | Status |")
        lines.append("|---|---:|---|---:|---:|---|")
        for order in sorted({r["order"] for r in secondary}):
            for lib in libraries:
                for stage in STAGES:
                    r = next(
                        (x for x in secondary if x["library"] == lib and x["stage"] == stage and x["order"] == order),
                        None,
                    )
                    if r is None:
                        continue
                    lines.append(
                        f"| {lib} | {order} | {stage} | {fmt(r['average_seconds'])} | "
                        f"{fmt(r['minimum_seconds'])} | {r['status']} |"
                    )
        lines.append("")

    lines.append("## Notes\n")
    lines.append(
        "- All times in seconds, from an in-process warmup + N-iteration "
        "`time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no "
        "subprocess/interpreter-startup overhead to subtract here, unlike "
        "`../jump_lengths`.\n"
        "- `rows_per_second` is `n_rows / minimum_seconds` for both stages, even "
        "though `predict` operates on far fewer output rows (one prediction per "
        "user) than `fit` consumed as input -- this is deliberately each *stage's* "
        "throughput relative to the tier's original input size, so the two stages "
        "are comparable to each other on one consistent axis.\n"
        "- Both scripts filter to users with more than `order` observations before "
        "timing (the minimum for a Markov chain of that order to have any "
        "transitions), so `n_rows`/`n_users` can be slightly below the tier's raw "
        "size -- see `prepare_data.py`/`prepare_yjmob_data.py` and either "
        "`compute_*.py`'s own filtering step.\n"
        "- A `—` rows/sec or blank row means that case was skipped, errored, or "
        "not run -- see the `reason`/`status` column (or "
        "`results/next_location_benchmark.csv`) for why.\n"
        "- **Read before trusting absolute numbers:** a RAID array consistency "
        "check (`/proc/mdstat`, unrelated to fastmob or this benchmark) was "
        "actively competing for disk I/O and CPU on this host while every result "
        "here was measured, at times severely -- e.g. plain multi-GB file reads "
        "independently stalling past 4 minutes, and a handful of cases (see "
        "`status: timeout` rows) not completing within their timeout at all "
        "(`fastmob-polars` at the `yjmob100M` tier, intermittently). Absolute "
        "seconds should be read as noisy, not precise, under this contention -- "
        "but since HuMobi and fastmob were always measured back-to-back under "
        "the same contention at a given tier, the *relative* HuMobi-vs-fastmob "
        "comparison each row shows remains meaningful.\n"
    )

    (RESULTS_DIR / "next_location_benchmark.md").write_text("\n".join(lines))


def time_cell(row) -> str:
    """Mean seconds of one stage (METHODOLOGY.md reports the mean, not the minimum); status text if not ok."""
    if row is None:
        return "not run"
    if row.get("status") != "ok":
        return row.get("status") or "n/a"
    return fmt_seconds(row.get("average_seconds"), digits=5)


def dataset_table_rows(primary, dataset: str):
    by_key = {(r["library"], r["tier"], r["stage"]): r for r in primary if r["dataset"] == dataset}
    tiers_present = [t for t in tier_order_for(dataset) if any(r["tier"] == t for r in primary if r["dataset"] == dataset)]
    table_rows = []
    for tier in tiers_present:
        fit_h = by_key.get(("humobi", tier, "fit"))
        pred_h = by_key.get(("humobi", tier, "predict"))
        fit_p = by_key.get(("fastmob-pandas", tier, "fit"))
        pred_p = by_key.get(("fastmob-pandas", tier, "predict"))
        fit_l = by_key.get(("fastmob-polars", tier, "fit"))
        pred_l = by_key.get(("fastmob-polars", tier, "predict"))
        n_rows = fit_h["n_rows"] if fit_h else (fit_p["n_rows"] if fit_p else None)
        table_rows.append(
            {
                "tier": tier,
                "n_rows": f"{n_rows:,}" if n_rows else "n/a",
                "humobi_fit": time_cell(fit_h),
                "humobi_predict": time_cell(pred_h),
                "fastmob_pandas_fit": time_cell(fit_p),
                "fastmob_pandas_predict": time_cell(pred_p),
                "fastmob_polars_fit": time_cell(fit_l),
                "fastmob_polars_predict": time_cell(pred_l),
            }
        )
    return table_rows


def speedup_note(primary, dataset: str) -> str:
    """Compute fit()/predict() speedup at the largest completed tier of `dataset`, for the note."""
    by_key = {(r["library"], r["tier"], r["stage"]): r for r in primary if r["dataset"] == dataset}
    for tier in reversed(tier_order_for(dataset)):
        fit_h = by_key.get(("humobi", tier, "fit"))
        pred_h = by_key.get(("humobi", tier, "predict"))
        fit_p = by_key.get(("fastmob-pandas", tier, "fit"))
        pred_p = by_key.get(("fastmob-pandas", tier, "predict"))
        if not all(r and r.get("status") == "ok" for r in (fit_h, pred_h, fit_p, pred_p)):
            continue
        fit_ratio = fit_h["average_seconds"] / fit_p["average_seconds"]
        predict_ratio = pred_h["average_seconds"] / pred_p["average_seconds"]
        return (
            f"At the largest completed {dataset} tier ({tier}), fastmob-pandas fit() is "
            f"{fit_ratio:.2f}$\\times$ the speed of HuMobi's and predict() is "
            f"{predict_ratio:.1f}$\\times$ the speed of HuMobi's (both $>1$ means fastmob faster)."
        )
    return ""


def write_tex_table(dataset: str, dataset_label: str, primary, label_suffix: str) -> str | None:
    table_rows = dataset_table_rows(primary, dataset)
    if not table_rows:
        return None
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        rf"\caption{{Runtime benchmark for next-location prediction (order-2 Markov chain) comparing HuMobi and fastmob on {dataset_label}.}}",
        rf"\label{{tab:next_location_benchmark_{label_suffix}}}",
        r"\begin{tabular}{lrrrrrrr}",
        r"\toprule",
        r"\textbf{Tier} & \textbf{Rows} & \textbf{HuMobi fit s} & \textbf{HuMobi predict s} & \textbf{Fastmob pandas fit s} & \textbf{Fastmob pandas predict s} & \textbf{Fastmob polars fit s} & \textbf{Fastmob polars predict s} \\",
        r"\midrule",
    ]
    for row in table_rows:
        lines.append(
            " & ".join(
                tex_escape(row[key])
                for key in (
                    "tier",
                    "n_rows",
                    "humobi_fit",
                    "humobi_predict",
                    "fastmob_pandas_fit",
                    "fastmob_pandas_predict",
                    "fastmob_polars_fit",
                    "fastmob_polars_predict",
                )
            )
            + r" \\"
        )
    speedup = speedup_note(primary, dataset)
    lines.extend(
        [
            r"\bottomrule",
            r"\end{tabular}",
            r"\begin{minipage}{\linewidth}",
            r"\vspace{1ex}",
            r"\footnotesize{\textit{Note:} Both libraries fit an order-2 (+backoff) Markov "
            r"chain over each user's own location-id sequence and predict a single next "
            r"location per user. fastmob fits every user's model in one parallel Rust "
            r"call (\texttt{markov\_fit\_indexed}) and, since a fit()-side optimization "
            r"(lazy per-user sequence materialization, see README.md's \textit{Findings} "
            r"section), extracts predict() contexts via a single vectorized "
            r"\texttt{numpy}/\texttt{pyarrow} batch rather than a per-user Python loop; "
            r"HuMobi builds one Python \texttt{MarkovChain} object per user in a "
            r"sequential loop (there is no population-level HuMobi API of its own -- see "
            r"\texttt{compute\_humobi.py}). Mean time across 3 profiler-free "
            r"\texttt{perf\_counter} rounds (1 untimed warmup excluded) is shown; "
            r"\texttt{not run} means that case timed out or was skipped -- see README.md. "
            + (speedup + " " if speedup else "")
            + r"HuMobi's \texttt{move\_from\_build} predicts via a stochastic draw "
            r"weighted by transition frequency; fastmob's \texttt{predict()} is a "
            r"deterministic top-1-by-count argmax -- see README.md before comparing "
            r"predicted locations directly. Both sides filter to users with more than "
            r"\texttt{order} observations before timing.}",
            r"\end{minipage}",
            r"\end{table}",
        ]
    )
    return "\n".join(lines)


def write_tex(rows):
    primary = [r for r in rows if r["order"] == 2]
    parts = []
    brightkite_table = write_tex_table("brightkite", "real Brightkite check-in data", primary, "brightkite")
    if brightkite_table:
        parts.append(brightkite_table)
    yjmob_table = write_tex_table("yjmob", "YJMob100K data up to 100M rows", primary, "yjmob")
    if yjmob_table:
        parts.append(yjmob_table)
    (RESULTS_DIR / "next_location_benchmark.tex").write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main():
    rows = load_all()
    if not rows:
        raise SystemExit(f"No result JSON files found under {RESULTS_RAW}")
    write_csv(rows)
    write_md(rows)
    write_tex(rows)
    print(f"Wrote {RESULTS_DIR / 'next_location_benchmark.csv'}")
    print(f"Wrote {RESULTS_DIR / 'next_location_benchmark.md'}")
    print(f"Wrote {RESULTS_DIR / 'next_location_benchmark.tex'}")


if __name__ == "__main__":
    main()
