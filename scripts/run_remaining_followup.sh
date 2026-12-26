#!/usr/bin/env bash
# Follow-up to run_remaining.sh: the fastmob gravity cases of the SparkMobility suite (needs statsmodels, so a copy of the
# benchmark environment with statsmodels==0.15.0, the version of the published SparkMobility environment) and the MoveTK check.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)" || exit 1
cd "$ROOT" || exit 1
export HOME=/mnt/raid5/gustavo/bench_home TMPDIR=/mnt/raid5/tmp XDG_CACHE_HOME=/mnt/raid5/gustavo/bench_home/.cache PATH=/mnt/raid5/gustavo/.local/bin:$PATH
export FASTMOB_ALLOW_KERNEL_DRIFT=1 FASTMOB_ALLOW_GOVERNOR_DRIFT=1 FASTMOB_RESUME_OLD_ROOT=/mnt/raid5/gustavo/fastmob_benchmarks
STATE="$ROOT/logs/remaining"; LOCK="python3 benchmarks/_common/campaign_lock.py --"
echo "[$(date +%F-%T)] start spark_gravity_fastmob"
FASTMOB_PYTHON="$ROOT/.venvs/fastmob_gravity/bin/python" $LOCK "$ROOT/.venvs/fastmob_gravity/bin/python" benchmarks/sparkmobility/run_table_benchmarks.py \
  --size -1 --iterations 5 --orders raw sorted --names gravity --case-libraries fastmob --rerun-statuses error > "$STATE/spark_gravity_fastmob.log" 2>&1 && echo ok || echo FAILED
echo "[$(date +%F-%T)] start movetk_verification"
$LOCK "$ROOT/.venv/bin/python" scripts/movetk_verification.py > "$STATE/movetk_verification.log" 2>&1 && echo ok || echo FAILED
echo "[$(date +%F-%T)] finished"
