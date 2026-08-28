# social_recast Ryzen 9 9950X3D notes

## 100M/full tiers excluded: real OOM, not a script bug

The default `--rows` sweep is `100_000 1_000_000 10_000_000 100_000_000` (`full`
isn't in scope for this suite). The first full-campaign run on this 89GB-RAM
host used the script's plain defaults and silently died partway through the
100M-row pandas case: the log just stops after the "Benchmarking ...
rows=100M, backend=pandas..." line, with no exception, no partial output, and
no `social_recast_benchmark.json` written at all (the script only calls
`write_json` once at the very end, after every row/backend combination
finishes -- a crash on any one case loses the whole run's results, including
the already-computed 100k/1M/10M numbers).

Reproduced deliberately with `--rows 100000000 --backend pandas --iterations 1`
while polling `free -h` every 20s: resident memory climbed at a steady
~15GB/20s (31GiB -> 60GiB used) with no sign of leveling off before the check
was killed at the 3-minute mark. This matches the suite's own documented
caution (`run_recast_benchmark.py`'s module docstring, "Scaling caution"
section): YJMob100K's day-level co-presence structure is extremely dense, and
RECAST's per-day event-graph construction scales badly with population size.
10M rows already produced 2,741,651 edges (vs. 162 at 100k, 26,551 at 1M) --
100M rows would plausibly need a graph an order of magnitude denser still,
well past what 89GB + 8GB swap can hold.

**What's in this directory**: only 100k/1M/10M (both backends), from a rerun
with `--rows 100000 1000000 10000000` explicit. This is a real, intentional
scope reduction for this host, not a missing/forgotten tier -- do not try to
"complete" it by re-adding 100M/full without either a much larger-RAM host or
a fix to RECAST's memory scaling at that density.

| size | fastmob-pandas s | fastmob-polars s |
|---|---|---|
| 100k | 0.0403 | 0.0396 |
| 1M | 0.3917 | 0.3763 |
| 10M | 50.7152 | 50.4040 |
