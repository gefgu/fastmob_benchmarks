# fastmob_benchmarks

Benchmark protocol and harness for comparing [fastmob](https://github.com/Fastkit-Mobility/fastmob), a Rust-backed
mobility-analysis library installed from PyPI, with other open-source movement-data libraries:
scikit-mobility, MovingPandas, PTRAIL, HuMobi, trackintel, TransBigData, Tracktable, PyMove and, as optional extras,
MoveTK (C++), SparkMobility and stplanr/OSRM. It is written for researchers and engineers who need to know how
mobility libraries compare in runtime and peak memory on the same operations and the same data, and who want to
re-run the comparison on their own hardware.

fastmob is developed by the same author. This repository therefore publishes the full protocol
([METHODOLOGY.md](METHODOLOGY.md)), pins every Python library version (see "Reproducibility" below), and ships the code instead of numbers, so that a
third party can check or replace any result. It is not an independent evaluation, and it is not a general survey of
mobility software (see [docs/related-work.md](docs/related-work.md) for the libraries considered).

## Statement of need

Mobility libraries expose overlapping operations (jump lengths, radius of gyration, stay detection, simplification,
OD matrices, ...) but differ in data model, parallelism and memory behaviour, so published speed claims are rarely
comparable. The usual pitfalls are timing a function on already-sorted input for one library and shuffled input for
another, mixing import and load time into the measurement, reporting a minimum, or reading memory from a tool that
does not see native allocators. This repository fixes one protocol for all of them (except where METHODOLOGY.md lists a deviation): a fresh child process per case,
untimed warm-up, mean of N timed iterations on fresh input copies, peak resident memory from a separate pass using
the kernel high-water mark, genuinely different on-disk row order for "Indexed" versus "Presorted", output digests to
catch disagreeing results, and full provenance in every result file.

## Status (read this first)

- Raw result directories are git-ignored and created by the runners. The published, human-readable form is `published/`
  (tidy CSVs, `RESULTS.md`, SVG charts; see below). Earlier, pre-protocol results are kept only at the git tag
  `pre-protocol-archive` (they used a different method and must not be mixed with new runs).
- **A first campaign is published** in `published/py312_intel_xeon_silver_4316_40c/`: fastmob 0.3.4, one host (Intel Xeon
  Silver 4316), the measures and pre-processing suites. Speed-ups count only comparisons that passed the correctness check
  (V0); the others are listed but flagged. Other suites (privacy, generative models, motifs, mobility laws, network
  including `benchmarks/network/run_r5py.py`, next-location) and other CPUs have no published campaign yet, so the repository
  makes no claim for them from this harness.
- G0 records the runtime estimate for the definitive campaign. The exploratory `scripts/reproduce.sh quick`
  path exercises a small subset of the harness.
- Optional extras (MoveTK, SparkMobility, network/OSRM, stplanr, YJMob-based suites, radius of gyration at 30 GB) are
  **not exercised by CI** and were not re-validated end to end after the cleanup.
- Timings depend on hardware, CPU governor and system load; compare only results from the same host.

## What is in the repository

| Path | Contents |
|---|---|
| `METHODOLOGY.md` | The measurement protocol every suite follows |
| `benchmarks/` | One directory per suite plus shared code in `benchmarks/_common/`; index in [benchmarks/README.md](benchmarks/README.md) |
| `benchmarks/environments/` | Exact package pins (`<library>.txt`) for each comparison library, plus the Spark recipe |
| `scripts/` | Setup, data download/derivation, campaign driver, `reproduce.sh` entry point; `data_manifest.json` lists every source with its sha256 |
| `movetk/` | Build recipe for the optional MoveTK C++ baseline |
| `tests/`, `benchmarks/tests/` | Synthetic tests with stubbed measurements |
| `docs/` | [coverage_matrix.md](docs/coverage_matrix.md), [plots.md](docs/plots.md), [related-work.md](docs/related-work.md) |
| `licenses/` | Upstream licence text for MoveTK; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |

## Quick start

Linux only (the memory protocol reads `/proc/self/clear_refs` and `VmHWM`).

Prerequisites: `git`, [`uv`](https://docs.astral.sh/uv/), Python >= 3.12, GNU `time` (`/usr/bin/time`), `curl`,
`sha256sum`. Disk: the quick data tier downloads about 60 MB (Brightkite); the full tier adds a 313 MB GeoLife
archive and derives CSVs from about 25 million rows (the sorted GeoLife CSV alone is about 1.9 GB; the full derived
set is of the order of 10 GB, an estimate, not measured). Building the full tier needs about 6 GB of RAM
(`scripts/fetch_data.sh --help`).

```bash
git clone https://github.com/Fastkit-Mobility/fastmob_benchmarks.git && cd fastmob_benchmarks

bash scripts/reproduce.sh setup [--all]          # root .venv from uv.lock; --all: also the comparison environments
bash scripts/reproduce.sh data [--quick|--full]  # download + checksum-verify + derive inputs (default: quick)
bash scripts/reproduce.sh quick [--synthetic] [--out DIR]   # smoke path, writes under results/quick/
bash scripts/reproduce.sh all [--accept REASON]  # setup to figures; stops for approval without --accept
bash scripts/reproduce.sh tables [suites...]     # legacy standalone suite wrapper
bash scripts/reproduce.sh export results         # campaign checkpoints and verdicts to published/
bash scripts/reproduce.sh figures                # plots from the result directories
bash scripts/reproduce.sh test                   # unit tests, no benchmark runs
```

The definitive Wave 1 run is controlled by [the final run plan](docs/run_plan.md) and
`benchmarks/campaign_plan.json`. The same host-wide lock applies to the campaign and standalone runners.
The driver keeps G0 in `results_smoke/` and writes Wave 1 checkpoints and state under `results/`.

```bash
.venv/bin/python scripts/campaign.py preflight
.venv/bin/python scripts/campaign.py smoke
.venv/bin/python scripts/campaign.py status --smoke
.venv/bin/python scripts/campaign.py estimate
```

After the owner has reviewed the per-stage G0 estimate, record the approval and run Wave 1. The driver
checks V0, G1 and G2 at their required boundaries. Resume an interruption with the same `run` command.

```bash
.venv/bin/python scripts/campaign.py estimate --accept "owner approval reference"
.venv/bin/python scripts/campaign.py run
.venv/bin/python scripts/campaign.py status
```

Preflight checks all comparison environments, the full data manifest and the host policy. It
materializes and locks the ladder after these checks pass. Data can be placed elsewhere using
`FASTMOB_BENCH_DATA`. Legacy standalone suite results live under `benchmarks/<suite>/results/`.

## Adding a library or an operation

A comparison library needs a pin file in `benchmarks/environments/`, an adapter in the suite runner and an entry in
the suite's spec table; a new operation needs a spec entry and a digest-comparable output. The checklists are in
[CONTRIBUTING.md](CONTRIBUTING.md) and [METHODOLOGY.md](METHODOLOGY.md) ("Adding a benchmark").

## Optional extras

All are **optional and not exercised by CI**. A missing toolchain makes the runner record a skip or a per-case
failure instead of aborting.

| Extra | What it needs | Where to start |
|---|---|---|
| MoveTK (C++ baselines: outliers, simplify, preprocessing, jump lengths) | conda-forge toolchain or system C++17, CMake, Boost, GSL, GeographicLib | `scripts/setup_movetk.sh --help`, [movetk/README.md](movetk/README.md) |
| SparkMobility vs fastmob on GeoLife | Java 11, pinned GitHub checkout, Scala JAR | [benchmarks/environments/sparkmobility.README.md](benchmarks/environments/sparkmobility.README.md) |
| Network routing (OSRM, stplanr) | Docker, R, OSM extracts you cut yourself | [benchmarks/network/README.md](benchmarks/network/README.md) |
| YJMob100K suites (motifs, mobility_laws, social_recast, stvd_emd) | manual download and manual conversion of the dataset | `scripts/data_manifest.json` (entry `yjmob100k`) |
| Radius of gyration at about 30 GB (fastmob vs PySpark) | about 30 GB disk, Java, PySpark | [benchmarks/radius_of_gyration_30gb/README.md](benchmarks/radius_of_gyration_30gb/README.md) |

## Reproducibility: what is pinned and what is not

Pinned: fastmob (`fastmob==0.3.4`) and the root environment through `uv.lock`; each comparison library through an
exact `==` pin file in `benchmarks/environments/`; every downloaded dataset through the sha256 in
`scripts/data_manifest.json` (the GeoLife hash was computed by the repository author, see the manifest); the MoveTK
commit and Miniforge release in `scripts/setup_movetk.sh`; the Overture Maps release in the network runner. Each
Wave 1 checkpoint records the environment ID, measurement-code hash, data-file hash, rung, order,
threads, and measurement settings. The ledger stores the data lock, frozen plan SHA and host facts.

Not pinned or not controlled: the Docker image `osrm/osrm-backend` (`latest`), conda-forge packages for the MoveTK
and R environments (resolved at build time), the OSM extract you supply, the system Java and compilers, the kernel
and the hardware. Absolute timings are hardware-dependent; only same-host comparisons are meaningful.

## Licence and third-party material

Project-authored code and text are under the [MIT License](LICENSE). Compared libraries are installed from their
package indexes and are not redistributed. **No dataset, and no file derived from a dataset, is committed**: each
user downloads the data under its own terms (GeoLife, Brightkite, YJMob100K, OpenStreetMap, Overture Maps). Details
are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Citation

See [CITATION.cff](CITATION.cff) (GitHub's "Cite this repository" reads it). Please also cite fastmob and the
libraries and datasets you use. Community files: [CONTRIBUTING.md](CONTRIBUTING.md),
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md).
