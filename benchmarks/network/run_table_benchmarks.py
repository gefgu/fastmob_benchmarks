"""fastmob.network benchmark: road-network build/snap/routing on real GeoLife
(Beijing) data, vs. transbigdata (same-graph networkx) and stplanr/OSRM
(external routing stack) where each has an equivalent capability.

See ../network/placeholder.tex for the table this produces and its footnote
for exactly what each competitor column does and does not cover.

Self-contained (no cross-repo imports), same reasoning as every other
run_table_benchmarks.py in this repo: fastmob_benchmarks/benchmarks and
fastmob/benchmarks share a package name.

Usage:
    python benchmarks/network/run_table_benchmarks.py
    python benchmarks/network/run_table_benchmarks.py --tables-from results/<env>
"""
from __future__ import annotations

import argparse
import json
import math
import os
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import measure as common_measure  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402

THREADS = "default"  # set from --threads in main(); applied to fastmob/transbigdata child processes

FASTMOB_ROOT = REPO_ROOT.parent / "fastmob"
NET_DIR = Path(__file__).resolve().parent
CACHE_DIR = NET_DIR / "cache"
OSM_DIR = CACHE_DIR / "osm"
GEOLIFE_PATH = REPO_ROOT / "data" / "geolife_sorted_full.csv"
RESULT_MARKER = "__FASTMOB_NETWORK_BENCH_RESULT__="

OVERTURE_RELEASE = "2026-07-22.0"
BEIJING_CENTER = (39.9042, 116.4074)  # (lat, lng)
KM_PER_DEG_LAT = 111.32

# Square bboxes centered on GeoLife's dense Beijing cluster. (min_lon, min_lat, max_lon, max_lat)
BBOX_TIERS: dict[str, tuple[float, float, float, float]] = {}
for _name, _side_km in (("1km2", 1.0), ("25km2", 5.0), ("225km2", 15.0)):
    _half = _side_km / 2.0
    _km_per_deg_lng = KM_PER_DEG_LAT * math.cos(math.radians(BEIJING_CENTER[0]))
    _dlat, _dlng = _half / KM_PER_DEG_LAT, _half / _km_per_deg_lng
    BBOX_TIERS[_name] = (
        BEIJING_CENTER[1] - _dlng,
        BEIJING_CENTER[0] - _dlat,
        BEIJING_CENTER[1] + _dlng,
        BEIJING_CENTER[0] + _dlat,
    )

# The network used for all point-scaling operations (Snap/Distances/Routes/OD
# lines): 225km2 has ~4.8M real GeoLife points inside it, enough to reach the
# 1M-point tier with real data (25km2 only has ~348k -- see the conversation
# this script was built in).
POINT_NETWORK_TIER = "225km2"
POINT_COUNTS = [10_000, 100_000, 1_000_000]
QUERY_COUNTS = [1_000, 10_000, 100_000]  # Route Geometry / OD Desire Lines

# transbigdata (Python loop over get_shortest_path) and stplanr/OSRM (R loop of
# HTTP calls to route_osrm()) have no batch API the way fastmob's batch_*
# functions do -- attempting fastmob's full 1M/100k tiers with either would
# mean hours of sequential per-query overhead just to fill in this benchmark,
# not a meaningful measurement. Both are capped to this smaller tier list;
# fastmob itself is still measured at the full POINT_COUNTS/QUERY_COUNTS range.
COMPETITOR_QUERY_COUNTS = [1_000, 10_000]


def fastmob_python() -> Path:
    python = common_env.resolve_python("fastmob")
    if python is None:
        raise SystemExit("fastmob interpreter not found: run scripts/setup_env.sh or set FASTMOB_PYTHON")
    return python


def transbigdata_python() -> Path:
    python = REPO_ROOT / "transbigdata" / ".venv" / "bin" / "python"
    if not python.exists():
        raise SystemExit(f"transbigdata .venv python not found at {python}")
    return python


def stplanr_rscript() -> Path:
    rscript = REPO_ROOT / "stplanr" / ".conda-env" / "bin" / "Rscript"
    if not rscript.exists():
        raise SystemExit(f"stplanr conda env Rscript not found at {rscript}")
    return rscript


def detect_cpu_info() -> dict[str, Any]:
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return {"model": platform.machine() or "unknown", "cores": os.cpu_count() or 1}
    model = ""
    for line in text.splitlines():
        if re.match(r"model name\s*:", line, re.IGNORECASE):
            model = line.split(":", 1)[1].strip()
            break
    cores = text.count("\nprocessor\t:") + (1 if text.startswith("processor\t:") else 0) or (os.cpu_count() or 1)
    return {"model": model or platform.machine() or "unknown", "cores": cores}


def build_env_slug() -> str:
    cpu = detect_cpu_info()
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"{common_env.python_tag()}_{normalized}_{cpu['cores']}c"


def get_default_output_dir(threads: str = "default") -> Path:
    return NET_DIR / "results" / (build_env_slug() + common_runner.threads_suffix(threads))


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
        tmp_name = f.name
    Path(tmp_name).replace(path)


