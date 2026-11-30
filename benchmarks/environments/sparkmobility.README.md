# sparkmobility environment (optional heavy extra)

`sparkmobility` is not on PyPI. A release (1.0.0, 1.0.1) exists only on
TestPyPI, and the published benchmark used a GitHub checkout (`main`, commit
`7931197`, Scala JAR v1.0.0) instead, so there is no exact-pin
`sparkmobility.txt` and `scripts/setup_benchmark_env.sh` does not manage it.
Python 3.12, Java 11 and Spark 3.5.x (local mode) are required.

The suite is optional: without Java 11 or without a sparkmobility interpreter,
`benchmarks/sparkmobility/run_table_benchmarks.py` records every sparkmobility
case as `status: skipped` (reason `Java 11 not found ...` or `sparkmobility
interpreter not found ...`) and still runs the fastmob cases.

## Pinned sources

| Piece | Source | Pin |
| --- | --- | --- |
| Python package | https://github.com/humnetlab/sparkmobility | commit `793119791ccff36162c6375f31e1f310a472d7db` (short `7931197`, "Merge pull request #9 ... feature/cluster-stay-detection") |
| Scala JAR | https://github.com/humnetlab/sparkmobility-scala/releases | tag `v1.0.0`, asset `sparkmobility-1.0.0.jar` |
| pyspark | PyPI | `pyspark==3.5.9` (as in `sparkmobility.frozen.txt`) |

The TestPyPI 1.0.1 wheel has an older layout (no `ClusterStayDetection`), so
use the GitHub commit above. The commit and asset names were checked against
the GitHub API on 2026-11-30; the JAR URL is
`https://github.com/humnetlab/sparkmobility-scala/releases/download/v1.0.0/sparkmobility-1.0.0.jar`.

## Setup recipe

```bash
# Java 11 (e.g. Debian/Ubuntu: apt install openjdk-11-jdk-headless); or point
# SPARKMOBILITY_JAVA_HOME / JAVA_HOME at any JDK 11.
uv venv --python 3.12 .venvs/sparkmobility
uv pip install --python .venvs/sparkmobility/bin/python -r benchmarks/environments/sparkmobility.frozen.txt

git clone https://github.com/humnetlab/sparkmobility .venvs/sparkmobility-src
git -C .venvs/sparkmobility-src checkout 793119791ccff36162c6375f31e1f310a472d7db
# put the checkout on the venv's path (no native build; see "Not covered")
SITE=$(.venvs/sparkmobility/bin/python -c "import sysconfig; print(sysconfig.get_paths()['purelib'])")
echo "$PWD/.venvs/sparkmobility-src" > "$SITE/sparkmobility_src.pth"
# fetch the JAR by hand: the package's own download step failed (connection reset) in the published run
curl -fL -o .venvs/sparkmobility-src/sparkmobility/lib/sparkmobility-1.0.0.jar \
  --create-dirs https://github.com/humnetlab/sparkmobility-scala/releases/download/v1.0.0/sparkmobility-1.0.0.jar
```

`.venvs/` is git-ignored. The Python interpreter is found as
`$SPARKMOBILITY_PYTHON`, else `.venvs/sparkmobility/bin/python`. Java is found
as `$SPARKMOBILITY_JAVA_HOME` (trusted as given), then `$JAVA_HOME`,
`/usr/lib/jvm/*java-11*`, then a `java` on `PATH`; these last three are accepted only
when they report version 11.

`sparkmobility.frozen.txt` is the package set (python 3.12.12, incl. pyspark 3.5.9) of the
environment used for the published run, kept for reference. It has no `# python`
header on purpose, so `setup_benchmark_env.sh` ignores it, and it does not include
sparkmobility itself.

## Running

```bash
scripts/fetch_data.sh --full                          # GeoLife CSVs (sorted + unsorted)
.venv/bin/python benchmarks/sparkmobility/prepare_geolife.py   # writes only the parquet + meta files
benchmarks/sparkmobility/run_all.sh --size -1 --iterations 3 --orders raw sorted
```

Staged intermediates go to `$SPARKMOBILITY_STAGE_DIR`, default
`<data dir>/.sparkmobility_stage`. Spark defaults to 40 cores / 128 GB
(`--spark-cores`, `--spark-memory-gb`); lower them on smaller hosts.

## Not covered

The CMake native build of sparkmobility (TimeGeo) failed in the published run
(no Arrow/Parquet/H3 C++ libraries), so that case is recorded as `skipped`.
The setup above has not been re-executed end to end by the repo cleanup.
