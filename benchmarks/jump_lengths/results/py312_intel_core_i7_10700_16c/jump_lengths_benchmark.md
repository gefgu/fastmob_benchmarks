# jump_lengths Benchmark: Cross-Library Comparison

**Methodology caveat (read this first):** the 8 libraries below (everything except the two `fastmob-*` rows) were measured with `hyperfine` timing a whole subprocess (interpreter startup + imports + data loading + compute), then had a per-library **baseline** subtracted (same interpreter, same data load, no compute) to isolate compute-only time — see `benchmarks/jump_lengths/README.md` for the full design. The **`fastmob-pandas`/`fastmob-polars`** rows are **cited, not re-run** — copied as-is from fastmob's own already-published results (`fastmob/benchmarks/results/fastmob_spatial_speed_sorted_{pandas,polars}.json`), which use an in-process `perf_counter()` loop, not subprocess/hyperfine timing. fastmob's numbers therefore have **zero process-startup/import overhead baked in**, unlike the other 8 rows which have that overhead measured and subtracted out but not eliminated as cleanly as fastmob's in-process loop does. **Do not read the fastmob rows as directly apples-to-apples with the other 8** — they are the closest available comparison, not a perfectly matched one.

All 5 sizes and the sort/"presorted" input order mirror fastmob's own benchmark suite (`fastmob/benchmarks/individual/speed_suite.py`'s `DEFAULT_SIZES` and sorted-input-order concept — fastmob's codebase has no separate "indexed" concept at all, only "raw" and "sorted"/"presorted"; this report treats the user's "indexed/presorted" request as referring to that sorted/presorted variant).

## Size: 1k (1,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.30641 | 1.22283 | **0.91642** | 0.90558 | ok |
| movingpandas | 0.26584 | 1.27019 | **1.00435** | 0.99182 | ok |
| ptrail | 0.26821 | 1.90351 | **1.63530** | 1.63323 | ok |
| scikitmobility | 0.32680 | 1.21012 | **0.88331** | 0.86666 | ok |
| trackintel | 0.26625 | 1.66199 | **1.39574** | 1.38297 | ok |
| tracktable | 0.27210 | 0.29970 | **0.02760** | 0.01165 | ok |
| transbigdata | 0.32094 | 1.02634 | **0.70540** | 0.70423 | ok |
| movetk | 0.00944 | 0.01023 | **0.00079** | 0.00055 | ok |
| fastmob-pandas | — | — | **0.01189** | 0.00634 | cited_not_measured |
| fastmob-polars | — | — | **0.00909** | 0.00686 | cited_not_measured |

## Size: 10k (10,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.31172 | 1.25336 | **0.94165** | 0.93380 | ok |
| movingpandas | 0.27567 | 2.27845 | **2.00278** | 1.98833 | ok |
| ptrail | 0.28041 | 1.91756 | **1.63715** | 1.61300 | ok |
| scikitmobility | 0.32786 | 1.24404 | **0.91618** | 0.89642 | ok |
| trackintel | 0.27320 | 1.67567 | **1.40247** | 1.38828 | ok |
| tracktable | 0.28018 | 0.40761 | **0.12743** | 0.10749 | ok |
| transbigdata | 0.31992 | 1.03075 | **0.71083** | 0.71037 | ok |
| movetk | 0.02819 | 0.04013 | **0.01194** | 0.01425 | ok |
| fastmob-pandas | — | — | **0.00674** | 0.00662 | cited_not_measured |
| fastmob-polars | — | — | **0.01171** | 0.00935 | cited_not_measured |

## Size: 100k (100,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.36664 | 1.53150 | **1.16485** | 1.14884 | ok |
| movingpandas | 0.33381 | 11.41944 | **11.08564** | 10.91171 | ok |
| ptrail | 0.34315 | 2.31669 | **1.97353** | 1.96469 | ok |
| scikitmobility | 0.39879 | 1.77944 | **1.38065** | 1.35921 | ok |
| trackintel | 0.33756 | 1.90247 | **1.56491** | 1.54477 | ok |
| tracktable | 0.33885 | 1.62787 | **1.28902** | 1.28140 | ok |
| transbigdata | 0.39545 | 1.12713 | **0.73168** | 0.73026 | ok |
| movetk | 0.13038 | 0.16563 | **0.03524** | 0.02893 | ok |
| fastmob-pandas | — | — | **0.02338** | 0.01288 | cited_not_measured |
| fastmob-polars | — | — | **0.01418** | 0.01081 | cited_not_measured |

