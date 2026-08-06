# next_location cross-library benchmark: HuMobi vs. fastmob (nightly)

Speed comparison of individual next-location prediction between HuMobi's
`predictors.markov.MarkovChain` and fastmob's new
`fastmob.models.NextLocationPredictor` — an order-*k* (+backoff) Markov chain
fit over each user's own location-id *sequence*, used to predict that
specific user's next location. fastmob's own
[`fastmob/models/next_location.py`](../../../fastmob/fastmob/models/next_location.py)
module docstring names `MarkovChain` (`.move`/`.move_from_build`) as the
HuMobi implementation it was ported from — see also
[`../../FASTMOB_API_COMPARISION.md`](../../FASTMOB_API_COMPARISION.md)'s
"Individual next-location prediction models" section, which flagged this as
a capability area fastmob didn't cover until now. This benchmark fills that
gap, the same way [`../trajectory_hierarchy`](../trajectory_hierarchy) filled
the trackintel-hierarchy gap.

## Why user-count tiering, not row-count slicing

Every fastmob function is *per-user* here (a Markov chain fit over one
user's own sequence), so — mirroring
[`../trajectory_hierarchy/prepare_data.py`](../trajectory_hierarchy/prepare_data.py)'s
same reasoning — a `.head(n)` row slice of the (user, check-in_time)-sorted
frame doesn't give a realistic population at small sizes. Confirmed live:
Brightkite's per-user check-in counts are extremely skewed (median 27, max
2,100 across 51,406 users), so
[`../jump_lengths`](../jump_lengths)'s smallest row-count tier
(`.head(1_000)`) turned out to cover **exactly one user** — not a
population-scale test for a per-user model at all.
[`prepare_data.py`](prepare_data.py) instead tiers by cumulative **complete
user count**: 500 / 2,000 / 8,000 / 20,000 / 51,406 (full) users, giving row
counts of roughly 257k / 754k / 2.17M / 3.68M / 4.75M — every tier a real,
growing population instead.

## Two dataset families (added to reach 100M rows)

Brightkite's entire dataset is only ~4.75M rows — there's no way to reach
the 100M-row scale [`../social_recast`](../social_recast)/
[`../mobility_laws`](../mobility_laws) already use without a bigger source.
[`prepare_yjmob_data.py`](prepare_yjmob_data.py) slices YJMob100K instead, at
the same `.head(n)` row-count ladder those two benchmarks use (100k / 1M /
10M / 100M / full ≈ 111.5M), with the same H3-tessellation location-id
assignment (`fastmob.preprocessing.latlng_to_h3`, resolution 9) they already
establish as this repo's YJMob convention. Plain `.head(n)` row slicing is
fine here (unlike Brightkite, above): YJMob100K's 100,000 users each have a
full, roughly *even* 75-day trace (~1,115 rows/user on average, not
Brightkite's 1-to-2,100-row skew), so even the smallest 100k-row tier still
covers on the order of ~74 real, mostly-complete users rather than
Brightkite's single-user degenerate case.

**The two families are never mixed into one size/row axis** — `analyze_results.py`
reports them as clearly separate sections/tables throughout, and this
mattered for more than presentation: see "Findings" below, where the two
datasets' *results actually diverge* (fastmob's fit() advantage shows
cleanly on YJMob but not on Brightkite), which a combined axis would have
obscured or made to look like noise.

## Data

Brightkite: reuses the already-downloaded check-in dataset at
`../../data/raw/loc-brightkite_totalCheckins.txt.gz` (see
[`../jump_lengths/prepare_data.py`](../jump_lengths/prepare_data.py), which
first copied it locally). Brightkite's native `location_id` column (a
32-character hex string) means no H3 tessellation step is needed here.

YJMob100K: reuses `../../data/raw/yjmob_wgs84_simple.parquet` (see
[`../../README.md`](../../README.md)). `location_id` is H3-assigned
(resolution 9), which lands as an integer H3 cell id, not a string — this
difference from Brightkite's string ids turns out to matter for fastmob's
own performance; see "Findings" below.

## Population-scale call pattern

fastmob's `NextLocationPredictor.fit()` fits **one order-*k* Markov model per
user in a single parallel Rust call across the whole population**
(`fastmob-core/src/models/next_location.rs::markov_fit_indexed`, rayon
`par_iter` over users). HuMobi has no equivalent population-level API — the
closest real entry point is `predictors.wrapper.markov_wrapper`'s own
per-user training loop (`for uid, train_values in
train_frame.groupby(level=0): predictions_dic[uid] =
MarkovChain(list(train_values.values), state_size)`), which
[`compute_humobi.py`](compute_humobi.py) reuses verbatim as its "fit" stage
rather than calling `markov_wrapper()` itself (a different, evaluation-shaped
job — see below). Each user's `MarkovChain` there is built **sequentially in
pure Python**. This asymmetry — one parallel Rust call vs. a sequential
Python loop — is the real, expected shape of the comparison, not a benchmark
artifact.

