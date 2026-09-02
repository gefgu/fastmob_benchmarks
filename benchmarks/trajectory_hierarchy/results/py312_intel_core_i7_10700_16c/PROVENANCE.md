# trajectory_hierarchy: i7-10700 provenance confirmation

`REMAINING_BENCHMARKS_PLAN.md`'s "Known traps" section flagged this suite's
`results/raw/*.json` as host-unknown, since the harness has no
`cpu_model`/host field in its JSON output and writes to a flat, gitignored
`results/raw/` regardless of which machine runs it -- with the additional
worry that the i7 campaign script's step might not have actually executed
(citing `2026-07-28` timestamps as evidence it didn't).

**Confirmed: this run is genuine i7-10700 data**, not stale/unlabeled data
from another host. `results/raw/*.json` file mtimes are 2026-08-27
21:39:37 -> 22:18:02, matching -- to the second -- the timestamps in this
session's own `scripts/campaign_logs_i7/1_trajectory_hierarchy_sweep.log`
(section header `2026-08-27T21:37:31-03:00`, `trackintel_n5.json` written at
21:39:37, etc.), produced by `run_i7_campaign.sh` running directly on this
machine. The `2026-07-28` timestamps the plan cites must have been from
*before* that campaign ran; the current `results/raw/` contents postdate and
supersede them. The committed `trajectory_hierarchy_benchmark.csv`/`.md` were
regenerated from this same data immediately after (same session), so they
were already correct -- this directory is a labeled copy of both, not a
rerun, taken so a future Xeon/Ryzen run of this suite (which writes to the
same unlabeled `results/raw/` path) can't silently overwrite this host's
numbers with no way to tell they'd been lost.

`compute_fastmob.py`/`compute_trackintel.py` both already accept
`--output-dir` (default `results/raw`), so a future run on another host can
be pointed at its own `results/<host>/raw/` directly instead of relying on
someone remembering to copy files afterward -- worth adopting when Xeon/Ryzen
run this suite, rather than repeating this manual snapshot step each time.
