"""Run individual/collective measures benchmarks with process-level memory measurements.

Self-contained (no cross-repo imports): both ``fastmob_benchmarks/benchmarks``
and ``fastmob/benchmarks`` are top-level packages named ``benchmarks``, and
regular-package resolution silently favors whichever is found first on
sys.path -- see ``../preprocessing/run_table_benchmarks.py``'s module
docstring for the full explanation (same issue, same fix here). All
spec/helper logic that would otherwise be imported from
``benchmarks.individual.speed_suite`` / ``benchmarks.collective.speed_suite``
/ ``benchmarks.utils`` / ``benchmarks.benchmark_env`` is vendored below
instead, mirroring ``../preprocessing/run_table_benchmarks.py`` and
``../mobility_laws/run_table_benchmarks.py``.

Covers the measures split across
``measures_comparable_placeholder.tex`` / ``measures_fastmob_only_placeholder.tex``
/ ``measures_jump_lengths_placeholder.tex`` in this directory. Uses
Brightkite (not GeoLife): these are aggregate per-user/per-location
statistics (radius of gyration, jump lengths, entropy, home/work detection,
visit frequency) -- the class of measure the mobility literature originally
validated on check-in/CDR-style sparse data, not dense continuous GPS, and
Brightkite's ~58k users give collective measures (visits_per_location,
od_matrix, etc.) enough population to be meaningful in a way GeoLife's 182
users would not.

NOT covered here (deliberately deferred, not silently dropped -- see
``measures_notes.md``): ``jump_lengths_road``/``radius_of_gyration_road``
(need a road network matching Brightkite's geography; the only OSM extract
in this repo, ``data/beijing-260805.osm.pbf``, doesn't), ``build_stvd``/
``interest_network`` (need a Staypoints/Locations pipeline built on top of
Brightkite first). ``jump_lengths`` itself is covered here for fastmob/skmob/
movingpandas/ptrail/HuMobi but its MoveTK cell reuses
``../jump_lengths/movetk_cpp``'s existing binary rather than duplicating it.
"""

from __future__ import annotations

import argparse
import csv
import importlib
import inspect
import json
import os
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_PATH = REPO_ROOT / "data" / "brightkite_sorted_4M.csv"
TIME_BIN = Path("/usr/bin/time")
RESULT_MARKER = "__FASTMOB_MEASURES_BENCH_RESULT__="

FASTMOB_BACKENDS = ("pandas", "polars")
LIBRARIES = (
    "fastmob",
    "skmob",
    "humobi",
    "movingpandas",
    "ptrail",
    "trackintel",
    "tracktable",
    "transbigdata",
    "pymove",
)
DEFAULT_SIZE = 4_000_000


# --------------------------------------------------------------------------
# Self-contained helpers (see ../preprocessing/run_table_benchmarks.py)
# --------------------------------------------------------------------------


def size_label(size: int) -> str:
    if size >= 1_000_000 and size % 1_000_000 == 0:
        return f"{size // 1_000_000}M"
    if size >= 1_000 and size % 1_000 == 0:
        return f"{size // 1_000}k"
    return str(size)


def summarize_times(times: list[float]) -> dict[str, float | None]:
    if not times:
        return {"average_seconds": None, "minimum_seconds": None}
    return {"average_seconds": sum(times) / len(times), "minimum_seconds": min(times)}