Both `compute_fastmob.py` and `compute_humobi.py` filter to users with more
than `order` observations (the minimum for a Markov chain of that order to
have any transitions at all) before timing, so the two libraries always
compare the identical population.

| Stage | fastmob | HuMobi |
|---|---|---|
| fit | `NextLocationPredictor(order, backoff=True).fit(df, ...)` — one parallel call, all users | `{uid: MarkovChain(seq, order) for uid, seq in sequences.items()}` — sequential Python loop, one object per user |
| predict | `model.predict(top_k=1)` — one batched call, all users | `{uid: model.move_from_build(horizon=order + 1, update=False) for uid, model in models.items()}` — one Python call per user |

`markov_wrapper()` itself was deliberately **not** used as the fit+predict
entry point: it additionally does a train/test split and an *online*
evaluation walk (feeding true held-out values back in as context at each
step) — a different, evaluation-shaped job from `fit()`+`predict()`'s
"predict the single next step from the training history's own tail," which
is what fastmob's `NextLocationPredictor.predict()` docstring specifies and
what this benchmark times.

## A real behavioral difference: deterministic vs. stochastic prediction

fastmob's `predict()` is a **deterministic** top-1-by-count argmax
(`next_location.rs::predict_one` sorts candidates by descending observed
count). HuMobi's `.move()` (called internally by `.move_from_build()`) is a
**stochastic** draw — `np.random.choice(list(transit.keys()),
p=list(transit.values()))` — weighted by normalized transition frequency.
**Do not expect the two libraries' predicted locations to agree row-for-row
even when their underlying transition counts are identical** — this is a
genuine API-semantics difference, not a benchmark bug. Both fall back to
progressively lower orders (down to order 0, the most-frequent-location
baseline — HuMobi's `TopLoc`, "for free" in fastmob's own order-0 table) on
an unseen context, when backoff is enabled (the default for both, and the
setting used throughout this benchmark).

## A discovered HuMobi-side quirk at order 0

`MarkovChain.move_from_build` slices `self.sequence[-self.state_size:]` to
seed prediction. In Python, `x[-0:]` means the **whole list**, not an empty
one, since `-0 == 0`. At `state_size=0` this silently hands `.move()` the
entire training sequence as "context" instead of the empty context order-0
prediction is supposed to use. Order 0 is deliberately **not** exercised in
this benchmark's sweep for that reason — this is a real HuMobi-side quirk
worth documenting, not something to route around in the benchmark scripts.

## Findings

### `predict()` is dramatically faster on fastmob at every scale tested

At the largest tier of each dataset (minimum-of-3 timings): YJMob full
(111.5M rows, 100,000 users) — 1.13s fastmob-pandas vs. 15.01s HuMobi,
**13.3x**; Brightkite full (4.73M rows, 39,058 users) — 0.35s vs. 2.35s,
**6.7x**. This is the one population-batched Rust call
(`markov_predict_batch`) doing real work at scale, against HuMobi's per-user
Python `.move_from_build()` calls (each of which can trigger an
O(order × sequence-length) pure-Python rescan on a cache-miss context — see
`next_location.rs`'s docstring and `predictors/markov.py`'s `build_single`).

### `fit()`: found and fixed a real bottleneck, then found and fixed a real regression in the fix

