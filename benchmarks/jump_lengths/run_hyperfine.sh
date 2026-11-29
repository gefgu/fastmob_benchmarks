#!/usr/bin/env bash
# RETIRED (see METHODOLOGY.md sections 4 and 9). This hyperfine sweep timed whole processes (interpreter start +
# imports + load + compute) and subtracted a separate load-only process, with no memory measurement and 2-10 runs.
# Python libraries are now measured by the shared protocol, operation-only with peak memory:
#
#   python benchmarks/measures/run_table_benchmarks.py --names jump_lengths --order raw
#   python benchmarks/measures/run_table_benchmarks.py --names jump_lengths --order sorted
#
# MoveTK (C++) is measured by benchmarks/jump_lengths/movetk_cpp/run_benchmarks.py, which reports both
# end-to-end and operation-only figures. Historical hyperfine results stay under results/ for reference only.
echo "run_hyperfine.sh is retired; see the comments in this file for the replacement commands." >&2
exit 2
