# sparkmobility_comparison notes

Companion to `sparkmobility_comparison.{csv,tex}`. Full discussion is in `benchmarks/sparkmobility/REPORT.md`.

- Cells are average seconds / peak MB. Speedup is sparkmobility time over fastmob time. Memory is a peak-RSS delta against a load-only baseline.
- Sub-10 ms times are shown as `0.00`/`0.01` in the csv/tex because of 2-decimal formatting. Use the checkpoint JSONs or REPORT.md for the precise values.
- `timegeo` is `n/a` because the native binary did not build and fastmob has no analogue.
- Dependent cases read staged stay results from an unmeasured child process (`/mnt/raid5/tmp/sparkmobility_stage`) so the prerequisite's peak RSS doesn't leak in.
- Spark runs local[40] with 128 GB, JAVA_HOME is JDK 11, sparkmobility is GitHub main 7931197.
- Open items: untimed correctness cross-check (home/work agreement, per-user stays), plots (`sparkmobility` colour not yet registered in `benchmarks/plot_benchmarks.py`), investigating why OD/stay-count output sizes differ, a Ryzen/i7 run.
- Table notes are still to be made journal-short in the `.tex` caption if this goes into a paper; the current caption is one line.
