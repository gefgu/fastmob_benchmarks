# next_location Benchmark: HuMobi vs. fastmob (nightly)

`NextLocationPredictor.fit()`/`.predict()` (fastmob) vs. per-user `predictors.markov.MarkovChain` fit + `.move_from_build()` (HuMobi), timed per-stage in-process (no hyperfine subprocess/baseline-subtraction step -- see README.md's "Timing method" section).

**Two dataset families, never mixed in one row/axis:** real Brightkite check-ins tiered by complete user count (500 users / ~257k rows up to the full 51,406-user / ~4.75M-row dataset -- see `prepare_data.py`), and YJMob100K tiered by row count (100k up to the full ~111.5M-row dataset -- see `prepare_yjmob_data.py`), added to reach the 100M-row scale `../social_recast`/`../mobility_laws` already use, since Brightkite alone tops out at ~4.75M rows. See README.md's "Two dataset families" section for why they're kept separate rather than one combined size axis.

**Read README.md's "Findings" section before comparing predicted locations row-for-row** -- fastmob's `predict()` is a deterministic top-1-by-count argmax, while HuMobi's `.move()`/`.move_from_build()` is a *stochastic* draw weighted by transition frequency; the two are not expected to agree pointwise even given identical transition counts.

## Brightkite (real check-ins, tiered by user count): order=2, by tier

### Tier: n500 (256,736 rows, 466 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.05091 | 0.04927 | 5211281.3 | ok |
| fastmob-pandas | predict | 0.00094 | 0.00088 | 291383821.7 | ok |
| fastmob-polars | fit | 0.03639 | 0.03277 | 7835105.1 | ok |
| fastmob-polars | predict | 0.00080 | 0.00059 | 431991395.1 | ok |
| humobi | fit | 0.07344 | 0.06961 | 3688030.8 | ok |
| humobi | predict | 0.04002 | 0.03949 | 6501975.9 | ok |

### Tier: n2000 (754,087 rows, 1,831 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.13973 | 0.12345 | 6108171.4 | ok |
| fastmob-pandas | predict | 0.00215 | 0.00206 | 366045831.0 | ok |
| fastmob-polars | fit | 0.10524 | 0.09271 | 8133939.3 | ok |
| fastmob-polars | predict | 0.00168 | 0.00148 | 507741828.1 | ok |
| humobi | fit | 0.21623 | 0.20737 | 3636395.0 | ok |
| humobi | predict | 0.11767 | 0.11739 | 6423831.2 | ok |

### Tier: n2757_1M (1,000,306 rows, 2,533 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.18467 | 0.16594 | 6028113.0 | ok |
| fastmob-pandas | predict | 0.00281 | 0.00270 | 370839842.5 | ok |
| fastmob-polars | fit | 0.14133 | 0.12286 | 8141816.3 | ok |
| fastmob-polars | predict | 0.00231 | 0.00202 | 495519916.5 | ok |
| humobi | fit | 0.29348 | 0.27040 | 3699398.9 | ok |
| humobi | predict | 0.15438 | 0.15283 | 6545290.1 | ok |

### Tier: n8000 (2,165,896 rows, 7,152 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.38472 | 0.33968 | 6376241.6 | ok |
| fastmob-pandas | predict | 0.00888 | 0.00832 | 260331709.1 | ok |
| fastmob-polars | fit | 0.27696 | 0.24454 | 8856987.8 | ok |
| fastmob-polars | predict | 0.00709 | 0.00668 | 324432332.5 | ok |
| humobi | fit | 0.64679 | 0.59769 | 3623762.4 | ok |
| humobi | predict | 0.31695 | 0.31656 | 6842015.9 | ok |

### Tier: n20000 (3,678,290 rows, 17,236 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.61461 | 0.54319 | 6771585.4 | ok |
| fastmob-pandas | predict | 0.02330 | 0.02289 | 160704622.6 | ok |
| fastmob-polars | fit | 0.45626 | 0.40981 | 8975647.5 | ok |
| fastmob-polars | predict | 0.01939 | 0.01934 | 190159843.8 | ok |
| humobi | fit | 1.13270 | 1.10364 | 3332881.6 | ok |
| humobi | predict | 0.55556 | 0.55331 | 6647806.9 | ok |

### Tier: full (4,730,428 rows, 39,058 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.87312 | 0.81638 | 5794375.5 | ok |
| fastmob-pandas | predict | 0.05166 | 0.05148 | 91886262.2 | ok |
| fastmob-polars | fit | 0.62115 | 0.54725 | 8643992.2 | ok |
| fastmob-polars | predict | 0.04376 | 0.04355 | 108610165.6 | ok |
| humobi | fit | 1.45651 | 1.37723 | 3434740.3 | ok |
| humobi | predict | 0.87379 | 0.86546 | 5465774.7 | ok |

## YJMob100K (tiered by row count, up to 100M rows): order=2, by tier

### Tier: yjmob100k (100,000 rows, 74 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.01152 | 0.01053 | 9496370.6 | ok |
| fastmob-pandas | predict | 0.00054 | 0.00051 | 195668263.3 | ok |
| fastmob-polars | fit | 0.00981 | 0.00976 | 10247146.8 | ok |
| fastmob-polars | predict | 0.00047 | 0.00034 | 296093555.0 | ok |
| humobi | fit | 0.03206 | 0.03063 | 3264676.8 | ok |
| humobi | predict | 0.00546 | 0.00545 | 18336421.4 | ok |

### Tier: yjmob1M (1,000,000 rows, 815 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.07320 | 0.05902 | 16942470.6 | ok |
| fastmob-pandas | predict | 0.00132 | 0.00124 | 808180713.2 | ok |
| fastmob-polars | fit | 0.06657 | 0.05411 | 18480760.3 | ok |
| fastmob-polars | predict | 0.00108 | 0.00083 | 1200782848.2 | ok |
| humobi | fit | 0.32222 | 0.30831 | 3243518.4 | ok |
| humobi | predict | 0.05412 | 0.05387 | 18561370.2 | ok |

### Tier: yjmob10M (10,000,000 rows, 8,386 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 0.78359 | 0.65889 | 15176988.8 | ok |
| fastmob-pandas | predict | 0.01421 | 0.01333 | 750231223.4 | ok |
| fastmob-polars | fit | 0.60746 | 0.48118 | 20782133.4 | ok |
| fastmob-polars | predict | 0.01102 | 0.00935 | 1069310361.3 | ok |
| humobi | fit | 3.39983 | 3.12409 | 3200936.6 | ok |
| humobi | predict | 0.55697 | 0.55556 | 18000004.8 | ok |

### Tier: yjmob100M (100,000,000 rows, 88,532 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 7.75092 | 6.54405 | 15281063.8 | ok |
| fastmob-pandas | predict | 0.14658 | 0.14623 | 683848553.1 | ok |
| fastmob-polars | fit | 5.99406 | 4.73452 | 21121452.3 | ok |
| fastmob-polars | predict | 0.12093 | 0.11976 | 834966569.7 | ok |
| humobi | fit | 35.83823 | 33.24398 | 3008063.3 | ok |
| humobi | predict | 5.38480 | 5.36795 | 18629096.2 | ok |

### Tier: yjmobfull (111,535,175 rows, 100,000 users)

| Library | Stage | Avg (s) | Min (s) | Rows/sec (min) | Status |
|---|---|---:|---:|---:|---|
| fastmob-pandas | fit | 8.60623 | 7.29897 | 15280947.2 | ok |
| fastmob-pandas | predict | 0.16266 | 0.16151 | 690592359.0 | ok |
| fastmob-polars | fit | 6.71208 | 5.31559 | 20982655.5 | ok |
| fastmob-polars | predict | 0.13749 | 0.13684 | 815108896.7 | ok |
| humobi | fit | 40.24021 | 37.87996 | 2944437.1 | ok |
| humobi | predict | 6.39183 | 6.38605 | 17465443.9 | ok |

## Secondary sweep: order 1/2/3 at the Brightkite n8000 tier

| Library | Order | Stage | Avg (s) | Min (s) | Status |
|---|---:|---|---:|---:|---|
| fastmob-pandas | 1 | fit | 0.35982 | 0.32776 | ok |
| fastmob-pandas | 1 | predict | 0.00757 | 0.00727 | ok |
| fastmob-polars | 1 | fit | 0.25616 | 0.24832 | ok |
| fastmob-polars | 1 | predict | 0.00641 | 0.00577 | ok |
| humobi | 1 | fit | 0.56628 | 0.54057 | ok |
| humobi | 1 | predict | 0.19950 | 0.19930 | ok |
| fastmob-pandas | 3 | fit | 0.40697 | 0.33652 | ok |
| fastmob-pandas | 3 | predict | 0.00829 | 0.00777 | ok |
| fastmob-polars | 3 | fit | 0.30171 | 0.25044 | ok |
| fastmob-polars | 3 | predict | 0.00769 | 0.00647 | ok |
| humobi | 3 | fit | 0.65410 | 0.62275 | ok |
| humobi | 3 | predict | 0.44212 | 0.44143 | ok |

## Notes

- All times in seconds, from an in-process warmup + N-iteration `time.perf_counter()` loop (see `utils.py:run_timed_stage`) -- there is no subprocess/interpreter-startup overhead to subtract here, unlike `../jump_lengths`.
- `rows_per_second` is `n_rows / minimum_seconds` for both stages, even though `predict` operates on far fewer output rows (one prediction per user) than `fit` consumed as input -- this is deliberately each *stage's* throughput relative to the tier's original input size, so the two stages are comparable to each other on one consistent axis.
- Both scripts filter to users with more than `order` observations before timing (the minimum for a Markov chain of that order to have any transitions), so `n_rows`/`n_users` can be slightly below the tier's raw size -- see `prepare_data.py`/`prepare_yjmob_data.py` and either `compute_*.py`'s own filtering step.
- A `—` rows/sec or blank row means that case was skipped, errored, or not run -- see the `reason`/`status` column (or `results/next_location_benchmark.csv`) for why.
- **Read before trusting absolute numbers:** a RAID array consistency check (`/proc/mdstat`, unrelated to fastmob or this benchmark) was actively competing for disk I/O and CPU on this host while every result here was measured, at times severely -- e.g. plain multi-GB file reads independently stalling past 4 minutes, and a handful of cases (see `status: timeout` rows) not completing within their timeout at all (`fastmob-polars` at the `yjmob100M` tier, intermittently). Absolute seconds should be read as noisy, not precise, under this contention -- but since HuMobi and fastmob were always measured back-to-back under the same contention at a given tier, the *relative* HuMobi-vs-fastmob comparison each row shows remains meaningful.
