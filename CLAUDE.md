# fastmob_benchmarks — project conventions

## Table notes: keep them journal-short

This repo's benchmark tables are meant to slot directly into a Computers,
Environment and Urban Systems-style paper. A table note in that context is
1–3 lines: cell format, symbol legend, maybe a one-line caveat. It is not a
debugging log.

When a benchmark table's footnote/note would otherwise grow into a multi-
paragraph account of methodology, bugs found and fixed, dataset-choice
reasoning, or per-library API verification — move that content out:

- The `.tex` (or `.md`) table itself keeps only a short, paper-ready note
  (cell format, `n/a`/`timeout`/placeholder legend, maybe one caveat) —
  nothing that wouldn't belong in the actual submitted paper. **No pointer
  line to the notes file** — the table goes straight into the paper as-is,
  and a citation to an internal `_notes.md` has no place there.
- Everything else goes in a companion `<table-name>_notes.md` file in the
  **same directory** as the table, un-referenced from the table itself. The
  user knows it's there; it exists for continuity across sessions, not as
  something the paper points to.

This keeps the table copy-pasteable straight into a paper draft while still
preserving the full investigative trail (what was tried, what broke, what
was fixed, what's still open) for whoever picks the work back up — including
future Claude sessions in this repo.

See `benchmarks/preprocessing/results/py313_intel_xeon_silver_4316_40c/tables/`
(`preprocessing_placeholder.tex` + `preprocessing_placeholder_notes.md`) as
the reference example of this split.

## Report average time, not minimum

Benchmark tables in this repo report **average time** (`average_seconds` in
the harness's checkpoint JSONs, or hyperfine's mean), not minimum. Memory is
unaffected by this — it's a single peak-RSS reading per case regardless of
iteration count, not a min/avg choice.

Minimum-of-N is the common convention for microbenchmarks (it isolates the
best case from system noise), but it understates real-world variance and
isn't what a reader expects from a comparison table meant for a paper —
average is the more honest, standard figure there. When re-generating a
table from checkpoint data, pull `average_seconds`; when using `hyperfine`,
its default reported figure is already the mean, so no change is needed for
MoveTK-style measurements.

## Never run more than one fastmob benchmark process at a time, system-wide

fastmob timing measurements are sensitive to CPU contention in a way skmob's
aren't: fastmob operations are fast (sub-second to low-seconds), so a few
hundred ms of contention noise is proportionally large, and fastmob's polars
backend uses internal multi-threading by default (a single "sequential"
polars call can spin up threads across most of the machine's cores) — two
polars fastmob processes running at once will contend with each other and
skew both processes' timings, understating fastmob's true speed.

Concretely: when launching benchmark suites as separate background jobs
(e.g. preprocessing + measures + models all benchmarking Xeon at once),
it is **not enough** for each suite's own fastmob pass to be internally
sequential (one case at a time within that job) — if you background three
such jobs simultaneously, you get three fastmob processes racing each
other cross-job, which is exactly the same problem. fastmob work across
*every* suite must be one single global sequential queue: finish
preprocessing's fastmob pass, then measures', then models', before any of
them touches fastmob again. Only after that global queue is fully drained
should the skmob phase start — skmob is single-threaded per process, so
running many skmob cases concurrently (even across suites) is fine and is
in fact the efficient thing to do, since skmob is almost always the slow
side of any fastmob-vs-skmob comparison in this repo.

This actually happened in this repo (2026-08-14 GeoLife full-scale rerun):
five jobs were launched as independent background processes assuming
"sequential within a job" was sufficient, and it silently was not —
preprocessing's, measures', and models' fastmob passes ended up running
concurrently with each other (and with a dozen-plus concurrent skmob
processes) for a while before being caught and fixed. Structure any
future multi-suite background benchmark run as: one blocking sequential
driver for all fastmob work across every suite, only then a concurrent
skmob phase — never independent per-suite "sequential" background jobs
launched all at once.

## "Indexed" vs "Presorted" must vary the actual data order, not just a flag

Every dataset committed to this repo (`data/*_sorted_*.csv`, `data/geolife_sorted_full.csv`,
etc.) is stored pre-sorted by `(user, time)`. Early versions of the
preprocessing and measures harnesses modeled "Indexed" vs "Presorted" as
nothing more than whether fastmob's `presorted`/`is_sorted` kwarg was passed
— the on-disk data was identical (sorted) either way, and comparison
libraries (skmob etc.) never got the kwarg at all, so their checkpoint was
treated as "order-invariant."

That is not a fair comparison and was caught by inspection (2026-08-16): a
`presorted=True` fast path measured against already-sorted data only proves
the fast path is not slower than the slow path on its best-case input — it
says nothing about the (larger, and arguably more realistic) case where the
caller's data genuinely isn't grouped by user, which "Indexed" mode exists
to handle. Worse, skmob turned out to be **far more sensitive to input order
than fastmob** (a 50k-row spot check of `jump_lengths` showed skmob ~20x
slower on shuffled input than on sorted input, vs fastmob's ~2x); reusing
skmob's sorted-data checkpoint as the "Indexed" skmob baseline silently
handed skmob its best case in exactly the comparison meant to show its worst
case.

The fix, applied first in `benchmarks/measures/run_table_benchmarks.py`
(`--order {raw,sorted}` on `Case`, threaded through the child subprocess and
into checkpoint filenames) and due for the same treatment in
`benchmarks/preprocessing/run_table_benchmarks.py`'s existing (currently
data-invariant) `--order` flag:

- **Indexed** = load a genuinely unsorted file (rows shuffled, not grouped by
  user — e.g. `data/brightkite_unsorted_4M.csv`, built once via
  `df.sample(frac=1.0, random_state=42)`) and do **not** pass the
  presorted/is_sorted kwarg, for **every** library being compared, not just
  fastmob.
- **Presorted** = load the genuinely pre-sorted file and pass
  `presorted=True`/`is_sorted=True` to fastmob ops whose signature supports
  it; comparison libraries get the sorted file too (this is where their
  existing sorted-data checkpoints remain valid and don't need rerunning).

Any future "Indexed vs Presorted" table or comparison in this repo must
follow this same shape: two genuinely different on-disk row orderings, used
consistently across every library in the comparison — never a flag toggled
against a single already-sorted file.