def write_json(payload: dict[str, Any], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return path


def load_json(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _peak_rss_delta_mb(func) -> float | None:
    """Peak-RSS increase (MB) of one call (METHODOLOGY.md section 4); ``None`` if the kernel cannot reset the counter."""
    return common_measure.measure_peak_rss(func)["delta_mb"]


def _timed_and_peak_rss(func, *, iterations: int = 1, summarize=None) -> dict[str, Any]:
    """Time ``func`` ``iterations`` times; peak RSS comes from the *first* call.

    These cases are cold by design (network fetches, a graph build, one-shot queries), so there is no warm-up:
    the first call is both the first timed sample and the memory-measured call (timing is unaffected by reading
    /proc). ``summarize`` maps the last call's return value to a small JSON-safe dict merged into the result --
    the raw return value (possibly a multi-million-row Arrow table) is never kept.
    """
    times: list[float] = []
    last: list[Any] = [None]

    def timed() -> None:
        start = time.perf_counter()
        last[0] = func()
        times.append(time.perf_counter() - start)

    memory = common_measure.measure_peak_rss(timed)
    for _ in range(iterations - 1):
        timed()
    extra = summarize(last[0]) if summarize else {}
    return {
        "status": "ok",
        "times_seconds": times,
        "warmup_seconds": None,
        "iterations_completed": len(times),
        "output_digest": common_measure.output_digest(last[0]),
        "fresh_input_per_call": False,
        "cold_single_call": True,
        "average_peak_memory_mb": memory["delta_mb"],
        "operation_memory_mb": memory["delta_mb"],
        "gross_max_rss_mb": memory["peak_rss_mb"],
        "load_baseline_rss_mb": memory["rss_before_mb"],
        "memory_method": memory["method"],
        "provenance": common_metadata.child_provenance(["fastmob", "transbigdata", "polars", "pandas", "numpy", "pyarrow"]),
        **common_measure.summarize_times(times),
        **extra,
    }


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True, default=str)}")


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def _geolife_points_in_bbox(bbox_tier: str, n: int):
    """Real GeoLife pings inside the given bbox tier, first n rows (stable order).

    Pre-filtered once to cache/geolife_{tier}.parquet (see prepare step) --
    every point-scaling case would otherwise re-read the full 24.8M-row CSV.
    """
    import pandas as pd

    cached = CACHE_DIR / f"geolife_{bbox_tier}.parquet"
    if cached.exists():
        return pd.read_parquet(cached).head(n)

    min_lon, min_lat, max_lon, max_lat = BBOX_TIERS[bbox_tier]
    df = pd.read_csv(GEOLIFE_PATH)
    df = df[(df.latitude >= min_lat) & (df.latitude <= max_lat) & (df.longitude >= min_lon) & (df.longitude <= max_lon)]
    df = df.sort_values(["user", "check-in_time"]).reset_index(drop=True)
    df.to_parquet(cached)
    return df.head(n)


def _od_pairs_from_points(points_df, n_pairs: int):
    """Consecutive same-user pings as (from_idx, to_idx) row-position pairs, capped at n_pairs."""
    pairs = []
    prev_user, prev_idx = None, None
    for idx, user in enumerate(points_df["user"].tolist()):
        if user == prev_user:
            pairs.append((prev_idx, idx))
            if len(pairs) >= n_pairs:
                break
        prev_user, prev_idx = user, idx
    return pairs


# --------------------------------------------------------------------------
# fastmob child-mode: Build Road Network (per bbox tier, always a cold fetch)
# --------------------------------------------------------------------------


def run_fastmob_build_child(bbox_tier: str) -> int:
    """Fetch (Overture S3 query + local parse into nodes/edges) and CH-prep
    (RoadNetwork.build) timed separately -- see the conversation this was
    added in: fetch is network-I/O-bound and dominates at these bbox sizes,
    while CH-prep is the part actually comparable to OSRM's osrm-contract.
    Memory is one Memray trace spanning both stages (re-fetching from Overture
    a second time just to get a separate fetch-only memory reading isn't
    worth the extra minutes-per-tier cost), reported as a single combined
    figure -- see the table footnote.
    """
    import pyarrow.parquet as pq

    from fastmob.network import RoadNetwork
    from fastmob.network.builder import fetch_road_network

    min_lon, min_lat, max_lon, max_lat = BBOX_TIERS[bbox_tier]
    try:
        fetch_seconds = ch_prep_seconds = None
        n_nodes = n_edges = None
        built_nodes_df = built_edges_df = None

        def call():
            nonlocal fetch_seconds, ch_prep_seconds, n_nodes, n_edges, built_nodes_df, built_edges_df
            t0 = time.perf_counter()
            nodes_df, edges_df = fetch_road_network(min_lon, min_lat, max_lon, max_lat, OVERTURE_RELEASE)
            t1 = time.perf_counter()
            network = RoadNetwork.build(edges_df, nodes_df)
            t2 = time.perf_counter()
            fetch_seconds, ch_prep_seconds = t1 - t0, t2 - t1
            n_nodes, n_edges = len(nodes_df), len(edges_df)
            built_nodes_df, built_edges_df = nodes_df, edges_df
            return network

        peak_mb = _peak_rss_delta_mb(call)
        if bbox_tier == POINT_NETWORK_TIER:
            # fastmob_points/transbigdata_points read this cache directly
            # (_load_point_network) rather than re-fetching from Overture --
            # write it once here, after all timed/peak-RSS stages, so it
            # doesn't skew this case's own measurements.
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            pq.write_table(built_nodes_df, CACHE_DIR / f"nodes_{bbox_tier}.parquet")
            pq.write_table(built_edges_df, CACHE_DIR / f"edges_{bbox_tier}.parquet")
        emit_child_result(
            {
                "status": "ok",
                "fetch_seconds": fetch_seconds,
                "ch_prep_seconds": ch_prep_seconds,
                "average_peak_memory_mb": peak_mb,
                "n_nodes": n_nodes,
                "n_edges": n_edges,
            }
        )
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}"})
    return 0


# --------------------------------------------------------------------------
# fastmob child-mode: point-scaling operations against the cached
# POINT_NETWORK_TIER network (Snap / Distances / Routes / OD Desire Lines).
# --------------------------------------------------------------------------


def _load_point_network():
    import pyarrow.parquet as pq

    from fastmob.network import RoadNetwork

    nodes_df = pq.read_table(CACHE_DIR / f"nodes_{POINT_NETWORK_TIER}.parquet")
    edges_df = pq.read_table(CACHE_DIR / f"edges_{POINT_NETWORK_TIER}.parquet")
    return RoadNetwork.build(edges_df, nodes_df), nodes_df, edges_df


