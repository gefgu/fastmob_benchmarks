# Contributing

Thanks for helping. This repository is a benchmark protocol and harness; contributions that make a comparison fairer,
more reproducible or broader are welcome, including ones that show fastmob in a worse light. By participating you
agree to the [Code of Conduct](CODE_OF_CONDUCT.md). Read [METHODOLOGY.md](METHODOLOGY.md) before changing anything
that measures.

## Development setup

Linux, `git`, [`uv`](https://docs.astral.sh/uv/), Python >= 3.12, GNU `time`.

```bash
bash scripts/setup_env.sh --dev           # root .venv from uv.lock, plus pytest, ruff, shellcheck
bash scripts/setup_benchmark_env.sh --list    # comparison libraries and their Python versions
bash scripts/setup_benchmark_env.sh --quick   # skmob only
```

Run the checks before opening a pull request:

```bash
.venv/bin/python -m pytest -q -m "not slow" benchmarks tests
.venv/bin/ruff check benchmarks/_common benchmarks/tests
.venv/bin/shellcheck scripts/*.sh
```

The CI workflow (`.github/workflows/`) runs the unit tests and `ruff`; running the commands above locally is a
superset. Do not run benchmarks to validate a change that does not need them; tests use small synthetic inputs
(`tests/synthetic.py`). If you do run benchmarks, follow the scheduling rules in METHODOLOGY.md, section 6: one
fastmob process at a time on the machine.

## Adding a comparison library

1. **Environment.** Add `benchmarks/environments/<lib>.txt`: first line `# python X.Y`, then exact `==` pins of the
   library and its dependencies. `scripts/setup_benchmark_env.sh <lib>` builds `.venvs/<lib>` from it. If the library
   cannot be pinned this way (not on PyPI, native toolchain), document the recipe in a README next to the pin files
   and mark it optional, as `benchmarks/environments/sparkmobility.README.md` does.
2. **Interpreter resolution.** `benchmarks/_common/env.py::resolve_python(lib)` returns `$<LIB>_PYTHON`, else
   `.venvs/<lib>/bin/python`. Add the library to `_LIBRARY_STEMS` there if its environment-variable stem is not
   `lib.upper()`. Never hard-code interpreter paths in a runner.
3. **Runner wiring.** Add the library name to the suite's `LIBRARIES`, and write an adapter that returns
   `(callable, kwargs, input_value)` from the shared raw frame. In `benchmarks/measures/run_table_benchmarks.py` that is
   a `<lib>_callable_for_spec` function registered in `LIBRARY_DISPATCH`, a `<LIB>_MEASURES` set naming the measures it
   supports, and an `if name in <LIB>_MEASURES: libs.append(...)` branch in `comparison_libraries()`. Nothing is
   auto-discovered; all three places must be edited. In `benchmarks/preprocessing/run_table_benchmarks.py`
   availability is derived from the spec table (`BenchmarkSpec`, `comparison_libraries()`): add the field for the new
   library to the spec and fill it only for operations with a real analogue.
4. **Fairness.** The library gets the same file and the same row order as fastmob (METHODOLOGY.md, section 2) and no
   presorted shortcut. Conversion to the library's own data model is part of the timed call only if a user must do it
   per call; otherwise do it before the timer and say so in a comment. Do not pass kwargs that change the result.
5. **Correctness.** The result must produce an `output_digest`; disagreement with fastmob is marked `*` in tables and
   must be understood before reporting a speedup.
6. **Docs and tests.** Add the library to `docs/coverage_matrix.md`, `docs/related-work.md` and
   `THIRD_PARTY_NOTICES.md` (version and licence read from package metadata), and add a unit test that the adapter
   is skipped cleanly when the library is not installed.

Requests for a library you do not intend to implement: use the "New library request" issue form.

## Adding an operation or a suite

Follow the "Adding a benchmark" checklist in METHODOLOGY.md. In short: put the suite under `benchmarks/<suite>/` with a
`run_table_benchmarks.py` built on `benchmarks/_common` (child process per case, `common_measure` for timing and
memory, `common_metadata.child_provenance`, `common_env.resolve_python`, `common_datasets` for paths); write results
to `benchmarks/<suite>/results/<host label>/`; add its data to `scripts/data_manifest.json` (with checksums for
downloads); add a row to `docs/coverage_matrix.md`; add a smoke test that runs one case with one iteration on
synthetic data. A new operation in an existing suite is one entry in that suite's spec table plus the same test.

## Table notes

A table's own note is 1-3 lines: cell format, symbol legend (`n/a`, `>timeout`, `*`), at most one caveat, written as
paper text and without a pointer to any notes file. Anything longer (bugs found, dataset choices, per-library
verification) goes in a companion `<table-name>_notes.md` in the same directory as the table, not referenced from it.
Tables report the mean (`average_seconds`), never the minimum.

## Data and licences

This repository must not contain datasets or files derived from them (including subsamples, shuffled copies,
parquet/CSV fixtures and results that embed records). Add sources to `scripts/data_manifest.json` with URL, sha256
and licence note, and generate derived files locally. Test fixtures are synthetic and generated in code. Do not paste
third-party documentation or API listings into the repository. Contributions are accepted under the MIT licence of
this repository.

## Release checklist

1. Update `date-released` in `CITATION.cff`.
2. Add ORCID and affiliation to `CITATION.cff` and to the creators in `.zenodo.json` (JSON cannot hold comments, so
   this is a manual step).
3. Tag `v1.0.0` (or the new version) and push the tag.
4. Enable the Zenodo-GitHub integration for the repository; the release then archives automatically.
5. Add the resulting DOI to `CITATION.cff` and the README.

## Commits, issues and pull requests

- Small, focused commits with an imperative subject line (for example "Add trackintel adapter for staypoints");
  explain the why in the body when it is not obvious. Do not commit results, logs, data or environments.
- Open an issue first for new libraries, new suites or protocol changes; protocol changes affect every result and need
  a METHODOLOGY.md update in the same pull request.
- Pull requests use the template: tests pass, no data or results added, protocol respected, docs updated. Say plainly
  what you ran and on which hardware, and what you could not validate.
- Security-relevant reports go through [SECURITY.md](SECURITY.md), not public issues.