def write_json(payload: dict[str, Any], output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    return output_path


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
        return {"model": platform.machine() or "unknown", "cores": os.cpu_count() or 1, "vendor_slug": "unknown"}
    model = ""
    for line in text.splitlines():
        if re.match(r"model name\s*:", line, re.IGNORECASE):
            model = line.split(":", 1)[1].strip()
            break
    if not model:
        model = platform.machine() or "unknown"
    cores = text.count("\nprocessor\t:") + (1 if text.startswith("processor\t:") else 0) or (os.cpu_count() or 1)
    vendor_slug = "intel" if "intel" in model.lower() else "amd" if "amd" in model.lower() else "unknown"
    return {"model": model, "cores": cores, "vendor_slug": vendor_slug}


def build_env_slug(cpu_info: dict[str, Any]) -> str:
    normalized = re.sub(r"\(R\)|\(TM\)|\(C\)", "", cpu_info["model"], flags=re.IGNORECASE)
    normalized = re.sub(r"@\s*[\d.]+\s*GHz", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"\b(cpu|processor|\d+-core)\b", "", normalized, flags=re.IGNORECASE)
    normalized = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower()
    normalized = re.sub(r"_+", "_", normalized)[:40]
    return f"py{sys.version_info.major}{sys.version_info.minor}_{normalized}_{cpu_info['cores']}c"


def get_default_output_dir() -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(detect_cpu_info())


def call_benchmark_func(func: Callable[..., Any], input_value: Any, kwargs: dict[str, Any]) -> Any:
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        warnings.simplefilter("ignore", UserWarning)
        if isinstance(input_value, tuple):
            return func(*input_value, **kwargs)
        return func(input_value, **kwargs)


# --------------------------------------------------------------------------
# Measure spec table
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class MeasureSpec:
    name: str
    fastmob_module_path: str
    func_name: str
    kwargs: dict[str, Any] = field(default_factory=dict)
    input_kind: str = "trajectory"  # trajectory | visits | collective | od | od_precomputed
    skmob_module_path: str | None = None  # None = no analogue; sentinel suffix no_*_analogue also = no analogue
    skmob_func_name: str | None = None


INDIVIDUAL_METRICS: tuple[MeasureSpec, ...] = (
    MeasureSpec("distance_straight_line", "fastmob.measures.individual", "distance_straight_line", {}, "trajectory", "skmob.measures.individual", "distance_straight_line"),
    MeasureSpec("home_location", "fastmob.measures.individual", "home_location", {}, "trajectory", "skmob.measures.individual", "home_location"),
    MeasureSpec("work_location", "fastmob.measures.individual", "work_location", {}, "trajectory", None, None),
    MeasureSpec("jump_lengths", "fastmob.measures.individual", "jump_lengths", {"merge": False}, "trajectory", "skmob.measures.individual", "jump_lengths"),
    MeasureSpec("k_radius_of_gyration", "fastmob.measures.individual", "k_radius_of_gyration", {"k": 2}, "trajectory", "skmob.measures.individual", "k_radius_of_gyration"),
    MeasureSpec("radius_of_gyration", "fastmob.measures.individual", "radius_of_gyration", {}, "trajectory", "skmob.measures.individual", "radius_of_gyration"),
    MeasureSpec("max_distance_from_home", "fastmob.measures.individual", "max_distance_from_home", {}, "trajectory", "skmob.measures.individual", "max_distance_from_home"),
    MeasureSpec("maximum_distance", "fastmob.measures.individual", "maximum_distance", {}, "trajectory", "skmob.measures.individual", "maximum_distance"),
    MeasureSpec("number_of_locations", "fastmob.measures.individual", "number_of_locations", {}, "trajectory", "skmob.measures.individual", "number_of_locations"),
    MeasureSpec("number_of_visits", "fastmob.measures.individual", "number_of_visits", {}, "trajectory", "skmob.measures.individual", "number_of_visits"),
    MeasureSpec("waiting_times", "fastmob.measures.individual", "waiting_times", {"merge": False}, "trajectory", "skmob.measures.individual", "waiting_times"),
    MeasureSpec("random_entropy", "fastmob.measures.individual", "random_entropy", {}, "trajectory", "skmob.measures.individual", "random_entropy"),
    MeasureSpec("real_entropy", "fastmob.measures.individual", "real_entropy", {}, "visits", "skmob.measures.individual", "real_entropy"),
    MeasureSpec("uncorrelated_entropy", "fastmob.measures.individual", "uncorrelated_entropy", {}, "trajectory", "skmob.measures.individual", "uncorrelated_entropy"),
    MeasureSpec("trajectory_entropy", "fastmob.measures.individual.entropy", "trajectory_entropy", {}, "visits", None, None),
    MeasureSpec("trajectory_predictability", "fastmob.measures.individual.entropy", "trajectory_predictability", {}, "visits", None, None),
    MeasureSpec("location_frequency", "fastmob.measures.individual", "location_frequency", {}, "trajectory", "skmob.measures.individual", "location_frequency"),
    MeasureSpec("frequency_rank", "fastmob.measures.individual", "frequency_rank", {}, "trajectory", "skmob.measures.individual", "frequency_rank"),
    MeasureSpec("recency_rank", "fastmob.measures.individual", "recency_rank", {}, "trajectory", "skmob.measures.individual", "recency_rank"),
    MeasureSpec("individual_mobility_network", "fastmob.measures.individual", "individual_mobility_network", {}, "trajectory", "skmob.measures.individual", "individual_mobility_network"),
    MeasureSpec("diversity", "fastmob.measures.individual", "diversity", {}, "visits", None, None),
    MeasureSpec("regularity", "fastmob.measures.individual", "regularity", {}, "visits", None, None),
    MeasureSpec("exploration_profiling", "fastmob.measures.individual", "exploration_profiling", {}, "visits", None, None),
    MeasureSpec("intermittance_and_degree_of_return", "fastmob.measures.individual", "intermittance_and_degree_of_return", {}, "visits", None, None),
    MeasureSpec("compute_profiles", "fastmob.measures.individual", "compute_profiles", {}, "visits", None, None),
    MeasureSpec("activity_transition_matrix", "fastmob.measures.individual.activity", "activity_transition_matrix", {"activity_col": "purpose"}, "visits", None, None),
    MeasureSpec("daily_activity_distribution", "fastmob.measures.individual.activity", "daily_activity_distribution", {}, "visits", None, None),
    MeasureSpec("visit_purpose_distribution", "fastmob.measures.individual.activity", "visit_purpose_distribution", {"activity_col": "purpose"}, "visits", None, None),
)

COLLECTIVE_METRICS: tuple[MeasureSpec, ...] = (
    MeasureSpec("mean_square_displacement", "fastmob.measures.collective", "mean_square_displacement", {}, "collective", "skmob.measures.collective", "mean_square_displacement"),
    MeasureSpec("visits_per_location", "fastmob.measures.collective", "visits_per_location", {}, "collective", "skmob.measures.collective", "visits_per_location"),
    MeasureSpec("homes_per_location", "fastmob.measures.collective", "homes_per_location", {}, "collective", "skmob.measures.collective", "homes_per_location"),
    MeasureSpec("visits_per_time_unit", "fastmob.measures.collective", "visits_per_time_unit", {}, "collective", "skmob.measures.collective", "visits_per_time_unit"),
    MeasureSpec("random_location_entropy", "fastmob.measures.collective", "random_location_entropy", {}, "collective", "skmob.measures.collective", "random_location_entropy"),
    MeasureSpec("uncorrelated_location_entropy", "fastmob.measures.collective", "uncorrelated_location_entropy", {}, "collective", "skmob.measures.collective", "uncorrelated_location_entropy"),
    MeasureSpec("od_matrix", "fastmob.measures.collective.od", "od_matrix", {}, "od", None, None),
    MeasureSpec("od_metrics_per_area", "fastmob.measures.collective.od", "od_metrics_per_area", {}, "od_precomputed", None, None),
    MeasureSpec("mean_area_volume", "fastmob.measures.collective.stvd", "mean_area_volume", {}, "collective", None, None),
)

JUMP_LENGTHS_ONLY: tuple[MeasureSpec, ...] = ()  # jump_lengths lives in INDIVIDUAL_METRICS; MoveTK handled separately

ALL_METRICS: tuple[MeasureSpec, ...] = INDIVIDUAL_METRICS + COLLECTIVE_METRICS


def find_spec(name: str) -> MeasureSpec:
    for spec in ALL_METRICS:
        if spec.name == name:
            return spec
    raise ValueError(f"Unknown measure: {name}")


# --------------------------------------------------------------------------
# Comparison-library availability (derived from measures_notes.md's research)
# --------------------------------------------------------------------------

# library -> set of measure names it has a real analogue for (beyond skmob,
# which is driven by MeasureSpec.skmob_module_path directly).
HUMOBI_MEASURES = {
    "jump_lengths", "radius_of_gyration", "number_of_locations", "waiting_times",
    "random_entropy", "real_entropy", "uncorrelated_entropy", "trajectory_predictability",
    "location_frequency", "regularity", "mean_square_displacement", "visits_per_location",
    "od_matrix",
}
MOVINGPANDAS_MEASURES = {"distance_straight_line", "jump_lengths", "radius_of_gyration", "waiting_times", "maximum_distance"}
PTRAIL_MEASURES = {"distance_straight_line", "jump_lengths", "number_of_locations"}
TRACKINTEL_MEASURES = {"jump_lengths", "radius_of_gyration", "work_location"}
TRACKTABLE_MEASURES = {"distance_straight_line", "jump_lengths", "radius_of_gyration"}
TRANSBIGDATA_MEASURES = {"home_location", "work_location", "jump_lengths", "trajectory_entropy", "od_matrix"}
PYMOVE_MEASURES: set[str] = set()  # PyMove's only "home"-related function (join_with_home_by_id) requires
# pre-known home coordinates as input -- it joins/labels, it doesn't detect. No genuine home_location analogue.


def comparison_libraries(name: str) -> list[str]:
    spec = find_spec(name)
    libs = []
    if spec.skmob_module_path:
        libs.append("skmob")
    if name in HUMOBI_MEASURES:
        libs.append("humobi")
    if name in MOVINGPANDAS_MEASURES:
        libs.append("movingpandas")
    if name in PTRAIL_MEASURES:
        libs.append("ptrail")
    if name in TRACKINTEL_MEASURES:
        libs.append("trackintel")
    if name in TRACKTABLE_MEASURES:
        libs.append("tracktable")
    if name in TRANSBIGDATA_MEASURES:
        libs.append("transbigdata")
    if name in PYMOVE_MEASURES:
        libs.append("pymove")
    return libs


@dataclass(frozen=True)
class Case:
    library: str
    name: str
    backend: str | None = None
    # "raw" = genuinely unsorted input data, no presorted kwarg (paper_table.tex
    # "Indexed"); "sorted" = genuinely pre-sorted input data, presorted=True
    # passed to fastmob ops whose signature supports it ("Presorted"). Both
    # libraries' data path must vary with order -- see CLAUDE.md's
    # "Indexed vs Presorted must use genuinely different data ordering" note.
    order: str = "raw"

    @property
    def label(self) -> str:
        parts = ["measures", self.library]
        if self.backend:
            parts.append(self.backend)
        parts.append(self.name)
        if self.order == "sorted":
            parts.append("sorted")
        return "_".join(parts)

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


class SkippedMetric(Exception):
    pass


# --------------------------------------------------------------------------
# Data loading (Brightkite, self-contained)
# --------------------------------------------------------------------------

BRIGHTKITE_COLUMNS = ["user", "check-in_time", "latitude", "longitude", "location_id"]

# GeoLife's prepared CSVs (see ../trajectory_hierarchy/prepare_data.py) carry
# only user/check-in_time/latitude/longitude -- no location_id, since GeoLife
# is dense continuous GPS rather than check-ins at named venues. Synthesize
# one via coarse grid-rounding so every downstream function here (which all
# assume a location_id column exists, Brightkite-style) works unmodified.
# Mirrors ../preprocessing/run_table_benchmarks.py's
# add_synthetic_location_id_{pandas,polars} (same precision, so a location_id
# derived here and one derived there agree on the same GeoLife input).
LOCATION_ID_PRECISION = 3


def load_brightkite_pandas(data_path: Path, size: int) -> Any:
    import pandas as pd

    df = pd.read_csv(data_path, nrows=size)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"], errors="coerce")
    if "location_id" not in df.columns:
        df["location_id"] = (
            df["latitude"].round(LOCATION_ID_PRECISION).astype(str) + "_" + df["longitude"].round(LOCATION_ID_PRECISION).astype(str)
        )
    return df


def load_brightkite_polars(data_path: Path, size: int) -> Any:
    import polars as pl

    df = pl.read_csv(data_path, n_rows=size, try_parse_dates=True)
    if "location_id" not in df.columns:
        df = df.with_columns(
            (pl.col("latitude").round(LOCATION_ID_PRECISION).cast(pl.Utf8) + "_" + pl.col("longitude").round(LOCATION_ID_PRECISION).cast(pl.Utf8)).alias(
                "location_id"
            )
        )
    return df


def make_visit_input(df: Any, *, with_purpose: bool = True) -> Any:
    """Visit-like frame for input_kind='visits' -- ports fastmob's own
    ``benchmarks/individual/speed_suite.py::make_visit_input`` (vendored,
    not imported, per this module's docstring)."""
    import pandas as pd

    is_polars = df.__class__.__module__.startswith("polars")
    pdf = df.to_pandas() if is_polars else df.copy()
    visits = pdf.rename(columns={"user": "user_id", "check-in_time": "start_timestamp", "location_id": "location_id"})
    visits["start_timestamp"] = pd.to_datetime(visits["start_timestamp"], errors="coerce")
    visits["datetime"] = visits["start_timestamp"]
    visits["end_timestamp"] = visits["start_timestamp"] + pd.Timedelta(minutes=30)
    visits["area"] = visits["location_id"].astype(str)
    if with_purpose:
        purpose_codes = pd.factorize(visits["location_id"], sort=False)[0] % 8
        visits["purpose"] = [f"ACTIVITY_{code}" for code in purpose_codes]
    visits = visits.sort_values(["user_id", "start_timestamp"], kind="mergesort").reset_index(drop=True)
    if is_polars:
        import polars as pl

        return pl.from_pandas(visits)
    return visits


def make_od_input(df: Any, *, precomputed: bool = False) -> Any:
    """Ports fastmob's own ``benchmarks/collective/speed_suite.py::make_od_input``."""
    visits = make_visit_input(df, with_purpose=False)
    is_polars = visits.__class__.__module__.startswith("polars")
    pdf = visits.to_pandas() if is_polars else visits.copy()
    pdf["origin_area"] = pdf["area"]
    pdf["destination_area"] = pdf.groupby("user_id", sort=False)["area"].shift(-1).fillna(pdf["area"])
    od = pdf[["origin_area", "destination_area"]]
    if precomputed:
        od = od.groupby(["origin_area", "destination_area"], as_index=False).size().rename(columns={"size": "count"})
    if is_polars:
        import polars as pl

        return pl.from_pandas(od)
    return od


def load_case_input(case: Case, data_path: Path, size: int) -> Any:
    spec = find_spec(case.name)
    backend = case.backend or "pandas"

    if case.library == "fastmob":
        raw = load_brightkite_polars(data_path, size) if backend == "polars" else load_brightkite_pandas(data_path, size)
        if spec.input_kind == "visits":
            return make_visit_input(raw)
        if spec.input_kind == "collective":
            return make_visit_input(raw, with_purpose=False)
        if spec.input_kind == "od":
            return make_od_input(raw, precomputed=False)
        if spec.input_kind == "od_precomputed":
            return make_od_input(raw, precomputed=True)
        return raw

    # Comparison libraries always get the raw pandas trajectory or a
    # library-specific transform; each dispatcher below handles its own
    # input construction from the raw pandas frame for full control.
    raw = load_brightkite_pandas(data_path, size)
    return raw


def case_input_rows(case: Case, input_value: Any) -> int:
    if isinstance(input_value, tuple):
        return sum(len(v) for v in input_value)
    return len(input_value)


# --------------------------------------------------------------------------
# Callable resolution per library
# --------------------------------------------------------------------------


def patch_numpy_nan_for_skmob() -> None:
    try:
        import numpy as np
    except Exception:  # noqa: BLE001
        return
    if not hasattr(np, "NaN"):
        np.NaN = np.nan  # type: ignore[attr-defined]


def import_fastmob_metric(spec: MeasureSpec) -> Callable[..., Any]:
    module = importlib.import_module(spec.fastmob_module_path)
    return getattr(module, spec.func_name)


def import_skmob_metric(spec: MeasureSpec) -> Callable[..., Any]:
    if not spec.skmob_module_path:
        raise SkippedMetric("no skmob analogue")
    patch_numpy_nan_for_skmob()
    try:
        module = importlib.import_module(spec.skmob_module_path)
        return getattr(module, spec.skmob_func_name)
    except Exception as exc:
        raise SkippedMetric(f"skmob import failed: {exc}") from exc


def make_skmob_tdf(raw_df: Any) -> Any:
    import skmob

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    df = df[df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)].reset_index(drop=True)
    return skmob.TrajDataFrame(df, latitude="latitude", longitude="longitude", datetime="check-in_time", user_id="user")