def run_fastmob_points_child(operation: str, n: int) -> int:
    from fastmob.network import od_desire_lines, snap_locations_to_graph

    try:
        network, nodes_df, _edges_df = _load_point_network()
        points = _geolife_points_in_bbox(POINT_NETWORK_TIER, n)
        points = points.rename(columns={"latitude": "lat", "longitude": "lng"})

        if operation == "snap":
            result = _timed_and_peak_rss(
                lambda: snap_locations_to_graph(points, nodes_df, max_distance_m=200.0),
                summarize=lambda r: {"n_points": len(points), "n_snapped": int((r.to_numpy() >= 0).sum())},
            )
        else:
            snapped = snap_locations_to_graph(points, nodes_df, max_distance_m=200.0).to_numpy()
            pairs = _od_pairs_from_points(points, n)
            from_nodes = [int(snapped[i]) for i, _ in pairs]
            to_nodes = [int(snapped[j]) for _, j in pairs]

            if operation == "distances":
                result = _timed_and_peak_rss(
                    lambda: network.batch_distances(from_nodes, to_nodes),
                    summarize=lambda r: {"n_pairs": len(pairs), "n_connected": int(sum(r[1].to_pylist()))},
                )
            elif operation == "routes":
                result = _timed_and_peak_rss(
                    lambda: network.batch_routes(from_nodes, to_nodes, max_waypoints=50),
                    summarize=lambda r: {"n_pairs": len(pairs), "n_waypoints": len(r)},
                )
            elif operation == "od_lines":
                import numpy as np

                flows = np.ones(len(pairs), dtype=np.float64)
                result = _timed_and_peak_rss(
                    lambda: od_desire_lines(network, np.array(from_nodes), np.array(to_nodes), flows),
                    summarize=lambda r: {"n_pairs": len(pairs), "n_edges_touched": len(r[0]), "dropped_flow": r[1]},
                )
            else:
                raise ValueError(f"unknown operation: {operation}")
        emit_child_result(result)
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}"})
    return 0


# --------------------------------------------------------------------------
# transbigdata child-mode: same graph as fastmob's RoadNetwork (same nodes/
# edges parquet, same weight_ds edge weights), via networkx + transbigdata's
# own get_shortest_path/get_k_shortest_paths -- see the conversation this
# script was built in for why the 'line' column is a required, meaningless
# adapter (those functions are metro-network-shaped: node id = line+station).
# --------------------------------------------------------------------------


def _build_networkx_graph_from_cache():
    import networkx as nx
    import pyarrow.parquet as pq

    nodes = pq.read_table(CACHE_DIR / f"nodes_{POINT_NETWORK_TIER}.parquet").to_pylist()
    edges = pq.read_table(CACHE_DIR / f"edges_{POINT_NETWORK_TIER}.parquet").to_pylist()
    G = nx.DiGraph()
    for edge in edges:
        G.add_edge(
            f"road{edge['from_node']}",
            f"road{edge['to_node']}",
            weight=edge["weight_ds"],
            length_m=edge["length_m"],
        )
    return G, len(nodes)


def _transbigdata_stop_frame(n_nodes: int):
    import pandas as pd

    return pd.DataFrame({"stationnames": [str(i) for i in range(n_nodes)], "line": ["road"] * n_nodes})


def _path_length_m(G, path: list[str]) -> float:
    return sum(G.get_edge_data(path[i], path[i + 1])["length_m"] for i in range(len(path) - 1))


def run_transbigdata_points_child(operation: str, n: int) -> int:
    import transbigdata as tbd

    try:
        G, n_nodes = _build_networkx_graph_from_cache()
        stop = _transbigdata_stop_frame(n_nodes)
        points = _geolife_points_in_bbox(POINT_NETWORK_TIER, n)
        pairs = _od_pairs_from_points(points, n)
        # Same node-count range as the snapped ids fastmob would use; transbigdata
        # has no snapping step of its own, so pairs are drawn directly from the
        # graph's own node-id space (0..n_nodes-1), not real snapped GPS points --
        # a fair "same graph, N shortest-path queries" comparison, not a full
        # equivalent of fastmob's snap-then-route pipeline.
        import random

        rng = random.Random(2)
        node_pairs = [(str(rng.randrange(n_nodes)), str(rng.randrange(n_nodes))) for _ in range(len(pairs))]

        if operation == "distances":

            def call():
                total = 0.0
                connected = 0
                for o, d in node_pairs:
                    try:
                        path = tbd.get_shortest_path(G, stop, o, d)
                        total += _path_length_m(G, path)
                        connected += 1
                    except Exception:  # noqa: BLE001 -- disconnected pair, not a benchmark failure
                        continue
                return connected

            result = _timed_and_peak_rss(call, summarize=lambda r: {"n_pairs": len(node_pairs), "n_connected": r})
        elif operation == "routes":

            def call():
                total_nodes = 0
                for o, d in node_pairs:
                    try:
                        total_nodes += len(tbd.get_shortest_path(G, stop, o, d))
                    except Exception:  # noqa: BLE001
                        continue
                return total_nodes

            result = _timed_and_peak_rss(call, summarize=lambda r: {"n_pairs": len(node_pairs), "n_path_nodes": r})
        else:
            raise ValueError(f"transbigdata has no '{operation}' equivalent")
        emit_child_result(result)
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}"})
    return 0


# --------------------------------------------------------------------------
# stplanr/OSRM: Build Road Network (osrm-extract + osrm-contract via Docker,
# both build a real contraction hierarchy -- the closest structural match to
# fastmob's own fetch+CH-build of anything discussed) and a routed-server
# lifecycle for the point-scaling operations.
# --------------------------------------------------------------------------

OSRM_IMAGE = "osrm/osrm-backend"
OSRM_RAM_RE = re.compile(r"RAM: peak bytes used: (\d+)")


