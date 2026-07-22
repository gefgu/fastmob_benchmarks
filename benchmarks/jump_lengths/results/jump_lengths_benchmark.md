# jump_lengths Benchmark: Cross-Library Comparison

**Methodology caveat (read this first):** the 8 libraries below (everything except the two `fastmob-*` rows) were measured with `hyperfine` timing a whole subprocess (interpreter startup + imports + data loading + compute), then had a per-library **baseline** subtracted (same interpreter, same data load, no compute) to isolate compute-only time — see `benchmarks/jump_lengths/README.md` for the full design. The **`fastmob-pandas`/`fastmob-polars`** rows are **cited, not re-run** — copied as-is from fastmob's own already-published results (`fastmob/benchmarks/results/fastmob_spatial_speed_sorted_{pandas,polars}.json`), which use an in-process `perf_counter()` loop, not subprocess/hyperfine timing. fastmob's numbers therefore have **zero process-startup/import overhead baked in**, unlike the other 8 rows which have that overhead measured and subtracted out but not eliminated as cleanly as fastmob's in-process loop does. **Do not read the fastmob rows as directly apples-to-apples with the other 8** — they are the closest available comparison, not a perfectly matched one.

All 5 sizes and the sort/"presorted" input order mirror fastmob's own benchmark suite (`fastmob/benchmarks/individual/speed_suite.py`'s `DEFAULT_SIZES` and sorted-input-order concept — fastmob's codebase has no separate "indexed" concept at all, only "raw" and "sorted"/"presorted"; this report treats the user's "indexed/presorted" request as referring to that sorted/presorted variant).

## Size: 1k (1,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.44207 | 1.69964 | **1.25757** | 1.13772 | ok |
| movingpandas | 0.38806 | 0.92989 | **0.54183** | 0.49180 | ok |
| ptrail | 0.39016 | 2.47727 | **2.08711** | 1.90535 | ok |
| scikitmobility | 0.42668 | 1.85875 | **1.43207** | 1.20852 | ok |
| trackintel | 0.39331 | 2.07922 | **1.68591** | 1.60479 | ok |
| tracktable | 0.38437 | 0.37232 | **-0.01204** | 0.03311 | ok |
| transbigdata | 0.42798 | 1.28054 | **0.85255** | 0.80762 | ok |
| movetk | 0.01442 | 0.01469 | **0.00027** | 0.00063 | ok |
| fastmob-pandas | — | — | **0.01189** | 0.00634 | cited_not_measured |
| fastmob-polars | — | — | **0.00909** | 0.00686 | cited_not_measured |

## Size: 10k (10,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.44643 | 1.70502 | **1.25859** | 1.14059 | ok |
| movingpandas | 0.35772 | 2.02429 | **1.66657** | 1.64926 | ok |
| ptrail | 0.37039 | 2.32529 | **1.95491** | 1.90991 | ok |
| scikitmobility | 0.41870 | 1.84949 | **1.43079** | 1.29818 | ok |
| trackintel | 0.38971 | 2.08543 | **1.69572** | 1.63910 | ok |
| tracktable | 0.35715 | 0.52871 | **0.17156** | 0.17273 | ok |
| transbigdata | 0.37966 | 1.22654 | **0.84688** | 0.80730 | ok |
| movetk | 0.03564 | 0.05320 | **0.01757** | 0.00993 | ok |
| fastmob-pandas | — | — | **0.00674** | 0.00662 | cited_not_measured |
| fastmob-polars | — | — | **0.01171** | 0.00935 | cited_not_measured |

## Size: 100k (100,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.53169 | 1.93536 | **1.40367** | 1.36921 | ok |
| movingpandas | 0.44167 | 12.78652 | **12.34486** | 12.11136 | ok |
| ptrail | 0.45070 | 3.29105 | **2.84035** | 2.59671 | ok |
| scikitmobility | 0.49607 | 2.39090 | **1.89482** | 1.72167 | ok |
| trackintel | 0.42269 | 2.28171 | **1.85902** | 1.79115 | ok |
| tracktable | 0.42719 | 2.33824 | **1.91104** | 1.71860 | ok |
| transbigdata | 0.46216 | 1.34028 | **0.87812** | 0.86158 | ok |
| movetk | 0.16593 | 0.21682 | **0.05090** | 0.05910 | ok |
| fastmob-pandas | — | — | **0.02338** | 0.01288 | cited_not_measured |
| fastmob-polars | — | — | **0.01418** | 0.01081 | cited_not_measured |