def skmob_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    func = import_skmob_metric(spec)
    kwargs = dict(spec.kwargs)
    try:
        sig = inspect.signature(func)
        if "show_progress" in sig.parameters:
            kwargs.setdefault("show_progress", False)
    except (TypeError, ValueError):
        pass
    tdf = make_skmob_tdf(raw_df)
    return func, kwargs, tdf


def _patch_humobi_trajectories_frame_for_dissolve() -> None:
    """geopandas>=1.0's GeoDataFrame.dissolve() constructs its result via
    ``type(self)(g, geometry=<col>, crs=self.crs)`` -- the same signature as
    plain ``GeoDataFrame.__init__``. HuMobi's ``TrajectoriesFrame.__init__``
    only accepts ``(data, params={})`` and has no ``geometry``/``crs`` kwargs,
    so any HuMobi measure that goes through ``dissolve()`` (e.g.
    ``radius_of_gyration``'s ``center_of_mass()``) raises
    ``TypeError: TrajectoriesFrame.__init__() got an unexpected keyword
    argument 'geometry'`` on the installed geopandas version -- a real
    version-compatibility gap between the two libraries, not a data issue
    (reproduces even at 5000 rows). Patched here rather than skipped: when
    called with the dissolve() shape, delegate straight to
    ``geopandas.GeoDataFrame.__init__``; the normal ``TrajectoriesFrame(df,
    {"crs": ...})`` construction path used everywhere else in this dispatcher
    is untouched.
    """
    import geopandas as gpd
    from humobi.structures.trajectory import TrajectoriesFrame

    if getattr(TrajectoriesFrame, "_dissolve_compat_patched", False):
        return
    original_init = TrajectoriesFrame.__init__

    def patched_init(self: Any, data: Any = None, params: Any = None, geometry: Any = None, crs: Any = None) -> None:
        if geometry is not None or crs is not None:
            gpd.GeoDataFrame.__init__(self, data, geometry=geometry, crs=crs)
            self._crs = crs
            self._geom_cols = None
            return
        original_init(self, data, params if params is not None else {})

    TrajectoriesFrame.__init__ = patched_init
    TrajectoriesFrame._dissolve_compat_patched = True