def _osrm_pbf_path(bbox_tier: str) -> Path:
    return OSM_DIR / f"bbox_{bbox_tier}.osm.pbf"


def _docker_run(args: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(["docker", "run", "--rm", "-v", f"{OSM_DIR}:/data", OSRM_IMAGE, *args], **kwargs)


def _osrm_ram_mb(proc: subprocess.CompletedProcess) -> float:
    peak_bytes = 0
    for match in OSRM_RAM_RE.finditer(proc.stdout + proc.stderr):
        peak_bytes = max(peak_bytes, int(match.group(1)))
    return peak_bytes / (1024 * 1024)


def _osrm_extract_and_contract(bbox_tier: str, work_name: str) -> dict[str, float]:
    """Run osrm-extract + osrm-contract for bbox_tier's PBF under work_name,
    timing and memory-profiling each step separately -- extract is the closest
    OSRM has to fastmob's "fetch" stage (parsing raw map data into a routable
    graph, though unlike fastmob's fetch it's pure local file processing, no
    network I/O, since the .pbf is already on disk); contract builds the
    actual contraction hierarchy, the stage genuinely comparable to fastmob's
    RoadNetwork.build. See the table footnote for this asymmetry."""
    import shutil

    src = _osrm_pbf_path(bbox_tier)
    work = OSM_DIR / f"{work_name}.osm.pbf"
    for stale in OSM_DIR.glob(f"{work_name}.osrm*"):
        stale.unlink()
    shutil.copy(src, work)

    t0 = time.perf_counter()
    extract = _docker_run(["osrm-extract", "-p", "/opt/car.lua", f"/data/{work.name}"], capture_output=True, text=True)
    t1 = time.perf_counter()
    contract = _docker_run(["osrm-contract", f"/data/{work_name}.osrm"], capture_output=True, text=True)
    t2 = time.perf_counter()

    if extract.returncode != 0 or contract.returncode != 0:
        raise RuntimeError((extract.stderr + contract.stderr)[-2000:])
    return {
        "extract_seconds": t1 - t0,
        "extract_mb": _osrm_ram_mb(extract),
        "contract_seconds": t2 - t1,
        "contract_mb": _osrm_ram_mb(contract),
    }


def run_osrm_build_child(bbox_tier: str) -> int:
    try:
        stages = _osrm_extract_and_contract(bbox_tier, f"work_{bbox_tier}")
        emit_child_result({"status": "ok", **stages})
    except Exception as exc:  # noqa: BLE001
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}"})
    return 0


class OsrmRoutedServer:
    """Prepares (once) and serves the POINT_NETWORK_TIER network over HTTP."""

    def __init__(self, port: int = 5050):
        self.port = port
        self.container_name = "fastmob_bench_osrm_routed"

    def prepare(self) -> None:
        work_name = f"routed_{POINT_NETWORK_TIER}"
        if not (OSM_DIR / f"{work_name}.osrm").exists():
            _osrm_extract_and_contract(POINT_NETWORK_TIER, work_name)
        self._work_name = work_name

    def start(self) -> None:
        subprocess.run(["docker", "rm", "-f", self.container_name], capture_output=True)
        subprocess.run(
            [
                "docker", "run", "-d", "--name", self.container_name,
                "-p", f"{self.port}:5000", "-v", f"{OSM_DIR}:/data",
                OSRM_IMAGE, "osrm-routed", "--algorithm", "ch", f"/data/{self._work_name}.osrm",
            ],
            check=True, capture_output=True,
        )
        import urllib.request

        lat, lng = BEIJING_CENTER
        probe = f"http://localhost:{self.port}/route/v1/driving/{lng},{lat};{lng+0.001},{lat+0.001}"
        for _ in range(60):
            try:
                urllib.request.urlopen(probe, timeout=1)
                return
            except Exception:  # noqa: BLE001
                time.sleep(1)
        raise RuntimeError("osrm-routed did not become ready in time")

    def stop(self) -> None:
        subprocess.run(["docker", "rm", "-f", self.container_name], capture_output=True)


# --------------------------------------------------------------------------
# stplanr/OSRM: point-scaling operations (Distances/Routes/OD Desire Lines)
# via compute_stplanr.R against a running OsrmRoutedServer.
# --------------------------------------------------------------------------

TIME_BIN = Path("/usr/bin/time")
MAX_RSS_RE = re.compile(r"Maximum resident set size \(kbytes\): (\d+)")


