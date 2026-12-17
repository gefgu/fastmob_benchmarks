# Journal benchmark plan and handoff

Read this with `CLAUDE.md`, `METHODOLOGY.md` and `docs/coverage_matrix.md`.

## State (2026-12-17)

- Wave 1 (preprocessing and measures, fastmob 0.3.4) is running on the original Xeon Silver 4316 host. Default-thread
  speed and memory are done; the single-thread pass is in progress. Its ledger and checkpoints exist only on that host,
  so do not try to resume that campaign elsewhere.
- That host runs with the `schedutil` governor and a newer kernel than the first units, both accepted as recorded
  overrides. The initial G2 stability gate failed and was waived by the owner.
- `published/` holds an intermediate export, not the final results.

## Setting up another machine

```bash
bash scripts/reproduce.sh setup --all
bash scripts/reproduce.sh data --full
bash scripts/reproduce.sh test
```

`scripts/campaign.py` does not yet run on smaller machines: it requires 200 GB of free RAM and of free disk, and the
`performance` governor. Removing those limits is part of the work below. Timings from different machines are not
comparable.

## Work

Portability (can be done on any machine):

1. Make resource limits depend on data size and record them.
2. Record the CPU governor instead of requiring `performance`; update `METHODOLOGY.md`.
3. Store relative paths in the campaign ledger, so a moved checkout resumes.
4. One command chain from setup to figures, with the standalone suites outside the frozen Wave 1 plan.
5. Add a YJMob100K converter and checksum; the download stays manual.
6. Fix `test_social_recast_end_to_end` (it passes `--h3-resolution`, which the runner does not accept).

Wave 1 (original host):

7. Add a G2-final waiver that records the owner's reason.
8. Investigate a correctness pass that adds verdicts for unverified pairs without remeasuring. Changing
   `benchmarks/correctness` changes the measurement-code hash, so report before doing it.

Other benchmarks (after Wave 1, one fastmob process at a time):

9. Trajectory hierarchy: trackintel vs fastmob 0.3.4 on one CPU.
10. Generative models: every model on 0.3.4; leave out rows that cannot be reproduced.
11. Network: R and OSRM in containers with pinned images.
12. Mobility laws: fastmob 0.4, with the version stated.
13. r5py: five timed runs for both libraries.
14. Motifs and RECAST: rerun under the protocol. Privacy keeps the existing 690-record result.

## Publishing

Commit the exported CSVs, `RESULTS.md` and charts in `published/`. Raw checkpoints, data, environments and logs stay
out of git.