def humobi_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import humobi.measures.collective as hcol
    import humobi.measures.individual as hind
    from humobi.structures.trajectory import TrajectoriesFrame

    _patch_humobi_trajectories_frame_for_dissolve()

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).rename(
        columns={"user": "user_id", "check-in_time": "datetime", "latitude": "lat", "longitude": "lon"}
    )
    import pandas as pd

    df["labels"] = pd.factorize(df["location_id"], sort=False)[0]
    tf = TrajectoriesFrame(df, {"crs": 4326})

    name = spec.name
    if name == "jump_lengths":
        return hind.jump_lengths, {}, tf
    if name == "radius_of_gyration":
        return hind.radius_of_gyration, {"time_evolution": False}, tf
    if name == "number_of_locations":
        return hind.num_of_distinct_locations, {}, tf
    if name == "waiting_times":
        return hind.waiting_times, {}, tf
    if name == "random_entropy":
        return hind.random_entropy, {}, tf
    if name == "real_entropy":
        return hind.real_entropy, {}, tf
    if name == "uncorrelated_entropy":
        return hind.unc_entropy, {}, tf
    if name == "trajectory_predictability":
        return hind.real_predictability, {}, tf
    if name == "location_frequency":
        return hind.visitation_frequency, {}, tf
    if name == "regularity":
        return hind.regularity, {}, tf
    if name == "mean_square_displacement":
        return hind.mean_square_displacement, {}, tf
    if name == "visits_per_location":
        return hcol.dist_travelling_distance, {}, tf
    if name == "od_matrix":
        return hcol.flows, {}, tf
    raise SkippedMetric("no humobi analogue wired")


