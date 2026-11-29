# motif_creation_table.tex — investigative trail

## 2026-09-07: filled in Core i7, and fixed a real average-vs-minimum bug

The table was showing `n/a` for both Core i7 columns even though i7's
`motifs` campaign (see `REMAINING_BENCHMARKS_PLAN.md`) had already landed
complete 10-row results at
`benchmarks/motifs/results/py312_intel_core_i7_10700_16c/motif_benchmarks.json`
— the table just hadn't been regenerated since. Filled in from that file.

While rebuilding the table, found that `fmt_pair()` in
`benchmarks/motifs/run_table_benchmarks.py` was reading
`row["minimum_seconds"]`, not `row["average_seconds"]` — a real violation of
this repo's "report average time, not minimum" convention
(`CLAUDE.md`). This wasn't a rounding-level difference: e.g. Xeon
`100M`/pandas was showing `13.7097` (the minimum of 3 runs) when the true
average was `21.5799` — variance on that case is large enough that min and
average tell different stories. Fixed `fmt_pair()` to use
`average_seconds`, then regenerated every per-host `tables/` output via
`--tables-from` (values below reflect the fix, not just the i7 fill-in):

| host | size | pandas: old (min) → new (avg) | polars: old (min) → new (avg) |
|---|---|---|---|
| Ryzen | 100k | 0.0069 → 0.0078 | 0.0019 → 0.0020 |
| Ryzen | 100M | 3.5758 → 3.5762 | 0.4235 → 0.4404 |
| Xeon | 100k | 0.1834 → 0.2281 | 0.0249 → 0.0291 |
| Xeon | 100M | 13.7097 → 21.5799 | 6.4421 → 6.7546 |
| Xeon | full | 10.9398 → 11.0479 | timeout (unchanged) |

Ryzen's numbers barely moved (low run-to-run variance on that host); Xeon's
moved a lot, especially at 100M — worth keeping in mind if this table gets
compared against anything cited from before this fix.

## Source data and provenance

This is a hand-assembled 3-host table (no combiner script exists in this
repo for cross-host tables — same situation as
`benchmarks/mobility_laws/results/.../mobility_laws_table.tex`). Sources,
each column already CPU-labeled per `MULTI_CPU_BENCHMARKS.md`'s
"don't combine without labeling" rule:

- Ryzen: `benchmarks/motifs/results/py312_amd_ryzen_9_9950x3d_32c/motif_benchmarks.json`
- Core i7: `benchmarks/motifs/results/py312_intel_core_i7_10700_16c/motif_benchmarks.json`
- Xeon: `benchmarks/motifs/results/py313_intel_xeon_silver_4316_40c/table_benchmarks.json`

Memory is `operation_memory_mb` (Memray native-trace peak) from the same
JSON, formatted to 1 decimal. `timeout` cells are genuine `status: "timeout"`
results (1800s budget), not missing data — currently only Xeon
full/polars.

## Open item

The single-host 3-column tables under each host's own `tables/` directory
(`motif_creation_table.tex`/`.csv`, produced directly by
`run_table_benchmarks.py --tables-from`) were also regenerated with the
`average_seconds` fix and now disagree with this combined table only in
scope (fastmob-only, one CPU) — no further action needed there.
