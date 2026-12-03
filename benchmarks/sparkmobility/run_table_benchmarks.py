#!/usr/bin/env python3
"""fastmob vs sparkmobility benchmark on GeoLife.

Self-contained (helpers vendored from benchmarks/measures/run_table_benchmarks.py,
per the repo convention that suites never import each other -- the top-level
``benchmarks`` package name collides with fastmob's own).

Libraries
  fastmob (pandas | polars backend)   $FASTMOB_PYTHON, else <repo>/.venv (scripts/setup_env.sh)
  sparkmobility                        $SPARKMOBILITY_PYTHON, else <repo>/.venvs/sparkmobility
                                       (local-mode Spark; needs Java 11, see
                                       benchmarks/environments/sparkmobility.README.md).
                                       Without Java 11 or that interpreter every
                                       sparkmobility case is recorded as status "skipped".

Cases (one per sparkmobility public computation; see CASES below)
  Cases that consume stays (user_selection, home_work_od, od_matrix, od_flow,
  stay_count, summarize) read a *staged* stay-point result produced once per
  (order, size) by each library's own stay detection in an unmeasured
  ``--child-mode stage`` process, so the prerequisite's peak RSS never leaks
  into the measured case.

Order (see METHODOLOGY.md section 2, "Data and input order")
  raw    -> genuinely shuffled file (data/geolife_unsorted_full.csv / parquet),
            no presorted kwarg for any library.
  sorted -> data/geolife_sorted_full.csv / parquet (the parquet files come from
            prepare_geolife.py); fastmob gets presorted=True
            where the function accepts it.

fastmob work across the whole campaign must stay one global sequential queue:
use run_all.sh, which runs every fastmob case before any Spark case.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmarks._common.campaign_lock import campaign_entrypoint, lock_fds  # noqa: E402
from benchmarks._common import datasets as common_datasets  # noqa: E402
from benchmarks._common import env as common_env  # noqa: E402
from benchmarks._common import measure as common_measure  # noqa: E402
from benchmarks._common import metadata as common_metadata  # noqa: E402
from benchmarks._common import runner as common_runner  # noqa: E402
from benchmarks._common.output import smoke_root  # noqa: E402

DATA = common_datasets.DATA_DIR
TIME_BIN = Path("/usr/bin/time")
RESULT_MARKER = "__FASTMOB_SPARKMOBILITY_BENCH_RESULT__="
JAVA_MISSING_REASON = "Java 11 not found (set SPARKMOBILITY_JAVA_HOME or JAVA_HOME to a JDK 11)"

FASTMOB_BACKENDS = ("pandas", "polars")
LIBRARIES = ("fastmob", "sparkmobility")
FULL_SIZE = -1

SORTED_CSV = DATA / "geolife_sorted_full.csv"
RAW_CSV = DATA / "geolife_unsorted_full.csv"
SORTED_PQ = DATA / "geolife_sparkmobility_sorted.parquet"
RAW_PQ = DATA / "geolife_sparkmobility_unsorted.parquet"

# Aligned parameters (documented in sparkmobility_comparison_notes.md).
STAY_MINUTES = 5.0            # sparkmobility temporal_threshold=300 s
STAY_RADIUS_KM = 0.3          # sparkmobility spatial_threshold=300 m
CLUSTER_STAY_RADIUS_KM = 0.02  # ClusterStayDetection distance_threshold=20 m
H3_RES = 8                    # sparkmobility hex_resolution default
HW_OD_RES = 7                 # coarser than 8 as required by get_home_work_od_matrix
TIME_ZONE = "Asia/Shanghai"
START_DT = "1990-01-01 00:00:00"  # GeoLife has year-2000 timestamps; sparkmobility's 2020 default drops everything
END_DT = "2030-12-31 23:59:59"
USER_SEL_STAYS = (10, 10**9)
USER_SEL_DAYS = (0, 10**6)
MODEL_TOP_K = 2000      # tessellation size for Gravity/EPR (Gravity generate is O(cells^2))
MODEL_AGENTS = 1000
MODEL_START, MODEL_END = "2008-10-23", "2008-11-22"  # 30 simulated days


# --------------------------------------------------------------------------- java discovery
def _java_major(java_bin: Path) -> int | None:
    """Major version printed by ``java -version`` (``1.8`` counts as 8), or None."""
    try:
        out = subprocess.run([str(java_bin), "-version"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    match = re.search(r'version "(\d+)(?:\.(\d+))?', out.stderr + out.stdout)
    if not match:
        return None
    major = int(match.group(1))
    return int(match.group(2) or 0) if major == 1 else major


def find_java_home(env: dict[str, str] | None = None, jvm_root: Path = Path("/usr/lib/jvm")) -> Path | None:
    """Locate a JDK 11 for Spark: $SPARKMOBILITY_JAVA_HOME, $JAVA_HOME, JVM_ROOT/*java-11*, ``java`` on PATH.

    ``SPARKMOBILITY_JAVA_HOME`` is trusted as given (it only needs ``bin/java``: an explicit
    opt-in); ``$JAVA_HOME``, the glob and the PATH fallback are accepted only when they report
    Java 11. Returns None when absent.
    """
    env = os.environ if env is None else env
    explicit = env.get("SPARKMOBILITY_JAVA_HOME")
    if explicit and (Path(explicit) / "bin" / "java").exists():
        return Path(explicit)
    generic = env.get("JAVA_HOME")
    if generic and (Path(generic) / "bin" / "java").exists() and _java_major(Path(generic) / "bin" / "java") == 11:
        return Path(generic)
    if jvm_root.is_dir():
        for candidate in sorted(jvm_root.glob("*java-11*")):
            if (candidate / "bin" / "java").exists():
                return candidate
    java = shutil.which("java", path=env.get("PATH"))
    if java and _java_major(Path(java)) == 11:
        return Path(java).resolve().parent.parent
    return None


def sparkmobility_skip_reason() -> str | None:
    """Why no sparkmobility case can run on this host (None when the toolchain is present)."""
    if find_java_home() is None:
        return JAVA_MISSING_REASON
    if common_env.resolve_python("sparkmobility") is None:
        return "sparkmobility interpreter not found (set SPARKMOBILITY_PYTHON)"
    return None


# --------------------------------------------------------------------------- helpers
def size_label(size: int) -> str:
    if size == FULL_SIZE:
        return "full"
    if size >= 1_000_000 and size % 1_000_000 == 0:
        return f"{size // 1_000_000}M"
    if size >= 1_000 and size % 1_000 == 0:
        return f"{size // 1_000}k"
    return str(size)


summarize_times = common_measure.summarize_times


def atomic_write_json(payload: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as f:
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write("\n")
        tmp_name = f.name
    Path(tmp_name).replace(path)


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
    return {"model": model or "unknown", "cores": cores}


def build_env_slug(cpu_info: dict[str, Any]) -> str:
    # py slug follows the fastmob venv (the primary interpreter), matching other suites' naming.
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu_info["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"{common_env.python_tag()}_{normalized}_{cpu_info['cores']}c"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(RESULT_MARKER + json.dumps(payload), flush=True)


class SkippedMetric(Exception):
    pass


@dataclass(frozen=True)
class Case:
    library: str
    name: str
    backend: str | None
    order: str
    pair_first: str | None = None
    pair_position: int | None = None

    @property
    def label(self) -> str:
        backend = f"/{self.backend}" if self.backend else ""
        return f"{self.library}{backend}:{self.name}[{self.order}]"

    def checkpoint_name(self, size: int) -> str:
        backend = f"_{self.backend}" if self.backend else ""
        return f"sparkmob_{self.library}{backend}_{self.name}_{size_label(size)}_{self.order}.json"


# --------------------------------------------------------------------------- inputs
def input_paths(order: str, size: int, stage_dir: Path) -> dict[str, Path]:
    """CSV (fastmob) and parquet (sparkmobility) input for an order/size. Subsets are cached."""
    csv = SORTED_CSV if order == "sorted" else RAW_CSV
    pq = SORTED_PQ if order == "sorted" else RAW_PQ
    if size == FULL_SIZE:
        return {"csv": csv, "parquet": pq}
    import pandas as pd

    sub_csv = stage_dir / f"input_{order}_{size_label(size)}.csv"
    sub_pq = stage_dir / f"input_{order}_{size_label(size)}.parquet"
    if not sub_csv.exists():
        pd.read_csv(csv, nrows=size, dtype={"user": str}).to_csv(sub_csv, index=False)
    if not sub_pq.exists():
        pd.read_parquet(pq).head(size).to_parquet(sub_pq, index=False)
    return {"csv": sub_csv, "parquet": sub_pq}


def load_fastmob_traj(csv: Path, backend: str) -> Any:
    if backend == "pandas":
        import pandas as pd

        return pd.read_csv(csv, dtype={"user": str}, parse_dates=["check-in_time"])
    import polars as pl

    return pl.read_csv(csv, schema_overrides={"user": pl.Utf8}, try_parse_dates=True)


def staged_fm_stays_path(stage_dir: Path, order: str, size: int) -> Path:
    return stage_dir / f"fm_stays_{order}_{size_label(size)}.parquet"


def staged_sm_dir(stage_dir: Path, order: str, size: int) -> Path:
    return stage_dir / f"sm_grid_{order}_{size_label(size)}"


def model_artifact(stage_dir: Path, kind: str, order: str, size: int) -> Path:
    return stage_dir / f"models_{kind}_{order}_{size_label(size)}.parquet"


def write_model_artifacts(stays: Any, stage_dir: Path, order: str, size: int) -> None:
    """Top-K H3 tessellation, consecutive-stay flows and stay table, derived once from fastmob's
    stays and read by *both* libraries so the model cases see identical input."""
    import numpy as np
    import pandas as pd
    from fastmob import preprocessing as P

    st = P.latlng_to_h3(stays, H3_RES, output_col="cell")
    cnt = st.groupby("cell").size().sort_values(ascending=False).head(MODEL_TOP_K)
    cells = cnt.index.to_numpy()
    centers = P.h3_to_latlng(pd.DataFrame({"h3_cell": cells}))
    tess = pd.DataFrame({
        "tile_id": np.arange(len(cells)),
        "h3": [format(int(c), "x") for c in cells],
        "relevance": cnt.to_numpy().astype(float),
        "tot_outflow": cnt.to_numpy().astype("int64"),
        "lat": centers["center_lat"].to_numpy(),
        "lng": centers["center_lng"].to_numpy(),
    })
    pos = {int(c): i for i, c in enumerate(cells)}
    sub = st[st["cell"].isin(pos)].copy()
    sub["i"] = sub["cell"].map(pos)
    sub["prev"] = sub.groupby("user")["i"].shift(1)
    flows = (sub.dropna(subset=["prev"]).groupby(["prev", "i"]).size().reset_index(name="flow"))
    flows.columns = ["origin", "destination", "flow"]
    flows[["origin", "destination"]] = flows[["origin", "destination"]].astype("int64")
    stay_tbl = pd.DataFrame({"caid": sub["user"].astype(str).to_numpy(),
                             "stay_start_timestamp": sub["check-in_time"].to_numpy(),
                             "h3_id_region": tess["h3"].to_numpy()[sub["i"].to_numpy().astype(int)]})
    tess.to_parquet(model_artifact(stage_dir, "tess", order, size), index=False)
    flows.to_parquet(model_artifact(stage_dir, "flows", order, size), index=False)
    stay_tbl.to_parquet(model_artifact(stage_dir, "stays", order, size), index=False)


def load_fastmob_stays(path: Path, backend: str) -> Any:
    if backend == "pandas":
        import pandas as pd

        return pd.read_parquet(path)
    import polars as pl

    return pl.read_parquet(path)


# --------------------------------------------------------------------------- sparkmobility glue
def configure_sparkmobility(args: argparse.Namespace) -> None:
    import sparkmobility as sm

    tmp = Path(args.stage_dir) / "spark_tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    sm.config["CORES"] = args.spark_cores
    sm.config["MEMORY"] = args.spark_memory_gb
    sm.config["LOG_LEVEL"] = "ERROR"
    sm.config["TEMP_DIR"] = str(tmp)
    from sparkmobility.utils.session import create_spark_session

    create_spark_session()  # session start-up is excluded from every timed region


def sm_dataset(raw_path: Path, out_dir: Path) -> Any:
    from sparkmobility.dataset import MobilityDataset

    return MobilityDataset(
        dataset_name="geolife",
        raw_data_path=str(raw_path),
        processed_data_path=str(out_dir),
        column_mappings={"caid": "caid", "utc_timestamp": "utc_timestamp", "latitude": "latitude", "longitude": "longitude"},
        start_datetime=START_DT,
        end_datetime=END_DT,
        longitude=[-180, 180],
        latitude=[-90, 90],
        time_zone=TIME_ZONE,
        time_format="UNIX",
    )


def parquet_rows(path: Path) -> int | None:
    try:
        import pyarrow.dataset as ds

        return int(ds.dataset(str(path)).count_rows())
    except Exception:  # noqa: BLE001
        return None


# --------------------------------------------------------------------------- case definitions
@dataclass
class Prepared:
    run: Callable[[], Any]                       # timed
    reset: Callable[[], None] = lambda: None     # untimed, before every call
    summarize: Callable[[Any], dict] = lambda r: {}  # untimed, after the last call
    presorted_kwarg: str | None = None


def df_len(x: Any) -> int | None:
    try:
        return int(len(x)) if hasattr(x, "__len__") else int(x.height)
    except Exception:  # noqa: BLE001
        return None



def fm_home_work(traj: Any) -> tuple[Any, Any]:
    from fastmob.measures import individual as I

    return I.home_location(traj), I.work_location(traj)


def fm_prepare(case: Case, args: argparse.Namespace, ctx: dict) -> Prepared:
    from fastmob import preprocessing as P
    from fastmob.measures import collective as C
    from fastmob.measures import individual as I

    be = case.backend
    name = case.name
    if name in ("stay_grid", "stay_grid_home_work", "stay_cluster_home_work"):
        traj = ctx["traj"]
        if name == "stay_grid":
            return Prepared(lambda: P.stay_locations(traj, minutes_for_a_stop=STAY_MINUTES, spatial_radius_km=STAY_RADIUS_KM),
                            summarize=lambda r: {"output_rows": df_len(r)})

        if name == "stay_grid_home_work":
            def run():
                stays = P.stay_locations(traj, minutes_for_a_stop=STAY_MINUTES, spatial_radius_km=STAY_RADIUS_KM)
                return stays, *fm_home_work(stays)
        else:
            def run():
                stays = P.stay_locations(traj, minutes_for_a_stop=STAY_MINUTES, spatial_radius_km=CLUSTER_STAY_RADIUS_KM)
                clustered = P.cluster(stays, cluster_radius_km=CLUSTER_STAY_RADIUS_KM, min_samples=2)
                return clustered, *fm_home_work(clustered)
        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r[0]), "home_users": df_len(r[1]), "work_users": df_len(r[2])})

    stays = ctx["stays"]
    if name == "user_selection":
        def run():
            visits = I.number_of_visits(stays)
            if be == "pandas":
                g = stays.groupby("user")["check-in_time"].agg(["min", "max"])
                span = (g["max"] - g["min"]).dt.total_seconds() / 86400
                keep = visits.set_index(visits.columns[0]) if visits.columns[0] == "user" else visits
                return span[(span >= USER_SEL_DAYS[0]) & (span <= USER_SEL_DAYS[1])], keep
            import polars as pl

            span = stays.group_by("user").agg(((pl.col("check-in_time").max() - pl.col("check-in_time").min()).dt.total_seconds() / 86400).alias("span_days"))
            return span.filter((pl.col("span_days") >= USER_SEL_DAYS[0]) & (pl.col("span_days") <= USER_SEL_DAYS[1])), visits

        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r[0])})

    if name == "home_work_od":
        def run():
            homes, works = fm_home_work(stays)
            homes = P.latlng_to_h3(homes, HW_OD_RES, output_col="origin")
            works = P.latlng_to_h3(works, HW_OD_RES, output_col="destination")
            if be == "pandas":
                trips = homes[["user", "origin"]].merge(works[["user", "destination"]], on="user")
            else:
                trips = homes.select(["user", "origin"]).join(works.select(["user", "destination"]), on="user")
            return C.od_matrix(trips, origin_col="origin", destination_col="destination")

        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r)})

    if name in ("od_matrix", "od_flow"):
        kw = common_runner.presorted_kwargs(P.trajectory_to_od, case.order)
        # od_matrix = full pipeline (consecutive stays -> OD -> matrix); od_flow additionally
        # mirrors load_od_flow's per-pair distance column via H3 centroids is not provided by
        # fastmob, so both map to trajectory_to_od + od_matrix.
        def run():
            trips = P.trajectory_to_od(stays, resolution=H3_RES, **kw)
            return C.od_matrix(trips, origin_col="origin", destination_col="destination")

        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r)}, presorted_kwarg=next(iter(kw), None))

    if name == "stay_count":
        def run():
            cells = P.latlng_to_h3(stays, H3_RES, output_col="h3_cell")
            return C.visits_per_location(cells, location_id_col="h3_cell", uid_col="user", datetime_col="check-in_time")

        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r)})

    if name == "summarize":
        def run():
            return I.waiting_times(stays), I.number_of_locations(stays)

        return Prepared(run, summarize=lambda r: {"output_rows": df_len(r[0])})

    raise SkippedMetric(f"fastmob has no case {name}")


def sm_prepare(case: Case, args: argparse.Namespace, ctx: dict) -> Prepared:
    from sparkmobility.processing import ClusterStayDetection, GridStayDetection, UserSelection

    name = case.name
    work = Path(args.stage_dir) / f"sm_work_{name}_{case.order}_{size_label(args.size)}"
    raw = ctx["parquet"]

    if name in ("stay_grid", "stay_grid_home_work", "stay_cluster_home_work"):
        ds = sm_dataset(raw, work)
        if name == "stay_cluster_home_work":
            det = ClusterStayDetection(ds)
            kw = dict(find_home_and_work=True)
            final = work / "StayPointsWithHomeWork"
        else:
            det = GridStayDetection(ds)
            kw = dict(find_home_and_work=(name == "stay_grid_home_work"))
            final = work / ("StayPointsWithHomeWork" if kw["find_home_and_work"] else "StayPoints")

        def reset():
            shutil.rmtree(work, ignore_errors=True)
            work.mkdir(parents=True, exist_ok=True)

        def run():
            return det.get_stays(hex_resolution=H3_RES, **kw)

        return Prepared(run, reset, lambda r: {"output_rows": parquet_rows(final)})

    # Dependent cases read the staged grid result; copy it so the staged dir stays pristine.
    staged = ctx["sm_staged"]
    ds = sm_dataset(raw, work)

    def reset():
        shutil.rmtree(work, ignore_errors=True)
        work.mkdir(parents=True, exist_ok=True)
        shutil.copytree(staged / "StayPointsWithHomeWork", work / "StayPointsWithHomeWork")
        shutil.copy(staged / "config.json", work / "config.json")

    if name == "user_selection":
        import matplotlib

        matplotlib.use("Agg")
        sel = UserSelection(ds)

        def run():
            fig, _ = sel.filter_users(USER_SEL_STAYS, USER_SEL_DAYS)
            import matplotlib.pyplot as plt

            plt.close(fig)

        return Prepared(run, reset, lambda r: {"output_rows": parquet_rows(work / "FilteredUserStayPoints"),
                                               "users_total": getattr(ds, "num_total_users", None),
                                               "users_kept": getattr(ds, "num_filtered_users", None)})
    if name == "home_work_od":
        det = GridStayDetection(ds)
        return Prepared(lambda: det.get_home_work_od_matrix(HW_OD_RES), reset,
                        lambda r: {"output_rows": parquet_rows(work / f"HomeWorkODMatrix/Resolution{HW_OD_RES}")})
    if name == "od_matrix":
        det = GridStayDetection(ds)
        out = work / "FullODMatrix"
        return Prepared(lambda: det.get_od_matrix(str(work / "StayPointsWithHomeWork"), str(out), H3_RES), reset,
                        lambda r: {"output_rows": parquet_rows(out)})
    if name == "od_flow":
        return Prepared(lambda: ds.load_od_flow(H3_RES), reset, lambda r: {"output_rows": df_len(r)})
    if name == "stay_count":
        return Prepared(lambda: ds.load_stay_count(H3_RES), reset, lambda r: {"output_rows": df_len(r)})
    if name == "summarize":
        det = GridStayDetection(ds)
        return Prepared(lambda: det.summarize(), reset,
                        lambda r: {"output_rows": sum(parquet_rows(work / "Metrics" / m) or 0
                                                       for m in ("StayDurationDistribution", "DepartureTimeDistribution", "DailyVisitedLocations"))})
    raise SkippedMetric(f"sparkmobility has no case {name}")


def fm_model_ctx(case: Case, args: argparse.Namespace) -> dict:
    from fastmob.core import FlowDataFrame, Locations

    stage_dir = Path(args.stage_dir)
    reader = __import__("pandas").read_parquet if case.backend == "pandas" else __import__("polars").read_parquet
    tess = reader(model_artifact(stage_dir, "tess", case.order, args.size))
    flows = reader(model_artifact(stage_dir, "flows", case.order, args.size))
    locs = Locations.from_tessellation(tess, tile_id_col="tile_id", lat_col="lat", lng_col="lng")
    return {"locs": locs, "fdf": FlowDataFrame(flows, locations=locs), "rows": df_len(flows)}


def sm_model_ctx(case: Case, args: argparse.Namespace) -> dict:
    import geopandas as gpd
    import h3
    import numpy as np
    import pandas as pd
    from shapely.geometry import Polygon

    stage_dir = Path(args.stage_dir)
    tess = pd.read_parquet(model_artifact(stage_dir, "tess", case.order, args.size))
    fl = pd.read_parquet(model_artifact(stage_dir, "flows", case.order, args.size))
    cells = tess["h3"].tolist()
    lat, lng = np.radians(tess["lat"].to_numpy()), np.radians(tess["lng"].to_numpy())
    o, d = fl["origin"].to_numpy(), fl["destination"].to_numpy()
    a = np.sin((lat[d] - lat[o]) / 2) ** 2 + np.cos(lat[o]) * np.cos(lat[d]) * np.sin((lng[d] - lng[o]) / 2) ** 2
    flow = pd.DataFrame({"origin": [cells[i] for i in o], "destination": [cells[i] for i in d],
                         "flow": fl["flow"].to_numpy(), "distance": 2 * 6371.0 * np.arcsin(np.sqrt(a))})
    rel = pd.DataFrame({"index": cells, "relevance": tess["relevance"].to_numpy()})
    gdf = gpd.GeoDataFrame({"index": cells, "relevance": tess["relevance"].to_numpy(),
                            "total_outflow": tess["tot_outflow"].to_numpy(),
                            "geometry": [Polygon([(lo, la) for la, lo in h3.cell_to_boundary(c)]) for c in cells]},
                           crs="EPSG:4326")
    stays = pd.read_parquet(model_artifact(stage_dir, "stays", case.order, args.size))
    return {"flow": flow, "rel": rel, "gdf": gdf, "model_stays": stays, "rows": len(flow)}


def fm_model_prepare(case: Case, ctx: dict) -> Prepared:
    import pandas as pd
    from fastmob.models import EPR, Gravity

    if case.name == "gravity":
        def run():
            Gravity(gravity_type="globally constrained").fit(ctx["fdf"], relevance_column="relevance")
            return Gravity(gravity_type="singly constrained").generate(
                ctx["locs"], tot_outflows_column="tot_outflow", relevance_column="relevance", out_format="flows", random_state=0)
    else:
        def run():
            return EPR().generate(pd.Timestamp(MODEL_START), pd.Timestamp(MODEL_END), ctx["locs"],
                                  n_agents=MODEL_AGENTS, random_state=0)
    return Prepared(run, summarize=lambda r: {"output_rows": df_len(r)})


def sm_model_prepare(case: Case, ctx: dict) -> Prepared:
    import pandas as pd
    from sparkmobility.models.epr import EPR
    from sparkmobility.models.gravity import Gravity

    if case.name == "gravity":
        def run():
            Gravity(gravity_type="global").fit(ctx["flow"], ctx["rel"], "relevance")
            return Gravity(gravity_type="single").generate(ctx["gdf"], "index", "relevance", "total_outflow", "flows")
    else:
        def run():
            model = EPR()
            model.fit(ctx["model_stays"])
            return model.generate(pd.Timestamp(MODEL_START), pd.Timestamp(MODEL_END), n_agents=MODEL_AGENTS,
                                  random_state=0, show_progress=False)
    return Prepared(run, summarize=lambda r: {"output_rows": df_len(r)})


CASES = (
    "stay_grid",               # GridStayDetection.get_stays(find_home_and_work=False)   | stay_locations
    "stay_grid_home_work",     # GridStayDetection.get_stays(find_home_and_work=True)    | stay_locations + home/work_location
    "stay_cluster_home_work",  # ClusterStayDetection.get_stays                          | stay_locations + cluster + home/work
    "user_selection",          # UserSelection.filter_users                              | number_of_visits + span filter
    "home_work_od",            # GridStayDetection.get_home_work_od_matrix               | home/work -> h3 -> od_matrix
    "od_matrix",               # GridStayDetection.get_od_matrix                         | trajectory_to_od + od_matrix
    "od_flow",                 # MobilityDataset.load_od_flow                            | trajectory_to_od + od_matrix
    "stay_count",              # MobilityDataset.load_stay_count                         | latlng_to_h3 + visits_per_location
    "summarize",               # GridStayDetection.summarize                             | waiting_times + number_of_locations
    "gravity",                 # Gravity.fit + generate                                  | Gravity.fit + generate
    "epr",                     # EPR.fit + generate                                      | EPR.generate (fastmob's EPR has no fit)
    "timegeo",                 # TimeGeo.fit + generate (native C++ binary)              | no analogue
)
MODEL_CASES = {"gravity", "epr"}
NEEDS_STAGE = {"user_selection", "home_work_od", "od_matrix", "od_flow", "stay_count", "summarize"}


# --------------------------------------------------------------------------- child processes
def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.name, args.backend, args.order)
    stage_dir = Path(args.stage_dir)
    load_start = time.perf_counter_ns() if args.child_mode == "run" else None
    try:
        if case.name == "timegeo":
            raise SkippedMetric("no fastmob analogue" if case.library == "fastmob" else
                                "TimeGeo needs the compiled module_2_3_1 binary (Arrow/Parquet/H3 C++ libs); not built on this host")
        stage_dir.mkdir(parents=True, exist_ok=True)
        paths = input_paths(case.order, args.size, stage_dir)
        ctx: dict[str, Any] = {"parquet": paths["parquet"]}
        if case.library == "fastmob" and case.name in MODEL_CASES and args.child_mode != "stage":
            ctx.update(fm_model_ctx(case, args))
            rows = ctx["rows"]
            prepared = fm_model_prepare(case, ctx)
        elif case.library == "sparkmobility" and case.name in MODEL_CASES and args.child_mode != "stage":
            ctx.update(sm_model_ctx(case, args))
            rows = ctx["rows"]
            prepared = sm_model_prepare(case, ctx)
        elif case.library == "fastmob":
            if args.child_mode == "stage":
                traj = load_fastmob_traj(paths["csv"], "pandas")
                from fastmob import preprocessing as P

                stays = P.stay_locations(traj, minutes_for_a_stop=STAY_MINUTES, spatial_radius_km=STAY_RADIUS_KM)
                stays.to_parquet(staged_fm_stays_path(stage_dir, case.order, args.size), index=False)
                write_model_artifacts(stays, stage_dir, case.order, args.size)
                emit_child_result({"status": "ok", "rows": len(stays)})
                return 0
            if case.name in NEEDS_STAGE:
                ctx["stays"] = load_fastmob_stays(staged_fm_stays_path(stage_dir, case.order, args.size), case.backend)
                rows = df_len(ctx["stays"])
            else:
                ctx["traj"] = load_fastmob_traj(paths["csv"], case.backend)
                rows = df_len(ctx["traj"])
            prepared = fm_prepare(case, args, ctx)
        else:
            configure_sparkmobility(args)
            if args.child_mode == "stage":
                from sparkmobility.processing import GridStayDetection

                out = staged_sm_dir(stage_dir, case.order, args.size)
                shutil.rmtree(out, ignore_errors=True)
                GridStayDetection(sm_dataset(paths["parquet"], out)).get_stays(hex_resolution=H3_RES, find_home_and_work=True)
                emit_child_result({"status": "ok", "rows": parquet_rows(out / "StayPointsWithHomeWork")})
                return 0
            ctx["sm_staged"] = staged_sm_dir(stage_dir, case.order, args.size)
            rows = parquet_rows(ctx["sm_staged"] / "StayPointsWithHomeWork") if case.name in NEEDS_STAGE else parquet_rows(paths["parquet"])
            prepared = sm_prepare(case, args, ctx)

        if load_start is not None:
            common_measure.emit_heartbeat("load", (time.perf_counter_ns() - load_start) / 1e9)
        provenance = common_metadata.child_provenance(
            ["fastmob", "polars", "pandas", "numpy"] if case.library == "fastmob" else ["sparkmobility", "pyspark", "pandas", "numpy"]
        )
        if args.child_mode in {"memory", "memory-cold"}:
            if args.child_mode == "memory":
                prepared.reset()
                prepared.run()
            # One measured call (never repeated in-process: the allocator would hide later calls). Spark's memory
            # lives in a JVM grandchild, so it uses the process-tree sampler; fastmob uses the kernel counter.
            prepared.reset()
            measurer = common_measure.measure_tree_peak_rss if case.library == "sparkmobility" else common_measure.measure_peak_rss
            peak = measurer(lambda: prepared.run())
            emit_child_result({"status": "ok", "rows": rows, "memory": peak, "provenance": provenance})
            return 0
        prepared.reset()
        warm_start = time.perf_counter_ns()
        prepared.run()
        warmup = (time.perf_counter_ns() - warm_start) / 1e9
        common_measure.emit_heartbeat("warmup", warmup)
        times: list[float] = []
        result = None
        for _ in range(args.iterations):
            prepared.reset()  # untimed: restores the pre-call state (the protocol's "fresh input")
            start = time.perf_counter_ns()
            result = prepared.run()
            times.append((time.perf_counter_ns() - start) / 1e9)
            common_measure.emit_heartbeat("iteration", times[-1])
        extra = prepared.summarize(result)
        emit_child_result({"status": "ok", "rows": rows, "times_seconds": times, "warmup_seconds": warmup,
                           "iterations_completed": len(times), "fresh_input_per_call": True,
                           "output_digest": common_measure.output_digest(result), "provenance": provenance,
                           "presorted_kwarg": prepared.presorted_kwarg,
                           **common_measure.summarize_times(times), **extra})
        return 0
    except SkippedMetric as exc:
        emit_child_result({"status": "skipped", "reason": str(exc), "rows": 0, "times_seconds": [], "iterations_completed": 0,
                           **summarize_times([])})
        return 0
    except Exception as exc:  # noqa: BLE001
        import traceback

        traceback.print_exc(file=sys.stderr)
        emit_child_result({"status": "error", "reason": f"{type(exc).__name__}: {exc}", "rows": 0, "times_seconds": [],
                           "iterations_completed": 0, **summarize_times([])})
        return 0


# --------------------------------------------------------------------------- parent
def venv_python(library: str) -> Path | None:
    return common_env.resolve_python(library)


def parse_max_rss_kb(stderr: str) -> int | None:
    match = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    return int(match.group(1)) if match else None


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER):])
    return {}


def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace, *, timeout: float | None = None) -> dict[str, Any]:
    python = venv_python(case.library)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "maximum_rss_kb": None, "child": {}}
    java_home = find_java_home() if case.library == "sparkmobility" else None
    if case.library == "sparkmobility" and java_home is None:
        return {"status": "skipped", "reason": JAVA_MISSING_REASON, "maximum_rss_kb": None, "child": {}}
    cmd = [str(TIME_BIN), "-v"] if child_mode == "run" else []
    stage_library = "fastmob" if case.name in MODEL_CASES else case.library
    stage_dir = case_stage_dir(args.stage_dir, stage_library, case.order)
    cmd += [str(python), str(Path(__file__).resolve()), "--child-mode", child_mode,
           "--library", case.library, "--name", case.name, "--iterations", str(args.iterations),
           "--size", str(args.size), "--order", case.order, "--stage-dir", str(stage_dir),
           "--spark-cores", str(args.spark_cores), "--spark-memory-gb", str(args.spark_memory_gb)]
    if case.backend:
        cmd += ["--backend", case.backend]
    env = common_runner.phased_child_env(python, args.threads, child_mode)
    if case.library == "sparkmobility":
        env["JAVA_HOME"] = str(java_home)
        env["PATH"] = f"{java_home}/bin:{env['PATH']}"
    timeout = timeout or args.case_timeout_seconds
    launch_time = time.monotonic()
    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            start_new_session=True, pass_fds=lock_fds())
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()
    wall_elapsed = time.monotonic() - launch_time
    rss = parse_max_rss_kb(stderr)
    child = parse_child_result(stdout)
    if timed_out:
        return {"status": "timeout", "reason": f"case exceeded timeout of {timeout:g} seconds", "maximum_rss_kb": rss,
                "stderr": stderr, "stdout": stdout, "wall_elapsed_seconds": wall_elapsed, "child": child}
    status = child.get("status", "unknown")
    reason = child.get("reason")
    if status == "unknown":
        status, reason = "error", stderr.strip()[-500:] or f"child produced no result (exit {proc.returncode})"
    return {"status": status, "reason": reason, "maximum_rss_kb": rss, "stderr": stderr, "stdout": stdout, "wall_elapsed_seconds": wall_elapsed, "child": child}


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    run = run_timed_child(case, "run", args)
    status = run.get("status")
    child = run.get("child", {})
    result = {
        "library": case.library, "backend": case.backend, "name": case.name, "order": case.order, "size": args.size,
        "pair_first": case.pair_first, "pair_position": case.pair_position,
        "presorted_kwarg": child.get("presorted_kwarg"),
        **common_runner.result_fields(run, {}, threads=args.threads, python=venv_python(case.library)),
        "stderr_tail": run.get("stderr") if status not in ("ok",) else None,
    }
    for key in ("output_rows", "home_users", "work_users", "users_total", "users_kept"):
        if key in child:
            result[key] = child[key]
    avg = result["average_seconds"]
    mem_mb = result["operation_memory_mb"]
    print(f"finished {case.label}: {status} avg={f'{avg:.3f}s' if isinstance(avg, (int, float)) else 'n/a'} "
          f"memory={f'{mem_mb:.1f}MB' if isinstance(mem_mb, (int, float)) else 'n/a'}", flush=True)
    return result


def ensure_stage(library: str, order: str, args: argparse.Namespace) -> bool:
    """Run each library's own stay detection once, unmeasured, for cases that consume stays."""
    stage_dir = case_stage_dir(args.stage_dir, library, order)
    backend = "pandas" if library == "fastmob" else None
    done = (model_artifact(stage_dir, "stays", order, args.size) if library == "fastmob"
            else staged_sm_dir(stage_dir, order, args.size) / "StayPointsWithHomeWork")
    if done.exists() and not args.restage:
        return True
    print(f"staging {library} stays [{order}]", flush=True)
    res = run_timed_child(Case(library, "stage", backend, order), "stage", args, timeout=args.stage_timeout_seconds)
    ok = res.get("status") == "ok" and done.exists()
    if not ok:
        print(f"staging FAILED for {library} [{order}]: {res.get('status')} {res.get('reason')}", flush=True)
    return ok


def build_cases(args: argparse.Namespace) -> list[Case]:
    cases: list[Case] = []
    names = args.names or list(CASES)
    subjects = []
    if "fastmob" in args.case_libraries:
        subjects.extend(("fastmob", backend) for backend in FASTMOB_BACKENDS)
    if "sparkmobility" in args.case_libraries:
        subjects.append(("sparkmobility", None))
    for name in names:
        for library, backend in subjects:
            for order, first, position in common_runner.paired_orders(
                tuple(args.orders), args.pair_seed, "sparkmobility", name, library, backend, args.size, args.threads, args.phase,
            ):
                cases.append(Case(library, name, backend, order, first, position))
    return cases


def should_rerun_status(path: Path, args: argparse.Namespace) -> bool:
    if not args.rerun_statuses or not path.exists():
        return False
    try:
        return json.loads(path.read_text()).get("status") in set(args.rerun_statuses)
    except (OSError, ValueError):
        return True


def list_cases(args: argparse.Namespace) -> list[dict[str, Any]]:
    return [
        common_runner.planned_case(
            args, case, name=case.name, filename=case.checkpoint_name(args.size),
            source=source_input("fastmob" if case.name in MODEL_CASES else case.library, case.order),
            data_order="sorted_file" if case.order == "sorted" else "unsorted_file", size=args.size,
        )
        for case in build_cases(args)
    ]


def run_suite(args: argparse.Namespace) -> int:
    output_dir = Path(args.output_dir)
    ckpt_dir = output_dir / "checkpoints"
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    Path(args.stage_dir).mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    staged_ok: dict[tuple[str, str], bool] = {}
    results = []
    code_hash = common_runner.run_code_hash(Path(__file__))
    for idx, case in enumerate(cases, start=1):
        skip_reason = sparkmobility_skip_reason() if case.library == "sparkmobility" else None
        if skip_reason:
            print(f"skipped {case.label}: {skip_reason}", flush=True)
            results.append({"library": case.library, "backend": case.backend, "name": case.name, "order": case.order,
                            "size": args.size, "status": "skipped", "reason": skip_reason,
                            "average_seconds": None, "operation_memory_mb": None})
            continue
        python = venv_python(case.library)
        env_id = common_metadata.subject_environment_id(case.library, python) if python else "missing"
        data_file = source_input("fastmob" if case.name in MODEL_CASES else case.library, case.order)
        identity = common_runner.checkpoint_identity(
            args, data_file, "sorted_file" if case.order == "sorted" else "unsorted_file", code_hash,
        )
        path = common_runner.checkpoint_path(ckpt_dir, case.library, case.backend, env_id, case.checkpoint_name(args.size))
        old = common_runner.read_checkpoint(path)
        state = common_runner.checkpoint_state(old, identity, args.phase)
        should_rerun = args.rerun or should_rerun_status(path, args)
        if args.phase == "memory" and (state in {"stale", "missing"} or should_rerun):
            continue
        if path.exists() and (state in {"stale", "missing"} or should_rerun):
            archived = common_runner.supersede_checkpoint(path, ckpt_dir)
            print(f"[{idx}/{len(cases)}] archived checkpoint for {case.label}: {archived}", flush=True)
            old = None

        def speed():
            stage_lib = "fastmob" if case.name in MODEL_CASES else case.library
            if case.name in NEEDS_STAGE or case.name in MODEL_CASES:
                key = (stage_lib, case.order)
                for order in args.orders:
                    candidate = (stage_lib, order)
                    if candidate not in staged_ok:
                        staged_ok[candidate] = ensure_stage(stage_lib, order, args)
                if not staged_ok[key]:
                    return {"library": case.library, "backend": case.backend, "name": case.name, "order": case.order,
                            "size": args.size, "status": "error", "reason": "staging of stay-point input failed",
                            "average_seconds": None, "operation_memory_mb": None}
            return measure_case(case, args)

        def memory(mode):
            run = run_timed_child(case, "memory-cold" if mode == "cold" else "memory", args)
            return {**run, "pair_first": case.pair_first, "pair_position": case.pair_position}

        if state == "settled" and not should_rerun:
            result = old
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            result = common_runner.run_case_phases(
                path, {**identity, "env_id": env_id}, args.phase, old=old, speed=speed,
                memory=memory,
            )
        if result is None:
            continue
        results.append(result)
    cpu = detect_cpu_info()
    payload = {"metadata": {"suite": "sparkmobility_benchmarks", "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                            "cpu_model": cpu["model"], "cpu_cores": cpu["cores"], "size": args.size,
                            "iterations": args.iterations, "spark_cores": args.spark_cores,
                            "spark_memory_gb": args.spark_memory_gb, "orders": args.orders,
                            "host": common_metadata.host_provenance(cpu["model"]), "threads": args.threads,
                            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
                            "memory_method": "fastmob: vmhwm_reset; sparkmobility: psutil_tree_peak_over_pre_call "
                                             "(JVM is a grandchild process)"},
               "results": results}
    atomic_write_json(payload, output_dir / "sparkmobility_benchmarks.json")
    write_tables(results, output_dir / "tables")
    print(f"Wrote {output_dir / 'sparkmobility_benchmarks.json'}", flush=True)
    return 0


# --------------------------------------------------------------------------- tables
def fmt_cell(r: dict | None) -> str:
    if not r:
        return "n/a"
    if r.get("status") == "timeout":
        return "timeout"
    if r.get("status") != "ok" or r.get("average_seconds") is None:
        return "n/a"
    mem = r.get("operation_memory_mb")
    return f"{r['average_seconds']:.2f} / {mem:.0f}" if isinstance(mem, (int, float)) else f"{r['average_seconds']:.2f} / n/a"


def fmt_speedup(sm: dict | None, fm: dict | None) -> str:
    if sm and fm and sm.get("status") == "ok" and fm.get("status") == "ok" and fm.get("average_seconds"):
        return f"{sm['average_seconds'] / fm['average_seconds']:.1f}x"
    return "n/a"


def write_tables(results: list[dict], out: Path) -> None:
    import csv

    out.mkdir(parents=True, exist_ok=True)
    idx = {(r["library"], r.get("backend"), r["name"], r["order"]): r for r in results}
    orders = sorted({r["order"] for r in results})
    names = [n for n in CASES if any(r["name"] == n for r in results)]
    header = ["operation", "order", "sparkmobility", "fastmob_pandas", "fastmob_polars", "speedup_pandas", "speedup_polars"]
    rows = []
    for order in orders:
        for n in names:
            sm = idx.get(("sparkmobility", None, n, order))
            fp, fl = idx.get(("fastmob", "pandas", n, order)), idx.get(("fastmob", "polars", n, order))
            rows.append([n, order, fmt_cell(sm), fmt_cell(fp), fmt_cell(fl), fmt_speedup(sm, fp), fmt_speedup(sm, fl)])
    with (out / "sparkmobility_comparison.csv").open("w", newline="") as f:
        csv.writer(f).writerows([header, *rows])
    esc = lambda s: s.replace("_", r"\_")  # noqa: E731
    lines = [r"\begin{table}[t]", r"\centering", r"\small",
             r"\begin{tabular}{llrrrrr}", r"\hline",
             r"Operation & Order & sparkmobility & fastmob (pandas) & fastmob (polars) & Speedup (pd) & Speedup (pl) \\", r"\hline"]
    for r in rows:
        lines.append(" & ".join(esc(c) for c in r) + r" \\")
    lines += [r"\hline", r"\end{tabular}",
              r"\caption{Full GeoLife (24.9M points). Cells: average seconds / peak memory MB; speedup = sparkmobility time over fastmob time; n/a = unsupported or failed.}",
              r"\end{table}"]
    (out / "sparkmobility_comparison.tex").write_text("\n".join(lines) + "\n")


# --------------------------------------------------------------------------- cli
def source_input(library: str, order: str) -> Path:
    if library == "fastmob":
        return SORTED_CSV if order == "sorted" else RAW_CSV
    return SORTED_PQ if order == "sorted" else RAW_PQ


def case_stage_dir(base: Path, library: str, order: str) -> Path:
    digest = common_runner.input_sha256(source_input(library, order))
    return base / (digest[:12] if digest else "input_missing")


def default_stage_dir(output_dir: Path, campaign_root: Path | None = None) -> Path:
    run_root = smoke_root(output_dir) or campaign_root
    if run_root is not None:
        return run_root / "stage" / "sparkmobility"
    return Path(os.environ.get("SPARKMOBILITY_STAGE_DIR") or output_dir / "stage" / "sparkmobility")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common_runner.add_phase_arg(p)
    common_runner.add_pair_arg(p)
    p.add_argument("--child-mode", choices=("run", "memory", "memory-cold", "stage"))
    p.add_argument("--library", choices=LIBRARIES)
    p.add_argument("--name")
    p.add_argument("--backend", choices=FASTMOB_BACKENDS)
    p.add_argument("--order", choices=("raw", "sorted"), default="sorted")
    p.add_argument("--orders", nargs="+", choices=("raw", "sorted"), default=["raw", "sorted"])
    p.add_argument("--names", nargs="+", choices=CASES)
    p.add_argument("--case-libraries", nargs="+", choices=LIBRARIES, default=list(LIBRARIES))
    p.add_argument("--size", type=int, default=FULL_SIZE, help="rows (-1 = full GeoLife)")
    common_runner.add_protocol_args(p)
    p.add_argument("--output-dir", type=Path)
    p.add_argument("--stage-dir", type=Path)
    p.add_argument("--campaign-root", type=Path)
    p.add_argument("--spark-cores", type=int, default=40)
    p.add_argument("--spark-memory-gb", type=int, default=128)
    p.add_argument("--list-cases", action="store_true", help="List case identities as JSON and exit")
    p.add_argument("--case-timeout-seconds", type=float, default=common_runner.DEFAULT_CHILD_TIMEOUT)
    p.add_argument("--stage-timeout-seconds", type=float, default=common_runner.DEFAULT_CHILD_TIMEOUT)
    p.add_argument("--rerun", action="store_true")
    p.add_argument("--restage", action="store_true")
    p.add_argument("--rerun-statuses", nargs="*", default=[])
    p.add_argument("--tables-from", type=Path, help="regenerate tables from an aggregate JSON and exit")
    args = p.parse_args(argv)
    if args.threads == "1":
        args.spark_cores = 1
    here = Path(__file__).resolve().parent
    if args.output_dir is None:
        args.output_dir = here / "results" / (build_env_slug(detect_cpu_info()) + common_runner.threads_suffix(args.threads))
    if args.stage_dir is None:
        args.stage_dir = default_stage_dir(args.output_dir, args.campaign_root)
    elif not args.child_mode and (root := smoke_root(args.output_dir) or smoke_root(args.campaign_root or args.output_dir)):
        if not args.stage_dir.resolve().is_relative_to(root):
            p.error("a G0 stage directory must be inside its results_smoke root")
    return args


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        print(json.dumps(list_cases(args)))
        return 0
    if args.tables_from:
        payload = json.loads(args.tables_from.read_text())
        write_tables(payload["results"], Path(args.output_dir) / "tables")
        return 0
    if args.child_mode:
        return run_child(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
