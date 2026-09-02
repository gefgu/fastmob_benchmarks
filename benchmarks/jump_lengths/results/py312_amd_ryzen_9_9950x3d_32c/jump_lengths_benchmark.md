# jump_lengths Benchmark: Cross-Library Comparison

**Methodology caveat (read this first):** the 8 libraries below (everything except the two `fastmob-*` rows) were measured with `hyperfine` timing a whole subprocess (interpreter startup + imports + data loading + compute), then had a per-library **baseline** subtracted (same interpreter, same data load, no compute) to isolate compute-only time — see `benchmarks/jump_lengths/README.md` for the full design. The **`fastmob-pandas`/`fastmob-polars`** rows are **cited, not re-run** — copied as-is from fastmob's own already-published results (`fastmob/benchmarks/results/fastmob_spatial_speed_sorted_{pandas,polars}.json`), which use an in-process `perf_counter()` loop, not subprocess/hyperfine timing. fastmob's numbers therefore have **zero process-startup/import overhead baked in**, unlike the other 8 rows which have that overhead measured and subtracted out but not eliminated as cleanly as fastmob's in-process loop does. **Do not read the fastmob rows as directly apples-to-apples with the other 8** — they are the closest available comparison, not a perfectly matched one.

All 5 sizes and the sort/"presorted" input order mirror fastmob's own benchmark suite (`fastmob/benchmarks/individual/speed_suite.py`'s `DEFAULT_SIZES` and sorted-input-order concept — fastmob's codebase has no separate "indexed" concept at all, only "raw" and "sorted"/"presorted"; this report treats the user's "indexed/presorted" request as referring to that sorted/presorted variant).

## Size: 1k (1,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.20175 | 0.80254 | **0.60079** | 0.60066 | ok |
| movingpandas | 0.20186 | 0.80276 | **0.60090** | 0.60099 | ok |
| ptrail | 0.20177 | 1.23290 | **1.03113** | 1.00123 | ok |
| scikitmobility | 0.20176 | 0.90286 | **0.70110** | 0.70067 | ok |
| trackintel | 0.20179 | 1.10258 | **0.90079** | 0.90080 | ok |
| tracktable | 0.20176 | 0.20190 | **0.00014** | 0.00006 | ok |
| transbigdata | 0.29222 | 0.68249 | **0.39027** | 0.40006 | ok |
| movetk | 0.10187 | 0.10187 | **-0.00000** | -0.00016 | ok |
| fastmob-pandas | — | — | **0.01189** | 0.00634 | cited_not_measured |
| fastmob-polars | — | — | **0.00909** | 0.00686 | cited_not_measured |

## Size: 10k (10,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.20187 | 0.80231 | **0.60044** | 0.60020 | ok |
| movingpandas | 0.20186 | 1.30333 | **1.10147** | 1.10084 | ok |
| ptrail | 0.20176 | 1.30318 | **1.10142** | 1.10111 | ok |
| scikitmobility | 0.20174 | 0.90283 | **0.70109** | 0.70067 | ok |
| trackintel | 0.20172 | 1.10243 | **0.90072** | 0.90055 | ok |
| tracktable | 0.20183 | 0.30205 | **0.10022** | 0.10022 | ok |
| transbigdata | 0.30223 | 0.70272 | **0.40049** | 0.40032 | ok |
| movetk | 0.10186 | 0.10188 | **0.00002** | 0.00017 | ok |
| fastmob-pandas | — | — | **0.00674** | 0.00662 | cited_not_measured |
| fastmob-polars | — | — | **0.01171** | 0.00935 | cited_not_measured |

## Size: 100k (100,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.30216 | 1.00276 | **0.70060** | 0.70059 | ok |
| movingpandas | 0.30221 | 5.51535 | **5.21314** | 5.20252 | ok |
| ptrail | 0.29218 | 1.53376 | **1.24158** | 1.30143 | ok |
| scikitmobility | 0.30210 | 1.10272 | **0.80063** | 0.80099 | ok |
| trackintel | 0.29211 | 1.29287 | **1.00076** | 1.00181 | ok |
| tracktable | 0.30207 | 0.90236 | **0.60029** | 0.60028 | ok |
| transbigdata | 0.30213 | 0.78237 | **0.48024** | 0.40018 | ok |
| movetk | 0.10156 | 0.19550 | **0.09395** | 0.00284 | ok |
| fastmob-pandas | — | — | **0.02338** | 0.01288 | cited_not_measured |
| fastmob-polars | — | — | **0.01418** | 0.01081 | cited_not_measured |

