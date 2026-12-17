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
bash scripts/reproduce.sh all                        # setup, data, tests, smoke gate, estimate
bash scripts/reproduce.sh all --accept "REASON"      # Wave 1, standalone suites, export, figures
```

Preflight requires available RAM of 20 times the largest campaign input and free disk of 10 times the inputs'
total size; it records the CPU governor without requiring one. Timings from different machines are not
comparable.

## Work

Portability (done on the `portability-items` branch):

1. Resource limits depend on data size and are recorded.
2. The CPU governor is recorded instead of requiring `performance`.
3. The ledger and data lock store relative paths, so a moved checkout resumes. Older ledgers are rewritten.
4. `scripts/reproduce.sh all` runs setup to figures.
5. `scripts/convert_yjmob.py` converts the manual YJMob100K download; its output is verified by checksum. The
   checksum is of the corrected georeferencing (2026-11-28). The converter has not been run on the raw CSV here.
6. `test_social_recast_end_to_end` is fixed.

Still open: the docstring of `yjmob_path()` in `benchmarks/_common/datasets.py` says there is no converter.
Change it with the next change to measurement code, since it is part of the code hash.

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
