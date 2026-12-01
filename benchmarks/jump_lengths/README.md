# jump_lengths

The Python libraries are benchmarked for `jump_lengths` by the `measures` suite
(`python benchmarks/measures/run_table_benchmarks.py --names jump_lengths`, see `docs/coverage_matrix.md`).
The earlier per-library hyperfine sweep (whole process minus a load-only process) was retired because it does not
follow `METHODOLOGY.md`; it is reachable at the git tag `pre-protocol-archive`.

What remains here:

- `prepare_data.py` builds the sorted Brightkite tiers (`brightkite_sorted_{1k,10k,100k,1M,4M}.csv`); it is called by
  `scripts/fetch_data.sh` / `scripts/build_derived_data.py`.
- `movetk_cpp/` is the MoveTK (C++) driver pair and its runner (`run_benchmarks.py`), an optional extra: build with
  `bash scripts/setup_movetk.sh` then `bash benchmarks/jump_lengths/movetk_cpp/build.sh`.