def run_stplanr_points_child(operation: str, n: int, port: int, *, timeout: float) -> dict[str, Any]:
    import csv as csv_mod

    points = _geolife_points_in_bbox(POINT_NETWORK_TIER, n)
    pairs = _od_pairs_from_points(points, n)
    lat_col, lng_col = points["latitude"].tolist(), points["longitude"].tolist()

    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="") as f:
        writer = csv_mod.writer(f)
        writer.writerow(["from_lat", "from_lng", "to_lat", "to_lng"])
        for i, j in pairs:
            writer.writerow([lat_col[i], lng_col[i], lat_col[j], lng_col[j]])
        pairs_csv = f.name

    try:
        osrm_server = f"http://localhost:{port}/"
        cmd = [
            str(TIME_BIN), "-v", str(stplanr_rscript()), str(NET_DIR / "compute_stplanr.R"),
            operation, osrm_server, pairs_csv,
        ]
        # `/usr/bin/time -v <Rscript>` forks Rscript as a *child* of `time`
        # rather than exec-replacing itself, and Rscript in turn forks the
        # actual R exec -- a plain subprocess.run(timeout=...)/Popen.kill()
        # only signals the top-level `time` process, orphaning the R process
        # underneath it still running (and still hammering the OSRM server
        # with requests) after the "timeout" is reported. Confirmed: after a
        # batch of these timeouts, `ps` showed multiple live orphaned R
        # processes still open against localhost:5050 long after their
        # parent was supposedly killed -- plausibly what wedges the *next*
        # case's freshly restarted OSRM server almost immediately. Running
        # the whole `time`+R tree in its own process group and killing the
        # group (not just the one process) on timeout avoids that.
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            proc.communicate()
            return {"status": "timeout", "reason": f"exceeded {timeout}s"}
        proc.stdout, proc.stderr = stdout, stderr
        r_result = {}
        for line in proc.stdout.splitlines():
            if line.startswith("__FASTMOB_NETWORK_STPLANR_RESULT__="):
                r_result = json.loads(line.split("=", 1)[1])
        rss_match = MAX_RSS_RE.search(proc.stderr)
        peak_mb = int(rss_match.group(1)) / 1024 if rss_match else None
        if not r_result:
            return {"status": "error", "reason": proc.stderr[-2000:] or "no result emitted"}
        return {
            "status": r_result.get("status", "error"),
            "times_seconds": [r_result.get("elapsed_seconds")],
            "average_seconds": r_result.get("elapsed_seconds"),
            "minimum_seconds": r_result.get("elapsed_seconds"),
            "average_peak_memory_mb": peak_mb,
            # whole R process (interpreter + client libs), NOT an operation delta: not comparable to the fastmob rows
            "memory_method": "gnu_time_max_rss_whole_process",
            **{k: v for k, v in r_result.items() if k not in ("status", "elapsed_seconds")},
        }
    finally:
        Path(pairs_csv).unlink(missing_ok=True)


# --------------------------------------------------------------------------
# Parent orchestration
# --------------------------------------------------------------------------