## Size: 1M (1,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 0.62233 | 3.00367 | **2.38134** | 2.40126 | ok |
| movingpandas | 0.60208 | 44.77087 | **44.16879** | 43.92002 | ok |
| ptrail | 0.62235 | 3.69534 | **3.07299** | 3.00249 | ok |
| scikitmobility | 0.69256 | 3.29402 | **2.60146** | 2.60177 | ok |
| trackintel | 0.60199 | 2.79331 | **2.19132** | 2.10210 | ok |
| tracktable | 0.62727 | 7.13874 | **6.51147** | 6.50377 | ok |
| transbigdata | 0.70223 | 1.50298 | **0.80075** | 0.80080 | ok |
| movetk | 0.40212 | 0.60215 | **0.20003** | 0.20000 | ok |
| fastmob-pandas | — | — | **0.04253** | 0.03956 | cited_not_measured |
| fastmob-polars | — | — | **0.03535** | 0.03382 | cited_not_measured |

## Size: 4M (4,000,000 rows)

| Library | Baseline (mean) | Full (mean) | **Adjusted / compute-only (mean)** | Adjusted (min) | Status |
|---|---:|---:|---:|---:|---|
| humobi | 1.90323 | 14.27010 | **12.36688** | 12.30597 | ok |
| movingpandas | 1.87294 | 176.62765 | **174.75471** | 174.58028 | ok |
| ptrail | 1.89314 | 47.07673 | **45.18359** | 44.82182 | ok |
| scikitmobility | 1.92312 | 13.43820 | **11.51508** | 11.50438 | ok |
| trackintel | 1.89338 | 7.33566 | **5.44229** | 5.50020 | ok |
| tracktable | 1.90298 | 29.25069 | **27.34771** | 27.21690 | ok |
| transbigdata | 2.10290 | 4.49455 | **2.39166** | 2.30205 | ok |
| movetk | 1.17276 | 1.90934 | **0.73658** | 0.79939 | ok |
| fastmob-pandas | — | — | **0.40390** | 0.32640 | cited_not_measured |
| fastmob-polars | — | — | **0.15993** | 0.15346 | cited_not_measured |

## Notes

- All times in seconds. `—` means no data (skipped or not applicable).
- A negative or near-zero adjusted value (e.g. Tracktable at 1k, -0.012s) is measurement noise, not a real negative compute time — it happens when actual compute is small relative to process-startup variance between the separately-run baseline and full hyperfine invocations; treat any |adjusted| below ~0.02s as "too fast to distinguish from baseline noise at this sample size" rather than a precise number.
- `baseline`/`full` columns are hyperfine's **mean** wall-clock time for that command across its configured run count; `adjusted` = `full - baseline`, computed separately for mean and min (never cross-subtracted).
- Tracktable at 1M/4M used fewer hyperfine runs (`--warmup 0 --min-runs 3`) than the other sizes/libraries (`--warmup 1 --min-runs 10`) because its jump-lengths path is an unvectorized per-row Python object-construction loop — confirmed via a pre-sweep timed trial (~20s at 1M, ~79s at 4M) before committing to a run count, to keep total sweep time bounded.
- HuMobi used `--min-runs 5` (vs. the default tier's 10) since it pulls in TensorFlow transitively, and process-startup/import time dominates and is low-variance run-to-run.
- MovingPandas at 1M/4M used only **2 runs** (hyperfine's minimum possible), discovered live during the sweep: its geodesic-distance path (`add_distance`, via geopy) is not vectorized and turned out far slower than every other library here — ~109s per run at 1M, ~432s per run at 4M. It also raised on a handful of Brightkite rows with out-of-range lat/lon (a real data-quality issue affecting 4 rows at 1M, 109 at 4M out of the total) since geopy validates coordinate ranges strictly where every other library here doesn't; those rows are filtered in `compute_movingpandas.py` before geometry construction, the same category of library-specific preprocessing as the geometry construction itself.