## Size: 1M (1,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 1.33375 | 6.39962 | **5.06587** | 4.78483 | ok |
| movingpandas | 1.22080 | 109.02363 | **107.80284** | 107.76250 | ok |
| ptrail | 1.26189 | 8.59716 | **7.33526** | 6.74355 | ok |
| scikitmobility | 1.30710 | 8.55544 | **7.24834** | 6.89533 | ok |
| trackintel | 1.21781 | 5.30209 | **4.08427** | 3.84662 | ok |
| tracktable | 1.36487 | 18.36629 | **17.00142** | 16.41320 | ok |
| transbigdata | 1.21519 | 3.23620 | **2.02101** | 1.97975 | ok |
| movetk | 0.73935 | 1.17156 | **0.43221** | 0.41422 | ok |
| fastmob-pandas | — | — | **0.04253** | 0.03956 | cited_not_measured |
| fastmob-polars | — | — | **0.03535** | 0.03382 | cited_not_measured |

## Size: 4M (4,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 3.91515 | 30.79045 | **26.87530** | 26.38322 | ok |
| movingpandas | 3.94460 | 432.28127 | **428.33667** | 427.35726 | ok |
| ptrail | 4.05494 | 96.86729 | **92.81235** | 90.49627 | ok |
| scikitmobility | 4.09209 | 35.33868 | **31.24659** | 30.65804 | ok |
| trackintel | 3.99280 | 14.19308 | **10.20028** | 10.01207 | ok |
| tracktable | 3.97366 | 75.72564 | **71.75198** | 70.70801 | ok |
| transbigdata | 4.09330 | 11.31414 | **7.22083** | 7.26282 | ok |
| movetk | 2.81353 | 4.48738 | **1.67384** | 1.64428 | ok |
| fastmob-pandas | — | — | **0.40390** | 0.32640 | cited_not_measured |
| fastmob-polars | — | — | **0.15993** | 0.15346 | cited_not_measured |

## Notes

- All times in seconds. `—` means no data (skipped or not applicable).
- A negative or near-zero adjusted value (e.g. Tracktable at 1k, -0.012s) is measurement noise, not a real negative compute time — it happens when actual compute is small relative to process-startup variance between the separately-run baseline and full hyperfine invocations; treat any |adjusted| below ~0.02s as "too fast to distinguish from baseline noise at this sample size" rather than a precise number.
- `baseline`/`full` columns are hyperfine's **mean** wall-clock time for that command across its configured run count; `adjusted` = `full - baseline`, computed separately for mean and min (never cross-subtracted).
- Tracktable at 1M/4M used fewer hyperfine runs (`--warmup 0 --min-runs 3`) than the other sizes/libraries (`--warmup 1 --min-runs 10`) because its jump-lengths path is an unvectorized per-row Python object-construction loop — confirmed via a pre-sweep timed trial (~20s at 1M, ~79s at 4M) before committing to a run count, to keep total sweep time bounded.
- HuMobi used `--min-runs 5` (vs. the default tier's 10) since it pulls in TensorFlow transitively, and process-startup/import time dominates and is low-variance run-to-run.
- MovingPandas at 1M/4M used only **2 runs** (hyperfine's minimum possible), discovered live during the sweep: its geodesic-distance path (`add_distance`, via geopy) is not vectorized and turned out far slower than every other library here — ~109s per run at 1M, ~432s per run at 4M. It also raised on a handful of Brightkite rows with out-of-range lat/lon (a real data-quality issue affecting 4 rows at 1M, 109 at 4M out of the total) since geopy validates coordinate ranges strictly where every other library here doesn't; those rows are filtered in `compute_movingpandas.py` before geometry construction, the same category of library-specific preprocessing as the geometry construction itself.
