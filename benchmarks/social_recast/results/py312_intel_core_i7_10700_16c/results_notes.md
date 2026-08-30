# social_recast Core i7-10700 notes

## 100M/full tiers excluded: same reasoning as Ryzen, not re-tested to failure

The default `--rows` sweep is `100_000 1_000_000 10_000_000 100_000_000`
(`full` isn't in scope for this suite). Run here with `--rows 100000 1000000
10000000` explicit, skipping the 100M tier -- same cap Ryzen
(`../py312_amd_ryzen_9_9950x3d_32c/results_notes.md`) applied after it OOM'd
there.

This host has more RAM than Ryzen's 89GB (125GB total / 97GB available at the
time this ran), so the cap was a judgment call rather than a reproduced
failure on this specific machine: Ryzen's OOM was measured as *unbounded*
memory growth (~15GB/20s, no sign of leveling off) from RECAST's per-day
event-graph construction at YJMob100K's density, not a fixed one-time peak.
Extra headroom buys more runway before the same growth pattern exhausts it,
not safety from it -- and this is a shared multi-user machine (other users'
processes were observed running concurrently), where a benchmark OOM risks
taking down more than just this run. The 10M-row tier's edge count here
(2,741,651, exactly matching Ryzen's) confirms the same graph-density scaling
Ryzen's notes describe, so the same order-of-magnitude jump to 100M applies.

**What's in this directory**: only 100k/1M/10M (both backends). Do not try to
"complete" it by re-adding 100M/full without either a much larger-RAM host or
a fix to RECAST's memory scaling at that density.

| size | fastmob-pandas s | fastmob-polars s |
|---|---|---|
| 100k | 0.0293 | 0.0284 |
| 1M | 0.3999 | 0.3961 |
| 10M | 72.6017 | 73.2086 |