def movingpandas_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import geopandas as gpd
    import movingpandas as mpd
    import pandas as pd

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    df = df[df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)].reset_index(drop=True)
    gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df["longitude"], df["latitude"]), crs="EPSG:4326")
    gdf["check-in_time"] = pd.to_datetime(gdf["check-in_time"])
    gdf = gdf.set_index("check-in_time")
    tc = mpd.TrajectoryCollection(gdf, traj_id_col="user")

    name = spec.name
    if name == "distance_straight_line":
        return lambda t, **kw: t.add_distance(**kw), {"overwrite": True, "units": "km"}, tc
    if name == "jump_lengths":
        return lambda t, **kw: t.add_distance(**kw), {"overwrite": True, "units": "km"}, tc
    if name == "waiting_times":
        return lambda t, **kw: t.add_timedelta(**kw), {"overwrite": True}, tc
    if name == "maximum_distance":
        return lambda t, **kw: t.add_distance(**kw), {"overwrite": True, "units": "km"}, tc
    if name == "radius_of_gyration":

        def custom_radius_of_gyration(traj_collection: Any) -> list[float]:
            import math

            results = []
            for traj in traj_collection.trajectories:
                coords = [(pt.y, pt.x) for pt in traj.df.geometry]
                if not coords:
                    results.append(math.nan)
                    continue
                clat = sum(c[0] for c in coords) / len(coords)
                clng = sum(c[1] for c in coords) / len(coords)
                sq = [(c[0] - clat) ** 2 + (c[1] - clng) ** 2 for c in coords]
                results.append(math.sqrt(sum(sq) / len(sq)))
            return results

        return custom_radius_of_gyration, {}, tc
    raise SkippedMetric("no movingpandas analogue wired")


def _ptrail_patched_distance_from_start_helper(dataframe: Any) -> Any:
    """Module-level (not nested) so ``multiprocessing.Pool.map`` can pickle
    it by reference -- see ``_patch_ptrail_distance_from_start_helper``'s
    docstring for why this patch exists."""
    import numpy as np
    import pandas as pd
    from ptrail.utilities import constants as const
    from ptrail.utilities.DistanceCalculator import FormulaLog as calc

    dataframe = dataframe.reset_index().set_index(const.TRAJECTORY_ID)
    ids_ = dataframe.index.unique()
    for val in ids_:
        curr_lat = dataframe.at[val, const.LAT]
        curr_lon = dataframe.at[val, const.LONG]
        size_id = curr_lat.size
        start_lat = pd.Series(np.full(
            size_id, curr_lat.iloc[0] if type(curr_lat) is not np.float64 else curr_lat)).shift(1)
        start_lon = pd.Series(np.full(
            size_id, curr_lon.iloc[0] if type(curr_lat) is not np.float64 else curr_lat)).shift(1)
        if size_id <= 1:
            dataframe.at[val, "Distance_from_start"] = np.nan
        else:
            dataframe.at[val, "Distance_from_start"] = calc.haversine_distance(start_lat, start_lon, curr_lat, curr_lon)
    return dataframe.reset_index()


def _patch_ptrail_distance_from_start_helper() -> None:
    """``Helpers.distance_from_start_helper`` (used by
    ``create_distance_from_start_column``) does ``curr_lat[0]`` to grab a
    trajectory's first lat/lon, intending positional access -- but
    ``dataframe.at[val, LAT]`` returns a Series indexed by whatever survived
    the earlier ``reset_index()``/``set_index(TRAJECTORY_ID)`` (not a plain
    RangeIndex), so pandas treats ``[0]`` as a label lookup and raises
    ``KeyError: 0`` whenever no row happens to carry index label 0 -- a real
    ptrail bug (reproduces even at 5000 rows, independent of scale), not a
    data issue. Patched here with the one-line fix (``curr_lat.iloc[0]``
    instead of ``curr_lat[0]``) rather than skipped: the surrounding
    haversine-from-start computation is otherwise untouched, so this
    measures the real ptrail algorithm, just without the indexing bug. Above
    4M rows, ``create_distance_from_start_column`` routes through
    ``multiprocessing.Pool.map``, which pickles the target function by
    module-level reference -- a nested/closure replacement isn't picklable,
    hence ``_ptrail_patched_distance_from_start_helper`` living at module
    scope instead of inside this function.
    """
    from ptrail.features.helper_functions import Helpers

    if getattr(Helpers, "_distance_from_start_patched", False):
        return
    Helpers.distance_from_start_helper = staticmethod(_ptrail_patched_distance_from_start_helper)
    Helpers._distance_from_start_patched = True


def ptrail_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    from ptrail.core.TrajectoryDF import PTRAILDataFrame
    from ptrail.features.kinematic_features import KinematicFeatures

    _patch_ptrail_distance_from_start_helper()

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    if df["check-in_time"].dt.tz is not None:
        df["check-in_time"] = df["check-in_time"].dt.tz_localize(None)
    tdf = PTRAILDataFrame(df, latitude="latitude", longitude="longitude", datetime="check-in_time", traj_id="user")

    name = spec.name
    if name == "distance_straight_line":
        return KinematicFeatures.create_distance_from_start_column, {}, tdf
    if name == "jump_lengths":
        return KinematicFeatures.create_distance_column, {}, tdf
    if name == "number_of_locations":
        return KinematicFeatures.get_number_of_locations, {}, tdf
    raise SkippedMetric("no ptrail analogue wired")


def trackintel_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import trackintel as ti

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    df = df.rename(columns={"user": "user_id", "check-in_time": "tracked_at", "latitude": "latitude", "longitude": "longitude"})
    import geopandas as gpd

    gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df["longitude"], df["latitude"]), crs="EPSG:4326")
    pfs = ti.Positionfixes(gdf)

    name = spec.name
    if name in {"jump_lengths", "radius_of_gyration", "work_location"}:
        pfs2, sp = pfs.as_positionfixes.generate_staypoints(method="sliding", dist_threshold=200, time_threshold=20.0)
        if name == "jump_lengths":
            return ti.geogr.calculate_distance_matrix, {"dist_metric": "haversine"}, sp
        if name == "radius_of_gyration":
            return ti.analysis.metrics.radius_gyration, {}, sp
        if name == "work_location":
            sp2, _locs = sp.as_staypoints.generate_locations(method="dbscan", epsilon=200, num_samples=1)
            sp3 = sp2.as_staypoints.create_activity_flag()
            return ti.analysis.osna_method, {}, sp3
    raise SkippedMetric("no trackintel analogue wired")


def _tracktable_build_trajectories(df: Any) -> list[Any]:
    from tracktable.domain.terrestrial import Trajectory, TrajectoryPoint

    trajectories = []
    for uid, group in df.groupby("user", sort=False):
        points = []
        for row in group.itertuples(index=False):
            p = TrajectoryPoint()
            p[0], p[1] = row.longitude, row.latitude
            p.timestamp = row.ts.to_pydatetime()
            p.object_id = str(uid)
            points.append(p)
        if len(points) >= 2:
            trajectories.append(Trajectory.from_position_list(points))
    return trajectories