def run_fastmob_subprocess(child_args: list[str], *, timeout: float) -> dict[str, Any]:
    cmd = [str(fastmob_python()), str(Path(__file__).resolve()), *child_args]
    proc = subprocess.Popen(cmd, cwd=NET_DIR, env=common_runner.child_env(None, THREADS), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        return {"status": "timeout", "reason": f"exceeded {timeout}s"}
    result = parse_child_result(stdout)
    if not result:
        return {"status": "error", "reason": stderr.strip()[-1500:] or "no result emitted"}
    return result


def run_transbigdata_subprocess(operation: str, n: int, *, timeout: float) -> dict[str, Any]:
    cmd = [
        str(transbigdata_python()), str(Path(__file__).resolve()),
        "--child-mode", "transbigdata_points", "--operation", operation, "--n", str(n),
    ]
    proc = subprocess.Popen(cmd, cwd=NET_DIR, env=common_runner.child_env(None, THREADS), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.communicate()
        return {"status": "timeout", "reason": f"exceeded {timeout}s"}
    result = parse_child_result(stdout)
    if not result:
        return {"status": "error", "reason": stderr.strip()[-1500:] or "no result emitted"}
    return result


@dataclass
class Case:
    key: str
    kind: str  # fastmob_build | osrm_build | fastmob_points | transbigdata_points | stplanr_points
    op_or_tier: str
    n: int | None
    timeout: float


def build_cases() -> list[Case]:
    cases = []
    for tier in BBOX_TIERS:
        cases.append(Case(f"fastmob_build_{tier}", "fastmob_build", tier, None, 1800))
        cases.append(Case(f"osrm_build_{tier}", "osrm_build", tier, None, 600))
    for op, counts in (("snap", POINT_COUNTS), ("distances", POINT_COUNTS), ("routes", QUERY_COUNTS), ("od_lines", QUERY_COUNTS)):
        for n in counts:
            cases.append(Case(f"fastmob_points_{op}_{n}", "fastmob_points", op, n, 900))
    for op in ("distances", "routes"):
        for n in COMPETITOR_QUERY_COUNTS:
            cases.append(Case(f"transbigdata_points_{op}_{n}", "transbigdata_points", op, n, 900))
    for op in ("distances", "routes", "od_lines"):
        for n in COMPETITOR_QUERY_COUNTS:
            cases.append(Case(f"stplanr_points_{op}_{n}", "stplanr_points", op, n, 900))
    return cases


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or get_default_output_dir(args.threads)
    checkpoint_dir = output_dir / "checkpoints"
    checkpoint_dir.mkdir(parents=True, exist_ok=True)

    routed = OsrmRoutedServer()
    routed_started = False

    cases = build_cases()
    print(f"{len(cases)} cases; checkpoint dir: {checkpoint_dir}", flush=True)
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / f"{case.key}.json"
        if checkpoint_path.exists() and not args.rerun:
            old = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            if old.get("memory_method") and old.get("threads", "default") == args.threads:
                print(f"[{idx}/{len(cases)}] reused {case.key}", flush=True)
                continue
            print(f"[{idx}/{len(cases)}] stale checkpoint (older methodology) -> rerunning {case.key}", flush=True)

        print(f"[{idx}/{len(cases)}] starting {case.key}", flush=True)
        start = time.perf_counter()
        try:
            if case.kind == "stplanr_points":
                # Restart osrm-routed fresh before every case, not once for the whole
                # batch: a single pathological query can wedge the server (it stops
                # responding to *all* requests, not just the one that triggered it --
                # confirmed by `curl` hanging against a container Docker still reports
                # "Up") and every case after that one then times out too, cascading
                # one bad case into the rest of the sweep. restart() is cheap (~2s to
                # rebuild the container; the underlying .osrm graph is already built).
                print(f"preparing + (re)starting osrm-routed for {case.key} ...", flush=True)
                routed.prepare()
                routed.start()
                routed_started = True

            if case.kind == "fastmob_build":
                result = run_fastmob_subprocess(["--child-mode", "fastmob_build", "--bbox-tier", case.op_or_tier], timeout=case.timeout)
            elif case.kind == "osrm_build":
                result = run_fastmob_subprocess(["--child-mode", "osrm_build", "--bbox-tier", case.op_or_tier], timeout=case.timeout)
            elif case.kind == "fastmob_points":
                result = run_fastmob_subprocess(
                    ["--child-mode", "fastmob_points", "--operation", case.op_or_tier, "--n", str(case.n)], timeout=case.timeout
                )
            elif case.kind == "transbigdata_points":
                result = run_transbigdata_subprocess(case.op_or_tier, case.n, timeout=case.timeout)
            elif case.kind == "stplanr_points":
                result = run_stplanr_points_child(case.op_or_tier, case.n, routed.port, timeout=case.timeout)
            else:
                raise ValueError(case.kind)
        except (Exception, SystemExit) as exc:
            # A missing local dependency (Docker daemon access, stplanr's conda/R env, ...)
            # must not abort the whole sweep -- record it like any other per-case failure so
            # already-checkpointed cases survive; deleting just the error checkpoints and
            # rerunning (checkpoints are skipped unless --rerun) fills in the rest later.
            result = {"status": "error", "reason": str(exc)}
        elapsed = time.perf_counter() - start
        print(f"  finished {case.key}: {result.get('status')} after {elapsed:.1f}s", flush=True)
        result.setdefault("threads", args.threads)
        result["host"] = common_metadata.host_provenance(detect_cpu_info()["model"])
        atomic_write_json(result, checkpoint_path)

    if routed_started:
        routed.stop()

    print("\n=== Building final table ===", flush=True)
    write_tables(output_dir)
    return 0


# --------------------------------------------------------------------------
# Table rendering
# --------------------------------------------------------------------------


def tex_escape(value: str) -> str:
    return (
        str(value)
        .replace("\\", r"\textbackslash{}")
        .replace("&", r"\&")
        .replace("%", r"\%")
        .replace("$", r"\$")
        .replace("#", r"\#")
        .replace("_", r"\_")
        .replace("{", r"\{")
        .replace("}", r"\}")
        .replace("~", r"\textasciitilde{}")
        .replace("^", r"\textasciicircum{}")
    )


def metric_pair(result: dict[str, Any] | None, *, seconds_key: str = "average_seconds", mb_key: str = "average_peak_memory_mb") -> str:
    if result is None:
        return "n/a"
    status = result.get("status")
    if status != "ok":
        return status or "n/a"
    seconds = result.get(seconds_key)
    mb = result.get(mb_key)
    seconds_text = f"{seconds:.2f}" if isinstance(seconds, (int, float)) else "X.XX"
    mb_text = f"{mb:.2f}" if isinstance(mb, (int, float)) else "X.XX"
    return f"{seconds_text} / {mb_text}"


def load_checkpoint(checkpoint_dir: Path, key: str) -> dict[str, Any] | None:
    return load_json(checkpoint_dir / f"{key}.json")


def extrapolate_pair(result_small: dict[str, Any] | None, result_large: dict[str, Any] | None, n_target: int) -> str:
    """Two-point linear extrapolation (fixed cost + per-query rate) from the
    two real COMPETITOR_QUERY_COUNTS measurements (1,000 and 10,000) out to
    n_target -- see the conversation this was added in. Used only for
    transbigdata/stplanr cells beyond their measured range; fastmob's own
    cells are always real measurements, never estimated. Marked with '~' so
    it's never confused with a real run.
    """
    if not result_small or not result_large:
        return "n/a"
    if result_small.get("status") != "ok" or result_large.get("status") != "ok":
        return "n/a"
    n1, n2 = result_small.get("n_pairs"), result_large.get("n_pairs")
    if not n1 or not n2 or n1 == n2:
        return "n/a"

    def project(key: str) -> float | None:
        v1, v2 = result_small.get(key), result_large.get(key)
        if not isinstance(v1, (int, float)) or not isinstance(v2, (int, float)):
            return None
        rate = (v2 - v1) / (n2 - n1)
        fixed = v1 - rate * n1
        return fixed + rate * n_target

    seconds = project("average_seconds")
    mb = project("average_peak_memory_mb")
    seconds_text = f"~{seconds:.2f}" if isinstance(seconds, (int, float)) else "n/a"
    mb_text = f"~{mb:.2f}" if isinstance(mb, (int, float)) else "n/a"
    return f"{seconds_text} / {mb_text}"


def build_table_rows(checkpoint_dir: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    bbox_labels = (
        ("1km2", "1 km\\textsuperscript{2} bbox (1km x 1km)"),
        ("25km2", "25 km\\textsuperscript{2} bbox (5km x 5km)"),
        ("225km2", "225 km\\textsuperscript{2} bbox (15km x 15km)"),
    )
    for tier, label in bbox_labels:
        fastmob_result = load_checkpoint(checkpoint_dir, f"fastmob_build_{tier}")
        osrm_result = load_checkpoint(checkpoint_dir, f"osrm_build_{tier}")
        rows.append(
            {
                "operation": "Build Road Network (Fetch/Extract)",
                "scale": label,
                "fastmob": metric_pair(fastmob_result, seconds_key="fetch_seconds"),
                "transbigdata": "n/a",
                "stplanr": metric_pair(osrm_result, seconds_key="extract_seconds", mb_key="extract_mb"),
            }
        )
    for tier, label in bbox_labels:
        fastmob_result = load_checkpoint(checkpoint_dir, f"fastmob_build_{tier}")
        osrm_result = load_checkpoint(checkpoint_dir, f"osrm_build_{tier}")
        rows.append(
            {
                "operation": "Build Road Network (CH Prep)",
                "scale": label,
                "fastmob": metric_pair(fastmob_result, seconds_key="ch_prep_seconds"),
                "transbigdata": "n/a",
                "stplanr": metric_pair(osrm_result, seconds_key="contract_seconds", mb_key="contract_mb"),
            }
        )

    for n in POINT_COUNTS:
        rows.append(
            {
                "operation": "Snap Locations to Graph",
                "scale": f"{n:,} GPS points",
                "fastmob": metric_pair(load_checkpoint(checkpoint_dir, f"fastmob_points_snap_{n}")),
                "transbigdata": "n/a",
                "stplanr": "n/a",
            }
        )

    small_n, large_n = COMPETITOR_QUERY_COUNTS

    for n in POINT_COUNTS:
        row = {
            "operation": "Compute Network Distances",
            "scale": f"{n:,} OD pairs",
            "fastmob": metric_pair(load_checkpoint(checkpoint_dir, f"fastmob_points_distances_{n}")),
            "transbigdata": "n/a",
            "stplanr": "n/a",
        }
        if n in COMPETITOR_QUERY_COUNTS:
            row["transbigdata"] = metric_pair(load_checkpoint(checkpoint_dir, f"transbigdata_points_distances_{n}"))
            row["stplanr"] = metric_pair(load_checkpoint(checkpoint_dir, f"stplanr_points_distances_{n}"))
        else:
            tb_small = load_checkpoint(checkpoint_dir, f"transbigdata_points_distances_{small_n}")
            tb_large = load_checkpoint(checkpoint_dir, f"transbigdata_points_distances_{large_n}")
            row["transbigdata"] = extrapolate_pair(tb_small, tb_large, n)
            sp_small = load_checkpoint(checkpoint_dir, f"stplanr_points_distances_{small_n}")
            sp_large = load_checkpoint(checkpoint_dir, f"stplanr_points_distances_{large_n}")
            row["stplanr"] = extrapolate_pair(sp_small, sp_large, n)
        rows.append(row)

    for n in QUERY_COUNTS:
        row = {
            "operation": "Route Geometry",
            "scale": f"{n:,} queries",
            "fastmob": metric_pair(load_checkpoint(checkpoint_dir, f"fastmob_points_routes_{n}")),
            "transbigdata": "n/a",
            "stplanr": "n/a",
        }
        if n in COMPETITOR_QUERY_COUNTS:
            row["transbigdata"] = metric_pair(load_checkpoint(checkpoint_dir, f"transbigdata_points_routes_{n}"))
            row["stplanr"] = metric_pair(load_checkpoint(checkpoint_dir, f"stplanr_points_routes_{n}"))
        else:
            tb_small = load_checkpoint(checkpoint_dir, f"transbigdata_points_routes_{small_n}")
            tb_large = load_checkpoint(checkpoint_dir, f"transbigdata_points_routes_{large_n}")
            row["transbigdata"] = extrapolate_pair(tb_small, tb_large, n)
            sp_small = load_checkpoint(checkpoint_dir, f"stplanr_points_routes_{small_n}")
            sp_large = load_checkpoint(checkpoint_dir, f"stplanr_points_routes_{large_n}")
            row["stplanr"] = extrapolate_pair(sp_small, sp_large, n)
        rows.append(row)

    for n in QUERY_COUNTS:
        row = {
            "operation": "OD Desire Lines",
            "scale": f"{n:,} OD pairs",
            "fastmob": metric_pair(load_checkpoint(checkpoint_dir, f"fastmob_points_od_lines_{n}")),
            "transbigdata": "n/a",
            "stplanr": "n/a",
        }
        if n in COMPETITOR_QUERY_COUNTS:
            row["stplanr"] = metric_pair(load_checkpoint(checkpoint_dir, f"stplanr_points_od_lines_{n}"))
        else:
            sp_small = load_checkpoint(checkpoint_dir, f"stplanr_points_od_lines_{small_n}")
            sp_large = load_checkpoint(checkpoint_dir, f"stplanr_points_od_lines_{large_n}")
            row["stplanr"] = extrapolate_pair(sp_small, sp_large, n)
        rows.append(row)

    return rows


def write_latex_table(path: Path, rows: list[dict[str, str]]) -> None:
    lines = [
        r"\begin{table}[htbp]",
        r"\scriptsize",
        r"\centering",
        r"\caption{fastmob \texttt{network} module: runtime / peak memory for road-network construction and routing "
        r"on real GeoLife (Beijing) GPS data, vs.\ transbigdata and stplanr/OSRM where each has an equivalent capability.}",
        r"\label{tab:network_benchmark}",
        r"\begin{tabular}{ll rrr}",
        r"\toprule",
        r"\textbf{Operation} & \textbf{Scale} & \textbf{fastmob s / MB} & \textbf{transbigdata s / MB} & \textbf{stplanr/OSRM s / MB} \\",
        r"\midrule",
    ]
    prev_op = None
    group: list[dict[str, str]] = []

    def flush_group() -> None:
        if not group:
            return
        lines.append(rf"\multirow{{{len(group)}}}{{*}}{{{tex_escape(group[0]['operation'])}}}")
        for row in group:
            # "scale" is pre-formatted LaTeX (e.g. "\textsuperscript{2}" for bbox
            # labels) for the Build Road Network rows -- not tex_escape'd, unlike
            # every other field here, which is plain text/numbers.
            lines.append(
                f" & {row['scale']} & {tex_escape(row['fastmob'])} & "
                f"{tex_escape(row['transbigdata'])} & {tex_escape(row['stplanr'])} \\\\"
            )
        lines.append(r"\midrule")

    for row in rows:
        if row["operation"] != prev_op and prev_op is not None:
            flush_group()
            group = []
        group.append(row)
        prev_op = row["operation"]
    flush_group()
    if lines[-1] == r"\midrule":
        lines[-1] = r"\bottomrule"
    else:
        lines.append(r"\bottomrule")

    lines.extend(
        [
            r"\end{tabular}",
            r"\begin{minipage}{\linewidth}",
            r"\vspace{1ex}",
            r"\footnotesize{\textit{Note:} Each data cell is \texttt{time (s) / peak memory (MB)}; \texttt{n/a} = the "
            r"competitor has no equivalent capability, not a failed run; \texttt{timeout} = the case exceeded its "
            r"900s budget (a real, host-specific result -- e.g.\ a locally Dockerized OSRM server occasionally "
            r"stops responding entirely partway through a 10{,}000-query batch on some hosts) and is excluded from "
            r"any extrapolation basis for larger tiers rather than silently omitted. Build Road Network is split "
            r"into two stages "
            r"so the timing is precise about what's actually being compared: \textbf{Fetch/Extract} is "
            r"\texttt{fetch\_road\_network} for fastmob (a live Overture Maps S3 query -- network-I/O-bound, and at "
            r"these bbox sizes its cost is dominated by that network round trip rather than by data volume) vs.\ "
            r"\texttt{osrm-extract} for stplanr/OSRM (parsing an \emph{already-downloaded local} OSM \texttt{.pbf} "
            r"into a routable graph -- no network I/O at all); these two are \emph{not} an apples-to-apples pair, "
            r"since one fetches remotely and the other reads a local file already on disk. \textbf{CH Prep} is "
            r"\texttt{RoadNetwork.build} vs.\ \texttt{osrm-contract} -- both build an actual contraction hierarchy "
            r"from an already-parsed graph, the one stage here that is a fair, same-algorithm-class comparison. "
            r"fastmob's memory figure is a single Memray trace spanning \emph{both} stages together (re-fetching "
            r"from Overture a second time just for a separate Fetch-only memory reading wasn't worth the added "
            r"per-tier cost), so the same combined number appears on both fastmob rows; stplanr/OSRM's Fetch/Extract "
            r"and CH~Prep memory figures are genuinely separate (Docker/OSRM report peak RSS per step natively). "
            r"\textbf{fastmob} covers \texttt{snap\_locations\_to\_graph} (Snap Locations), "
            r"\texttt{RoadNetwork.batch\_distances} (Compute "
            r"Distances), \texttt{RoadNetwork.batch\_routes} (Route Geometry), and \texttt{od\_desire\_lines} (OD "
            r"Desire Lines), all on real GeoLife pings inside a bbox centered on GeoLife's dense Beijing cluster "
            r"($39.9042^\circ$N, $116.4074^\circ$E). \textbf{transbigdata} (\texttt{get\_shortest\_path}) runs "
            r"against a \texttt{networkx} graph built from the exact same nodes/edges fastmob's \texttt{RoadNetwork} "
            r"consumes (same travel-time weights) -- a controlled, same-graph, in-process comparison; it has no "
            r"fetch/build, snap, or desire-line equivalent and no batch query API. \textbf{stplanr/OSRM}'s point-"
            r"scaling rows use \texttt{route\_osrm()} "
            r"(Compute Distances, Route Geometry, OD Desire Lines via \texttt{overline()} on the resulting routes) "
            r"against a locally Dockerized OSRM server -- a whole R\,$\to$\,HTTP\,$\to$\,OSRM-daemon\,$\to$\,HTTP\,$\to$\,R "
            r"stack comparison, not an isolated algorithm comparison, and with no standalone snapping stage (OSRM "
            r"snaps internally per request). transbigdata/stplanr have no batch API, so both were only actually "
            r"\emph{run} at 1{,}000/10{,}000 queries (fastmob's own columns still run the full tier); cells marked "
            r"\texttt{\textasciitilde} at the larger tiers (e.g.\ 100{,}000/1{,}000{,}000) are \emph{not} measurements "
            r"-- they are a two-point linear extrapolation (fixed cost + per-query rate, fit from the real "
            r"1{,}000/10{,}000 runs) out to that tier, included so the estimated cost is visible rather than the "
            r"cell being simply blank. Treat them as order-of-magnitude guidance, not benchmark results: real "
            r"per-query cost need not stay linear at 10--1000x the measured range (e.g.\ R's memory usage growing "
            r"non-linearly as more route objects accumulate before \texttt{overline()} aggregates them), and no "
            r"error bars exist since each real measurement is a single run. Memory is Memray native-trace peak for "
            r"fastmob's point-scaling rows; whole-process peak RSS "
            r"(\texttt{/usr/bin/time -v}) for stplanr's point-scaling rows, since neither shares fastmob's toolchain.}",
            r"\end{minipage}",
            r"\end{table}",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def write_tables(output_dir: Path) -> None:
    checkpoint_dir = output_dir / "checkpoints"
    rows = build_table_rows(checkpoint_dir)
    tables_dir = output_dir / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    write_latex_table(tables_dir / "network_table.tex", rows)
    write_latex_table(NET_DIR / "placeholder.tex", rows)
    write_json({"rows": rows}, tables_dir / "network_table.json")
    print(f"Wrote {tables_dir / 'network_table.tex'}", flush=True)
    print(f"Wrote {NET_DIR / 'placeholder.tex'}", flush=True)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--child-mode",
        choices=["fastmob_build", "fastmob_points", "osrm_build", "transbigdata_points"],
        default=None,
    )
    parser.add_argument("--bbox-tier", choices=list(BBOX_TIERS), default=None)
    parser.add_argument("--operation", choices=["snap", "distances", "routes", "od_lines"], default=None)
    parser.add_argument("--n", type=int, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables-from", dest="tables_from", type=Path, default=None)
    parser.add_argument("--threads", choices=["default", "1"], default="default")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    global THREADS
    THREADS = args.threads
    if args.child_mode == "fastmob_build":
        return run_fastmob_build_child(args.bbox_tier)
    if args.child_mode == "fastmob_points":
        return run_fastmob_points_child(args.operation, args.n)
    if args.child_mode == "osrm_build":
        return run_osrm_build_child(args.bbox_tier)
    if args.child_mode == "transbigdata_points":
        return run_transbigdata_points_child(args.operation, args.n)
    if args.tables_from:
        write_tables(args.tables_from)
        return 0
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