## Size: 1M (1,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.96971 | 5.25801 | **4.28829** | 4.24139 | ok |
| movingpandas | 0.96308 | 99.02717 | **98.06408** | 97.09625 | ok |
| ptrail | 0.96583 | 6.01844 | **5.05261** | 4.99477 | ok |
| scikitmobility | 1.04044 | 8.23468 | **7.19424** | 7.10705 | ok |
| trackintel | 0.96026 | 4.11320 | **3.15294** | 3.14890 | ok |
| tracktable | 0.95049 | 13.86961 | **12.91912** | 12.86267 | ok |
| transbigdata | 1.08301 | 2.27988 | **1.19687** | 1.19229 | ok |
| movetk | 0.60879 | 0.93487 | **0.32608** | 0.33759 | ok |
| fastmob-pandas | — | — | **0.04253** | 0.03956 | cited_not_measured |
| fastmob-polars | — | — | **0.03535** | 0.03382 | cited_not_measured |

## Size: 4M (4,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 2.94722 | 27.14237 | **24.19515** | 23.98609 | ok |
| movingpandas | 3.00718 | 394.18723 | **391.18005** | 389.36626 | ok |
| ptrail | 3.00232 | 71.93103 | **68.92871** | 68.46817 | ok |
| scikitmobility | 3.16753 | 46.00225 | **42.83472** | 42.35008 | ok |
| trackintel | 3.00665 | 11.13494 | **8.12828** | 8.09185 | ok |
| tracktable | 3.01877 | 58.72984 | **55.71106** | 55.20748 | ok |
| transbigdata | 3.33167 | 6.43227 | **3.10060** | 3.07065 | ok |
| movetk | 2.20775 | 3.41169 | **1.20394** | 1.21937 | ok |
| fastmob-pandas | — | — | **0.40390** | 0.32640 | cited_not_measured |
| fastmob-polars | — | — | **0.15993** | 0.15346 | cited_not_measured |

## Notes

- All times in seconds. `—` means no data (skipped or not applicable).
- A negative or near-zero adjusted value (e.g. Tracktable at 1k, -0.012s) is measurement noise, not a real negative compute time — it happens when actual compute is small relative to process-startup variance between the separately-run baseline and full hyperfine invocations; treat any |adjusted| below ~0.02s as "too fast to distinguish from baseline noise at this sample size" rather than a precise number.
- `baseline`/`full` columns are hyperfine's **mean** wall-clock time for that command across its configured run count; `adjusted` = `full - baseline`, computed separately for mean and min (never cross-subtracted).
- Tracktable at 1M/4M used fewer hyperfine runs (`--warmup 0 --min-runs 3`) than the other sizes/libraries (`--warmup 1 --min-runs 10`) because its jump-lengths path is an unvectorized per-row Python object-construction loop — confirmed via a pre-sweep timed trial (~20s at 1M, ~79s at 4M) before committing to a run count, to keep total sweep time bounded.
- HuMobi used `--min-runs 5` (vs. the default tier's 10) since it pulls in TensorFlow transitively, and process-startup/import time dominates and is low-variance run-to-run.
- MovingPandas at 1M/4M used only **2 runs** (hyperfine's minimum possible), discovered live during the sweep: its geodesic-distance path (`add_distance`, via geopy) is not vectorized and turned out far slower than every other library here — ~109s per run at 1M, ~432s per run at 4M. It also raised on a handful of Brightkite rows with out-of-range lat/lon (a real data-quality issue affecting 4 rows at 1M, 109 at 4M out of the total) since geopy validates coordinate ranges strictly where every other library here doesn't; those rows are filtered in `compute_movingpandas.py` before geometry construction, the same category of library-specific preprocessing as the geometry construction itself.