def _tracktable_distance_straight_line(df: Any, **_kw: Any) -> Any:
    from tracktable.core import geomath

    return [geomath.end_to_end_distance(t) for t in _tracktable_build_trajectories(df)]


def _tracktable_jump_lengths(df: Any, **_kw: Any) -> Any:
    from tracktable.core import geomath

    out = []
    for t in _tracktable_build_trajectories(df):
        for i in range(len(t) - 1):
            out.append(geomath.distance(t[i], t[i + 1]))
    return out


def _tracktable_radius_of_gyration(df: Any, **_kw: Any) -> Any:
    from tracktable.core import geomath

    return [geomath.radius_of_gyration(t) for t in _tracktable_build_trajectories(df)]


def tracktable_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import pandas as pd

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    df["ts"] = pd.to_datetime(df["check-in_time"], utc=True)
    df = df.sort_values(["user", "ts"], kind="mergesort")

    name = spec.name
    if name == "distance_straight_line":
        return _tracktable_distance_straight_line, {}, df
    if name == "jump_lengths":
        return _tracktable_jump_lengths, {}, df
    if name == "radius_of_gyration":
        return _tracktable_radius_of_gyration, {}, df
    raise SkippedMetric("no tracktable analogue wired")


def _tbd_jump_lengths(df: Any, **_kw: Any) -> Any:
    import transbigdata as tbd

    sorted_df = df.sort_values(["user", "check-in_time"])
    lon2 = sorted_df.groupby("user")["longitude"].shift(-1)
    lat2 = sorted_df.groupby("user")["latitude"].shift(-1)
    return tbd.getdistance(sorted_df["longitude"], sorted_df["latitude"], lon2, lat2)


def _tbd_od_matrix(df: Any, **_kw: Any) -> Any:
    import transbigdata as tbd

    sorted_df = df.sort_values(["user", "check-in_time"])
    elon = sorted_df.groupby("user")["longitude"].shift(-1)
    elat = sorted_df.groupby("user")["latitude"].shift(-1)
    oddata = sorted_df.assign(slon=sorted_df["longitude"], slat=sorted_df["latitude"], elon=elon, elat=elat)
    oddata = oddata.dropna(subset=["elon", "elat"])
    bounds = [oddata["slon"].min(), oddata["slat"].min(), oddata["slon"].max(), oddata["slat"].max()]
    params = tbd.area_to_params(bounds, accuracy=500)
    return tbd.odagg_grid(oddata, params)


def _tbd_trajectory_entropy(df: Any, **_kw: Any) -> Any:
    import transbigdata as tbd

    return [tbd.entropy(group["location_id"].tolist()) for _uid, group in df.groupby("user", sort=False)]


def transbigdata_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import transbigdata as tbd

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).copy()
    # Brightkite has a small number of out-of-range coordinates (e.g. lat < -90);
    # tbd.area_to_params (used by od_matrix) validates bounds strictly and raises on them.
    df = df[df["latitude"].abs() <= 90]
    df = df[df["longitude"].abs() <= 180]
    if df["check-in_time"].dt.tz is not None:
        df["check-in_time"] = df["check-in_time"].dt.tz_localize(None)
    df["stime"] = df["check-in_time"]
    df["etime"] = df["check-in_time"]

    name = spec.name
    if name == "home_location":
        return tbd.mobile_identify_home, {"col": ["user", "stime", "etime", "longitude", "latitude"]}, df
    if name == "work_location":
        return tbd.mobile_identify_work, {"col": ["user", "stime", "etime", "longitude", "latitude"]}, df
    if name == "jump_lengths":
        return _tbd_jump_lengths, {}, df
    if name == "od_matrix":
        return _tbd_od_matrix, {}, df
    if name == "trajectory_entropy":
        return _tbd_trajectory_entropy, {}, df
    raise SkippedMetric("no transbigdata analogue wired")


def pymove_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    raise SkippedMetric("no pymove analogue: join_with_home_by_id requires pre-known home coordinates")


LIBRARY_DISPATCH: dict[str, Callable[[MeasureSpec, Any], tuple[Callable[..., Any], dict[str, Any], Any]]] = {
    "skmob": skmob_callable_for_spec,
    "humobi": humobi_callable_for_spec,
    "movingpandas": movingpandas_callable_for_spec,
    "ptrail": ptrail_callable_for_spec,
    "trackintel": trackintel_callable_for_spec,
    "tracktable": tracktable_callable_for_spec,
    "transbigdata": transbigdata_callable_for_spec,
    "pymove": pymove_callable_for_spec,
}


# --------------------------------------------------------------------------
# Child process execution
# --------------------------------------------------------------------------


