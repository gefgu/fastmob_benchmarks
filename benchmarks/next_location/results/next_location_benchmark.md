# next_location Benchmark: HuMobi vs. fastmob (nightly)

`NextLocationPredictor.fit()`/`.predict()` (fastmob) vs. per-user `predictors.markov.MarkovChain` fit + `.move_from_build()` (HuMobi), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section).

**Two dataset families, never mixed in one row/axis:** real Brightkite check-ins tiered by complete user count (500 users / ~257k rows up to the full 51,406-user / ~4.75M-row dataset -- see `prepare_data.py`), and YJMob100K tiered by row count (100k up to the full ~111.5M-row dataset -- see `prepare_yjmob_data.py`), added to reach the 100M-row scale `../social_recast`/`../mobility_laws` already use, since Brightkite alone tops out at ~4.75M rows. See README.md's "Two dataset families" section for why they're kept separate rather than one combined size axis.

**Read README.md's "Findings" section before comparing predicted locations row-for-row** -- fastmob's `predict()` is a deterministic top-1-by-count argmax, while HuMobi's `.move()`/`.move_from_build()` is a *stochastic* draw weighted by transition frequency; the two are not expected to agree pointwise even given identical transition counts.

## Brightkite (real check-ins, tiered by user count): order=2, by tier

### Tier: n500 (256,736 rows, 466 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.31468 | 0.28585 | 898137.8 | ok |
| fastmob-pandas | predict | 0.02070 | 0.02051 | 12515833.9 | ok |
| fastmob-polars | fit | 0.31865 | 0.26142 | 982089.6 | ok |
| fastmob-polars | predict | 0.02031 | 0.01999 | 12845534.4 | ok |
| humobi | fit | 0.22734 | 0.22107 | 1161308.5 | ok |
| humobi | predict | 0.10305 | 0.09530 | 2694109.3 | ok |

### Tier: n2000 (754,087 rows, 1,831 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.89401 | 0.74242 | 1015718.9 | ok |
| fastmob-pandas | predict | 0.06339 | 0.06266 | 12035196.8 | ok |
| fastmob-polars | fit | 0.94836 | 0.76477 | 986033.6 | ok |
| fastmob-polars | predict | 0.05765 | 0.05724 | 13173857.8 | ok |
| humobi | fit | 0.56334 | 0.47036 | 1603194.2 | ok |
| humobi | predict | 0.29600 | 0.29389 | 2565856.3 | ok |

### Tier: n2757_1M (1,000,306 rows, 2,533 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.82484 | 0.78660 | 1271689.6 | ok |
| fastmob-pandas | predict | 0.04969 | 0.04933 | 20276533.0 | ok |
| fastmob-polars | fit | 1.25453 | 1.11969 | 893375.1 | ok |
| fastmob-polars | predict | 0.07375 | 0.07348 | 13612899.8 | ok |
| humobi | fit | 0.60700 | 0.57983 | 1725169.4 | ok |
| humobi | predict | 0.37022 | 0.36920 | 2709403.9 | ok |

### Tier: n8000 (2,165,896 rows, 7,152 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 2.52088 | 2.00617 | 1079614.7 | ok |
| fastmob-pandas | predict | 0.16270 | 0.16227 | 13347607.8 | ok |
| fastmob-polars | fit | 1.71418 | 1.56098 | 1387522.6 | ok |
| fastmob-polars | predict | 0.15703 | 0.15417 | 14048738.3 | ok |
| humobi | fit | 1.32643 | 1.27169 | 1703159.5 | ok |
| humobi | predict | 0.78255 | 0.78019 | 2776098.7 | ok |

### Tier: n20000 (3,678,290 rows, 17,236 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 2.80425 | 2.51517 | 1462442.6 | ok |
| fastmob-pandas | predict | 0.32383 | 0.32209 | 11420107.2 | ok |
| fastmob-polars | fit | 3.26750 | 3.10201 | 1185776.8 | ok |
| fastmob-polars | predict | 0.20431 | 0.20351 | 18074431.5 | ok |
| humobi | fit | 2.24685 | 2.20257 | 1669999.9 | ok |
| humobi | predict | 1.44514 | 1.44259 | 2549785.6 | ok |

### Tier: full (4,730,428 rows, 39,058 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 3.91245 | 3.74127 | 1264391.7 | ok |
| fastmob-pandas | predict | 0.35682 | 0.35216 | 13432450.4 | ok |
| fastmob-polars | fit | 4.31053 | 3.83846 | 1232376.5 | ok |
| fastmob-polars | predict | 0.45012 | 0.33842 | 13978077.9 | ok |
| humobi | fit | 2.96808 | 2.86199 | 1652842.9 | ok |
| humobi | predict | 2.35100 | 2.34863 | 2014123.1 | ok |

## YJMob100K (tiered by row count, up to 100M rows): order=2, by tier

### Tier: yjmob100k (100,000 rows, 74 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.08329 | 0.06482 | 1542674.6 | ok |
| fastmob-pandas | predict | 0.00477 | 0.00464 | 21575187.0 | ok |
| fastmob-polars | fit | 0.07680 | 0.06347 | 1575574.7 | ok |
| fastmob-polars | predict | 0.00284 | 0.00274 | 36540001.3 | ok |
| humobi | fit | 0.06830 | 0.06718 | 1488619.7 | ok |
| humobi | predict | 0.01288 | 0.01277 | 7829190.9 | ok |