`fit()` originally showed **no** advantage — fastmob was ~1.3x *slower* than
HuMobi at the Brightkite full tier, despite fitting every user's model in one
parallel Rust call. Profiling traced this to `NextLocationPredictor.fit()`
unconditionally building `self._sequences`, a plain Python
`dict[uid, list[int]]`, via one `pyarrow.compute.take(...).to_pylist()` call
**per user** — needed only by `evaluate()` (to walk each user's full history),
but paid on every `fit()` call regardless. At the Brightkite full tier this
step alone cost 2.72s of `fit()`'s 3.69s total, dwarfing the actual parallel
Rust fit (0.55s).

**Fix, round 1:** made `self._sequences` lazy (built only if `evaluate()` is
actually called), and rewrote `predict_proba()`'s context-building to extract
just each user's short trailing context via a vectorized `numpy`/`pyarrow`
batch operation instead of a per-user Python loop over the (now-gone) full
sequence dict.

**That introduced a real regression, caught by re-measuring rather than
assuming success:** Brightkite full-tier `predict()` went from 0.116s
*before* any change to ~0.35s after round 1 — slower, not faster. Profiling
this in turn found the cause: the new `_batched_tail_contexts()` helper
called `indices.to_numpy(zero_copy_only=False)` on the **entire** `indices`
array (length = total row count) on every `predict()` call, when only
`n_users × order` values from it were ever needed. (In isolation this
specific call turned out to be near-free — PyArrow's `to_numpy()` is
zero-copy for a null-free uint64 array — so it was not, in the end, the
dominant cost of the *regression*; the real remaining `predict()` cost is
the sequential Rust `predict_batch` loop itself, ~0.24s at this tier,
present before and after both fit() changes. But materializing an
`O(total_rows)`-sized array on every `predict()` call was exactly the kind
of eager-materialization bug this whole optimization exists to avoid, worth
fixing on principle regardless of its measured share of the regression.)

**Fix, round 2:** replaced the `.to_numpy()` + fancy-indexing gather with
`pyarrow.compute.take(indices, flat_positions)` — an Arrow-native gather
that only ever touches the small requested context, never materializing the
full-length array. Verified with a direct in-process profile (not just a
noisy wall-clock rerun): `_batched_tail_contexts()` alone costs ~0.002s at
the Brightkite full tier, confirming the context-extraction path itself is
no longer a meaningful cost on either side of the fix.

### The two datasets tell genuinely different `fit()` stories — and that's real, not noise

After both fixes, **fastmob's `fit()` is ~2.1x faster than HuMobi's on
YJMob100K** (39.68s vs. 83.80s at the full ~111.5M-row tier) but **still
~1.3x *slower* on Brightkite** (3.74s vs. 2.86s at the full ~4.73M-row tier)
— consistent across every tier of each dataset, not a one-off. The
structural difference: YJMob's `location_id` is an **integer** H3 cell id;
Brightkite's is a **32-character hex string**. Profiling the Arrow
factorization step alone (`fastmob.utils._common._factorize_arrow_values`,
which every `fit()` call pays regardless of the two rounds of fixes above)
confirms this: **0.388 µs/row** for Brightkite's string ids vs.
**0.239 µs/row** for YJMob's integer ids — string hashing is measurably more
expensive than integer hashing in Arrow's factorizer, and this cost is
`O(total_rows)`, so it scales with the dataset regardless of population
skew. With the dominant per-user Python bottleneck gone, this now-exposed,
dataset-dependent factorization cost is the next real lever if Brightkite-like
(string-keyed) inputs are a priority — orthogonal to everything fixed above,
and intentionally left as a documented finding rather than a third round of
changes, to avoid scope-creeping this benchmark into an open-ended fastmob
optimization project.

### A note on measurement conditions

Every number in `results/` was measured while a RAID array consistency check
(`/proc/mdstat`, unrelated to fastmob/HuMobi/this benchmark) was actively
competing for disk I/O and CPU on this host — see `results/next_location_benchmark.md`'s
Notes section. Absolute seconds should be read as noisy under that
contention (a handful of cases even timed out outright, see the `status`
column); the relative HuMobi-vs-fastmob comparison at each tier remains
meaningful since both were always measured back-to-back under the same
contention.

## Timing method

In-process timed loop (`utils.py:run_timed_stage` — 1 warmup call + N
iterations, `time.perf_counter()`), mirroring
[`../trajectory_hierarchy`](../trajectory_hierarchy)'s per-stage design
(**not** `../jump_lengths`'s hyperfine-subprocess design) — `fit` and
`predict` are two real, separately-timed stages on both sides, and each
stage's own output object is reused across iterations rather than rebuilt
from scratch, since neither stage mutates its input in place.

## fastmob build

Run against `/mnt/raid5/gustavo/fastmob` on the `nightly` branch using its
own existing `.venv`, rebuilt once via `env -u CONDA_PREFIX uv run --no-sync
maturin develop --release` at the start of this benchmark's development (the
pre-existing `.venv`'s compiled extension predated `NextLocationModels`). The
two rounds of `fit()`/`predict()` fixes in "Findings" above were both pure
Python changes to `fastmob/models/next_location.py` — no Rust touched, no
further rebuild needed. Both `pandas` and `polars` backends are swept
(`--backend` on `compute_fastmob.py`), matching fastmob's own convention.

## Running it

```bash
# One-time setup (untimed)
movingpandas/.venv/bin/python benchmarks/next_location/prepare_data.py
/mnt/raid5/gustavo/fastmob/.venv/bin/python benchmarks/next_location/prepare_yjmob_data.py

# Sanity check before spending the full sweep's time budget
cd benchmarks/next_location && ./smoke_test.sh

# The real sweep (Brightkite + YJMob100K tiers, plus the secondary order sweep)
./run_suite.sh > run_suite.log 2>&1 &

# Collect + report
python3 benchmarks/next_location/analyze_results.py
```

## Results

[`results/next_location_benchmark.csv`](results/next_location_benchmark.csv) /
[`results/next_location_benchmark.md`](results/next_location_benchmark.md) /
[`results/next_location_benchmark.tex`](results/next_location_benchmark.tex) —
generated by `analyze_results.py` from `results/raw/*.json` (gitignored),
clearly separated by dataset family (see "Two dataset families" above). The
primary sweep is order=2 (HuMobi's own `markov_wrapper` default) across all
tiers of both datasets; a secondary sweep covers order 1/2/3 at the
Brightkite n8000 tier only.
