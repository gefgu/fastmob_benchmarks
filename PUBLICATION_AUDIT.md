# Publication audit

## Reference data

The 15 Parquet files in `benchmarks/generative_models/reference_data/models/`
are byte-for-byte identical to files in fastmob's
`tests/shared/skmob_reference/models/`. The fastmob cache-generation script
`tests/populate_skmob_cache.py` identifies `diary_training.parquet` as derived
from the scikit-mobility GeoLife sample, clustered and reduced to user ID,
time and cluster columns. It is therefore not purely synthetic. Check the
original dataset's redistribution terms and the appropriateness of publishing
derived individual-level records before release. The other files include
model inputs and outputs; their upstream input provenance also needs review.

## API documentation

The generated `API_COVERAGE.md` files extract function signatures and
docstrings from third-party packages. Their authors' copyright and license
terms may apply. `LIBRARIES_SOURCES.md` identifies the upstream projects, but
this repository does not yet contain a complete record of the versions,
licenses, copyright notices, and attribution required for each generated file.
Review those requirements before publication. The MIT license in this
repository applies to project-authored material, not third-party content.