def memray_peak_mb(func: Callable[[], Any]) -> float:
    """Peak heap (MB) for a single call, sampled inside this process via memray.

    Unlike the ``gnu_time_max_rss_minus_load_only_baseline`` method (two
    separate subprocesses, gross RSS minus a load-only baseline RSS), this
    needs no baseline subtraction at all: memray's Tracker only records
    allocations made inside the ``with`` block, so whatever was loaded before
    entering it (input dataframes, imports) is already excluded by
    construction. See CLAUDE.md / paper_table_notes.md's "Known methodology
    weakness" section for why the subtraction approach can artifact to
    exactly 100% or 0%.
    """
    import tempfile

    import memray

    with tempfile.NamedTemporaryFile(suffix=".bin", delete=False) as f:
        memray_path = f.name
    os.unlink(memray_path)
    try:
        with memray.Tracker(memray_path, native_traces=False):
            func()
        reader = memray.FileReader(memray_path)
        peak_bytes = sum(r.size for r in reader.get_high_watermark_allocation_records(merge_threads=True))
        return peak_bytes / (1024 * 1024)
    finally:
        try:
            os.unlink(memray_path)
        except OSError:
            pass


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.name, args.backend, args.order)
    try:
        spec = find_spec(case.name)
        if case.library == "fastmob":
            input_value = load_case_input(case, args.data_path, args.size)
            rows = case_input_rows(case, input_value)
            if args.child_mode == "load-only":
                emit_child_result({"status": "ok", "rows": rows, "times_seconds": [], "iterations_completed": 0})
                return 0
            func = import_fastmob_metric(spec)
            kwargs = dict(spec.kwargs)
            if case.order == "sorted":
                try:
                    accepts_presorted = "presorted" in inspect.signature(func).parameters
                except (TypeError, ValueError):
                    accepts_presorted = False
                if accepts_presorted:
                    kwargs["presorted"] = True
        else:
            raw_df = load_brightkite_pandas(args.data_path, args.size)
            rows = len(raw_df)
            if args.child_mode == "load-only":
                emit_child_result({"status": "ok", "rows": rows, "times_seconds": [], "iterations_completed": 0})
                return 0
            dispatch = LIBRARY_DISPATCH[case.library]
            func, kwargs, input_value = dispatch(spec, raw_df)
            rows = case_input_rows(case, input_value)

        if args.child_mode == "memray":
            call_benchmark_func(func, input_value, kwargs)  # untracked warm-up
            peak_mb = memray_peak_mb(lambda: call_benchmark_func(func, input_value, kwargs))
            emit_child_result({"status": "ok", "rows": rows, "peak_heap_mb": peak_mb})
            return 0

        times: list[float] = []
        call_benchmark_func(func, input_value, kwargs)
        for _ in range(args.iterations):
            start = time.perf_counter()
            call_benchmark_func(func, input_value, kwargs)
            times.append(time.perf_counter() - start)

        emit_child_result(
            {"status": "ok", "rows": rows, "times_seconds": times, "iterations_completed": len(times), **summarize_times(times)}
        )
        return 0
    except SkippedMetric as exc:
        emit_child_result(
            {"status": "skipped", "reason": str(exc), "rows": 0, "times_seconds": [], "iterations_completed": 0, **summarize_times([])}
        )
        return 0
    except Exception as exc:  # noqa: BLE001
        emit_child_result(
            {
                "status": "error",
                "reason": f"{type(exc).__name__}: {exc}",
                "rows": 0,
                "times_seconds": [],
                "iterations_completed": 0,
                **summarize_times([]),
            }
        )
        return 0


def venv_python(library: str) -> Path | None:
    candidates_map = {
        "fastmob": [os.environ.get("FASTMOB_BENCH_VENV"), str(REPO_ROOT.parent / "fastmob" / ".venv")],
        "skmob": [str(REPO_ROOT / "scikitmobility" / ".venv")],
        "humobi": [str(REPO_ROOT / "humobi" / ".venv")],
        "movingpandas": [str(REPO_ROOT / "movingpandas" / ".venv")],
        "ptrail": [str(REPO_ROOT / "ptrail" / ".venv")],
        "trackintel": [str(REPO_ROOT / "trackintel" / ".venv")],
        "tracktable": [str(REPO_ROOT / "tracktable" / ".venv")],
        "transbigdata": [str(REPO_ROOT / "transbigdata" / ".venv")],
        "pymove": [str(REPO_ROOT / "pymove" / ".venv")],
    }
    for env in candidates_map.get(library, []):
        if not env:
            continue
        python = Path(env) / "bin" / "python"
        if python.exists():
            return python
    return None


def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace) -> dict[str, Any]:
    python = venv_python(case.library)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "maximum_rss_kb": None, "child": {}}
    if not TIME_BIN.exists():
        return {"status": "skipped", "reason": "/usr/bin/time not found", "maximum_rss_kb": None, "child": {}}

    cmd = [
        str(TIME_BIN), "-v", str(python), str(Path(__file__).resolve()),
        "--child-mode", child_mode, "--library", case.library, "--name", case.name,
        "--iterations", str(args.iterations), "--data-path", str(args.data_path), "--size", str(args.size),
        "--order", case.order,
    ]
    if case.backend:
        cmd.extend(["--backend", case.backend])

    env = os.environ.copy()
    venv = str(python.parents[1])
    env.pop("CONDA_PREFIX", None)
    env["VIRTUAL_ENV"] = venv
    env["PATH"] = f"{venv}/bin:{env.get('PATH', '')}"

    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=args.case_timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()

    rss = parse_max_rss_kb(stderr)
    child = parse_child_result(stdout)
    if timed_out:
        return {
            "status": "timeout", "reason": f"case exceeded timeout of {args.case_timeout_seconds:g} seconds",
            "maximum_rss_kb": rss, "stdout": stdout, "stderr": stderr, "returncode": proc.returncode, "child": child,
        }
    status = child.get("status", "error" if proc.returncode else "unknown")
    reason = child.get("reason")
    if proc.returncode != 0 and status == "unknown":
        status = "error"
        reason = stderr.strip()[-500:]
    return {
        "status": status, "reason": reason, "maximum_rss_kb": rss,
        "stdout": stdout, "stderr": stderr, "returncode": proc.returncode, "child": child,
    }


