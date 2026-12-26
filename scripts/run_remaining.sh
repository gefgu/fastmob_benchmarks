#!/usr/bin/env bash
# Sequential driver for the standalone suites that were not part of Wave 1: mobility laws (fastmob development
# build), SparkMobility, the four MoveTK C++ suites, evaluation, STVD EMD and the 30 GB radius of gyration.
# One fastmob process at a time (each step runs under the campaign lock). A failed step is logged and the next one
# runs; a step with a .done marker is skipped, so the driver can be restarted.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" || exit 1
cd "$ROOT" || exit 1
export HOME=/mnt/raid5/gustavo/bench_home TMPDIR=/mnt/raid5/tmp XDG_CACHE_HOME=/mnt/raid5/gustavo/bench_home/.cache
export FASTMOB_ALLOW_KERNEL_DRIFT=1 FASTMOB_ALLOW_GOVERNOR_DRIFT=1 FASTMOB_RESUME_OLD_ROOT=/mnt/raid5/gustavo/fastmob_benchmarks
export PATH=/mnt/raid5/gustavo/.local/bin:$PATH
STATE="$ROOT/logs/remaining"; mkdir -p "$STATE"
LOCK="python3 benchmarks/_common/campaign_lock.py --"
step() {  # step NAME CMD...
  local name="$1"; shift
  if [ -e "$STATE/$name.done" ]; then echo "[$(date +%F-%T)] skip $name (done)"; return; fi
  echo "[$(date +%F-%T)] start $name"
  if $LOCK "$@" > "$STATE/$name.log" 2>&1; then touch "$STATE/$name.done"; echo "[$(date +%F-%T)] ok $name"
  else echo "[$(date +%F-%T)] FAILED $name (rc=$?), see $STATE/$name.log"; fi
}
DEV="$ROOT/.venvs/fastmob_dev/bin/python"; PY="$ROOT/.venv/bin/python"
step mobility_laws env FASTMOB_PYTHON="$DEV" "$DEV" benchmarks/mobility_laws/run_table_benchmarks.py
step sparkmobility bash benchmarks/sparkmobility/run_all.sh --size -1 --iterations 5 --orders raw sorted
for s in outliers simplify preprocessing jump_lengths; do
  step "movetk_$s" "$PY" benchmarks/$s/movetk_cpp/run_benchmarks.py
done
step evaluation "$PY" benchmarks/evaluation/run_table_benchmarks.py
mkdir -p benchmarks/stvd_emd/results
step stvd_emd_0_3_4 "$PY" benchmarks/stvd_emd/run_yjmob_benchmark.py --output benchmarks/stvd_emd/results/stvd_fastmob_0_3_4.json
step stvd_emd_dev "$DEV" benchmarks/stvd_emd/run_yjmob_benchmark.py --output benchmarks/stvd_emd/results/stvd_fastmob_dev.json --baseline benchmarks/stvd_emd/results/stvd_fastmob_0_3_4.json
# the lazy kernel is on the wip/radius-of-gyration-lazy branch of fastmob (built against the local fastmob-core checkout)
step rog30_lazy "$ROOT/.venvs/fastmob_rog/bin/python" benchmarks/radius_of_gyration_30gb/fastmob_radius_of_gyration_lazy_30gb.py
step rog30_eager "$PY" benchmarks/radius_of_gyration_30gb/fastmob_radius_of_gyration_30gb.py
step rog30_pyspark "$ROOT/.venvs/pyspark/bin/python" benchmarks/radius_of_gyration_30gb/pyspark_radius_of_gyration_30gb.py
echo "[$(date +%F-%T)] driver finished"
