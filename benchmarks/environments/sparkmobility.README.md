# sparkmobility environment

`sparkmobility` is not on PyPI. A release (1.0.0, 1.0.1) exists only on
TestPyPI, and the published benchmark used a GitHub checkout (`main`, commit
`7931197`, Scala JAR v1.0.0) instead, so there is no exact-pin
`sparkmobility.txt` and `scripts/setup_benchmark_env.sh` does not manage it.
Python 3.12, Java 11 and Spark 3.5.x (local mode) are required.

Set `SPARKMOBILITY_PYTHON` to the interpreter of the environment you build.
See `benchmarks/sparkmobility/` for how the suite uses it.

`sparkmobility.frozen.txt` is the package set (python 3.12.12, incl. pyspark 3.5.9) of the
environment used for the published run, kept for reference. It has no `# python`
header on purpose, so `setup_benchmark_env.sh` ignores it, and it does not include
sparkmobility itself.