def parse_max_rss_kb(stderr: str) -> int | None:
    match = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    return int(match.group(1)) if match else None


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def measure_case(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    load = run_timed_child(case, "load-only", args)
    run = run_timed_child(case, "run", args)

    load_rss = load.get("maximum_rss_kb")
    run_rss = run.get("maximum_rss_kb")
    load_mb = load_rss / 1024 if isinstance(load_rss, int) else None
    gross_mb = run_rss / 1024 if isinstance(run_rss, int) else None
    delta_mb = max(0.0, gross_mb - load_mb) if gross_mb is not None and load_mb is not None else None
    child = run.get("child", {})
    run_status = run.get("status")
    operation_memory_mb = delta_mb if run_status == "ok" else None
    result = {
        "library": case.library, "backend": case.backend, "name": case.name,
        "rows": child.get("rows") or load.get("child", {}).get("rows"),
        "status": run_status, "reason": run.get("reason"),
        "average_seconds": child.get("average_seconds"), "minimum_seconds": child.get("minimum_seconds"),
        "iterations_completed": child.get("iterations_completed", 0), "times_seconds": child.get("times_seconds", []),
        "gross_max_rss_mb": gross_mb, "load_baseline_rss_mb": load_mb,
        "operation_rss_delta_mb": delta_mb, "operation_memory_mb": operation_memory_mb,
        "load_status": load.get("status"), "load_reason": load.get("reason"),
    }
    avg = result["average_seconds"]
    memory = result["operation_memory_mb"]
    avg_text = f"{avg:.4f}s" if isinstance(avg, (int, float)) else "n/a"
    memory_text = f"{memory:.1f}MB" if isinstance(memory, (int, float)) else "n/a"
    print(f"finished {case.label}: {result['status']} avg={avg_text} memory={memory_text}", flush=True)
    return result


def run_memray_child(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    """Like run_timed_child, but single-shot in ``--child-mode memray`` --
    no /usr/bin/time wrapper and no separate load-only subprocess needed
    (memray's Tracker already excludes pre-tracking allocations by
    construction, see memray_peak_mb's docstring)."""
    python = venv_python(case.library)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "child": {}}

    cmd = [
        str(python), str(Path(__file__).resolve()),
        "--child-mode", "memray", "--library", case.library, "--name", case.name,
        "--data-path", str(args.data_path), "--size", str(args.size), "--order", case.order,
    ]
    if case.backend:
        cmd.extend(["--backend", case.backend])

    env = os.environ.copy()
    venv = str(python.parents[1])
    env.pop("CONDA_PREFIX", None)
    env["VIRTUAL_ENV"] = venv
    env["PATH"] = f"{venv}/bin:{env.get('PATH', '')}"

    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=args.case_timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()

    child = parse_child_result(stdout)
    if timed_out:
        return {
            "status": "timeout", "reason": f"case exceeded timeout of {args.case_timeout_seconds:g} seconds",
            "stdout": stdout, "stderr": stderr, "returncode": proc.returncode, "child": child,
        }
    status = child.get("status", "error" if proc.returncode else "unknown")
    reason = child.get("reason")
    if proc.returncode != 0 and status == "unknown":
        status = "error"
        reason = stderr.strip()[-2000:]
    return {"status": status, "reason": reason, "stdout": stdout, "stderr": stderr, "returncode": proc.returncode, "child": child}


def measure_case_memray(case: Case, args: argparse.Namespace) -> dict[str, Any]:
    print(f"starting {case.label} (memray)", flush=True)
    run = run_memray_child(case, args)
    child = run.get("child", {})
    run_status = run.get("status")
    peak_mb = child.get("peak_heap_mb") if run_status == "ok" else None
    result = {
        "library": case.library, "backend": case.backend, "name": case.name,
        "rows": child.get("rows"),
        "status": run_status, "reason": run.get("reason"),
        "operation_memory_mb": peak_mb, "peak_heap_mb": peak_mb,
        "memory_method": "memray_peak_heap",
    }
    memory_text = f"{peak_mb:.1f}MB" if isinstance(peak_mb, (int, float)) else "n/a"
    print(f"finished {case.label} (memray): {result['status']} memory={memory_text}", flush=True)
    return result


def build_cases(args: argparse.Namespace) -> list[Case]:
    names = args.names or [m.name for m in ALL_METRICS]
    cases: list[Case] = []
    for name in names:
        if args.skip_real_entropy_first_pass and name == "real_entropy":
            continue
        for backend in FASTMOB_BACKENDS:
            cases.append(Case("fastmob", name, backend, args.order))
        for library in comparison_libraries(name):
            cases.append(Case(library, name, None, args.order))
    if args.case_libraries:
        cases = [c for c in cases if c.library in args.case_libraries]
    return cases


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or get_default_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    print(f"checkpoint dir: {checkpoint_dir}", flush=True)
    results = []
    for idx, case in enumerate(cases, start=1):
        checkpoint_path = checkpoint_dir / case.checkpoint_name
        should_rerun = args.rerun or should_rerun_status(checkpoint_path, args)
        if checkpoint_path.exists() and not should_rerun:
            result = json.loads(checkpoint_path.read_text(encoding="utf-8"))
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            print(f"[{idx}/{len(cases)}]", flush=True)
            result = measure_case_memray(case, args) if args.memory_profile == "memray" else measure_case(case, args)
            atomic_write_json(result, checkpoint_path)
        results.append(result)

    payload = build_payload(args, results)
    json_path = output_dir / "measures_benchmarks.json"
    write_json(payload, json_path)
    print(f"Wrote {json_path}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "measures_benchmarks", "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": sys.version, "platform": platform.platform(),
            "cpu_model": cpu["model"], "cpu_cores": cpu["cores"],
            "data_path": str(args.data_path), "order": args.order, "size": args.size, "iterations": args.iterations,
            "memory_method": "memray_peak_heap" if args.memory_profile == "memray" else "gnu_time_max_rss_minus_load_only_baseline",
        },
        "results": results,
    }


def should_rerun_status(checkpoint_path: Path, args: argparse.Namespace) -> bool:
    if not args.rerun_statuses or not checkpoint_path.exists():
        return False
    try:
        status = json.loads(checkpoint_path.read_text(encoding="utf-8")).get("status")
    except (OSError, json.JSONDecodeError):
        return True
    return status in args.rerun_statuses


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--child-mode", choices=["load-only", "run", "memray"], default=None)
    parser.add_argument(
        "--memory-profile", choices=["rss_delta", "memray"], default="rss_delta",
        help="'rss_delta' (default) = existing gnu_time_max_rss_minus_load_only_baseline two-subprocess "
        "method, known to artifact to exactly 100%%/0%% at large scale (see paper_table_notes.md). "
        "'memray' = single-process peak-heap tracking, no baseline subtraction needed.",
    )
    parser.add_argument("--library", choices=LIBRARIES, default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--name", default="jump_lengths")
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--size", type=int, default=DEFAULT_SIZE)
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument(
        "--order", choices=["raw", "sorted"], default="raw",
        help="'raw' = --data-path is treated as genuinely unsorted, no presorted kwarg (paper_table.tex "
        "'Indexed'); 'sorted' = --data-path is treated as genuinely pre-sorted, presorted=True passed to "
        "fastmob ops that support it (paper_table.tex 'Presorted'). Caller is responsible for pointing "
        "--data-path at a file whose actual on-disk order matches --order.",
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--names", choices=[m.name for m in ALL_METRICS], nargs="+")
    parser.add_argument("--case-libraries", choices=LIBRARIES, nargs="+", default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--rerun-statuses", choices=["ok", "skipped", "error", "timeout"], nargs="+", default=None)
    parser.add_argument("--case-timeout-seconds", type=float, default=900.0)
    parser.add_argument("--skip-real-entropy-first-pass", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.child_mode:
        return run_child(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
