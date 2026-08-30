# network Core i7-10700 notes

## stplanr/OSRM 10,000-query cases: reproducible OSRM server hang, not a script bug

`stplanr_points_distances_10000`, `stplanr_points_routes_10000`, and
`stplanr_points_od_lines_10000` all show `timeout` in `network_table.tex`.
This is a real, reproduced OSRM stability issue on this host, not a harness
bug (though the harness had two real bugs that made it much worse -- both
fixed, see below).

**What happens**: partway through a batch of ~10,000 sequential
`route_osrm()` calls, the locally Dockerized `osrm-routed` server stops
responding to *all* HTTP requests -- confirmed directly with `curl` against
the container while Docker still reported it as `Up`, i.e. the process is
alive but wedged, not crashed. This reproduced on multiple fresh containers
(rebuilt from the same `.osrm` graph each time), so it isn't corrupted state
carried over from a previous run -- something about a ~10,000-request
sequential batch against this specific 225km² Beijing graph triggers it.
`n=1,000` (a 10x smaller batch, same graph, same operation) never reproduced
this across several runs; `n=10,000` reproduced it 3/3 times, for all three
operations (distances/routes/od_lines) -- i.e. it looks tied to request
count against this graph, not to a specific pathological coordinate pair
particular to one operation. Root cause not identified further (would need
attaching to `osrm-routed`'s internals mid-hang); not pursued past this
point since `timeout` is an accepted, honest result for a whole-stack
external-tool comparison like this one (see table footnote), not something
worth blocking the rest of the campaign on.

**Two real harness bugs found and fixed while investigating** (both in
`run_table_benchmarks.py`, not host-specific -- worth keeping if this
reproduces on another host):

1. `run_stplanr_points_child()` called `subprocess.run(cmd, capture_output=True,
   text=True)` with **no `timeout` argument**, even though `Case` already
   carried a 900s timeout for these cases. First reproduction of this hang
   sat blocked for ~40 hours before being noticed. Fixed: now passes
   `timeout=timeout` and returns `{"status": "timeout"}` on
   `subprocess.TimeoutExpired`, matching every other subprocess helper in
   this file.
2. `/usr/bin/time -v <Rscript>` forks Rscript as a child rather than
   exec-replacing itself, so killing just the `time` process (what a plain
   `Popen.kill()`/timeout does by default) orphans the actual R process
   underneath, which keeps running and keeps hitting the OSRM server --
   confirmed via `ps` after a batch of timeouts, several live orphaned R
   processes still open against `localhost:5050`. This very likely caused
   the *cascading* failure pattern seen in one rerun here (4 consecutive
   stplanr cases all timing out back-to-back, because each fresh container
   was immediately hammered by leftover orphans from the previous timeout
   before real testing could happen). Fixed: the R subprocess now runs in
   its own process group (`start_new_session=True`) and a timeout kills the
   whole group (`os.killpg`), not just the top-level process.
3. Also changed: `OsrmRoutedServer` used to start once and serve the whole
   stplanr point-scaling batch (6 cases); it now restarts fresh before
   *every* case, so one case wedging the server can't cascade into cases
   after it. This is what turned "4 consecutive timeouts" into "exactly the
   three 10,000-query cases timeout, the three 1,000-query cases succeed" on
   the rerun after bug 2's fix.

**If this reproduces on a future host**: the fixes above should already
bound the damage to `900s x (number of genuinely-affected cases)` instead of
an unbounded hang or a cascade, so it shouldn't need re-investigating from
scratch -- check this file first, then just accept the `timeout` result if
the same pattern (1,000 ok / 10,000 timeout, reproducible) shows up again.