### Tier: yjmob1M (1,000,000 rows, 815 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.69336 | 0.51088 | 1957424.0 | ok |
| fastmob-pandas | predict | 0.01794 | 0.01752 | 57076785.9 | ok |
| fastmob-polars | fit | 0.77323 | 0.56688 | 1764035.3 | ok |
| fastmob-polars | predict | 0.01685 | 0.01630 | 61370050.8 | ok |
| humobi | fit | 0.70423 | 0.68490 | 1460068.8 | ok |
| humobi | predict | 0.13382 | 0.13292 | 7523126.2 | ok |

### Tier: yjmob10M (10,000,000 rows, 8,386 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 4.31776 | 3.70457 | 2699369.6 | ok |
| fastmob-pandas | predict | 0.10365 | 0.10282 | 97259215.3 | ok |
| fastmob-polars | fit | 4.39355 | 3.68107 | 2716599.6 | ok |
| fastmob-polars | predict | 0.10077 | 0.10069 | 99312734.4 | ok |
| humobi | fit | 7.22927 | 6.89896 | 1449493.0 | ok |
| humobi | predict | 1.27073 | 1.26557 | 7901606.4 | ok |

### Tier: yjmob100M (100,000,000 rows, 88,532 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 44.39354 | 35.89115 | 2786202.0 | ok |
| fastmob-pandas | predict | 1.03848 | 1.01506 | 98516216.8 | ok |
| fastmob-polars | fit | — | — | — | not run |
| fastmob-polars | predict | — | — | — | not run |
| humobi | fit | 77.66110 | 74.69415 | 1338792.9 | ok |
| humobi | predict | 13.92066 | 13.89411 | 7197294.7 | ok |

### Tier: yjmobfull (111,535,175 rows, 100,000 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 47.92571 | 39.68228 | 2810705.1 | ok |
| fastmob-pandas | predict | 1.15138 | 1.12957 | 98741269.1 | ok |
| fastmob-polars | fit | 47.57785 | 39.70512 | 2809088.1 | ok |
| fastmob-polars | predict | 1.10167 | 1.08299 | 102987671.8 | ok |
| humobi | fit | 86.60281 | 83.79565 | 1331037.7 | ok |
| humobi | predict | 15.05516 | 15.01484 | 7428331.3 | ok |

## Secondary sweep: order 1/2/3 at the Brightkite n8000 tier

| Library | Order | Stage | Avg (s) | Min (s) | Status |
|---|---:|---|---:|---:|---|
| fastmob-pandas | 1 | fit | 1.83751 | 1.66600 | ok |
| fastmob-pandas | 1 | predict | 0.15954 | 0.15173 | ok |
| fastmob-polars | 1 | fit | 1.98527 | 1.45114 | ok |
| fastmob-polars | 1 | predict | 0.15828 | 0.15805 | ok |
| humobi | 1 | fit | 1.27423 | 1.26938 | ok |
| humobi | 1 | predict | 0.52918 | 0.52783 | ok |
| fastmob-pandas | 3 | fit | 2.06503 | 1.53237 | ok |
| fastmob-pandas | 3 | predict | 0.11497 | 0.11470 | ok |
| fastmob-polars | 3 | fit | 2.15637 | 1.93551 | ok |
| fastmob-polars | 3 | predict | 0.14218 | 0.10725 | ok |
| humobi | 3 | fit | 1.37178 | 1.32785 | ok |
| humobi | 3 | predict | 1.04277 | 1.03955 | ok |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `../jump_lengths`.
- `rows_per_second` is `n_rows / minimum_seconds` for both stages, even though `predict` operates on far fewer output rows (one prediction per user) than `fit` consumed as input -- this is deliberately each *stage's* throughput relative to the tier's original input size, so the two stages are comparable to each other on one consistent axis.
- Both scripts filter to users with more than `order` observations before timing (the minimum for a Markov chain of that order to have any transitions), so `n_rows`/`n_users` can be slightly below the tier's raw size -- see `prepare_data.py`/`prepare_yjmob_data.py` and either `compute_*.py`'s own filtering step.
- A `—` rows/sec or blank row means that case was skipped, errored, or not run -- see the `reason`/`status` column (or `results/next_location_benchmark.csv`) for why.
- **Read before trusting absolute numbers:** a RAID array consistency check (`/proc/mdstat`, unrelated to fastmob or this benchmark) was actively competing for disk I/O and CPU on this host while every result here was measured, at times severely -- e.g. plain multi-GB file reads independently stalling past 4 minutes, and a handful of cases (see `status: timeout` rows) not completing within their timeout at all (`fastmob-polars` at the `yjmob100M` tier, intermittently). Absolute seconds should be read as noisy, not precise, under this contention -- but since HuMobi and fastmob were always measured back-to-back under the same contention at a given tier, the *relative* HuMobi-vs-fastmob comparison each row shows remains meaningful.
