"""Run individual/collective measures benchmarks (mean time, peak-RSS memory).

Methodology: see ``METHODOLOGY.md`` at the repo root. ``--data-path`` names the
*sorted* file; Indexed (``--order raw``) automatically reads its unsorted
counterpart for every library, Presorted (``--order sorted``) the sorted file.

The spec table and helpers are defined in this file (only the shared
``benchmarks._common`` helpers are imported). Each library runs under the
interpreter ``benchmarks._common.env.resolve_python`` returns.

Covers the measures split across the paper tables
``measures_comparable_table.tex`` / ``measures_fastmob_only_table.tex``
/ ``measures_jump_lengths_table.tex`` (written to ``<results>/tables/``; ``--tables-from`` rebuilds them). Uses
Brightkite (not GeoLife): these are aggregate per-user/per-location
statistics (radius of gyration, jump lengths, entropy, home/work detection,
visit frequency) -- the class of measure the mobility literature originally
validated on check-in/CDR-style sparse data, not dense continuous GPS, and
Brightkite's ~58k users give collective measures (visits_per_location,
od_matrix, etc.) enough population to be meaningful in a way GeoLife's 182
users would not.

NOT covered here (deliberately deferred, not silently dropped -- see
``measures_notes.md``): ``jump_lengths_road``/``radius_of_gyration_road``
(need a road network matching Brightkite's geography; the Beijing OSM
extract used by the network suite does not), ``build_stvd``/
``interest_network`` (need a Staypoints/Locations pipeline built on top of
Brightkite first). ``jump_lengths`` itself is covered here for fastmob/skmob/
movingpandas/ptrail/HuMobi but its MoveTK cell reuses
``../jump_lengths/movetk_cpp``'s existing binary rather than duplicating it.
"""

from __future__ import annotations

import argparse
import importlib
import inspect
import json
import os
import platform
import re
import signal
import subprocess
import sys
import time
from dataclasses import dataclass, field, replace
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
from benchmarks._common.fmt import fmt_pair  # noqa: E402
from benchmarks._common.output import FULL_SIZE, write_csv_rows, write_json, write_latex_table  # noqa: E402
from benchmarks._common.sysinfo import build_env_slug, detect_cpu_info  # noqa: E402

DEFAULT_ITERATIONS = 5
PROVENANCE_PACKAGES = {
    "fastmob": ["fastmob", "polars", "pandas", "numpy"],
    "skmob": ["scikit-mobility", "pandas", "numpy"],
    "humobi": ["humobi", "pandas", "numpy"],
    "movingpandas": ["movingpandas", "geopandas", "pandas", "numpy"],
    "ptrail": ["ptrail", "pandas", "numpy"],
    "trackintel": ["trackintel", "geopandas", "pandas", "numpy"],
    "tracktable": ["tracktable", "numpy"],
    "transbigdata": ["transbigdata", "pandas", "numpy"],
    "pymove": ["pymove", "pandas", "numpy"],
}
DEFAULT_DATA_PATH = common_datasets.BRIGHTKITE_SORTED_4M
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
# Helpers
# --------------------------------------------------------------------------


summarize_times = common_measure.summarize_times


def get_default_output_dir(threads: str = "default") -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(library="fastmob", threads=threads)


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
# Comparison-library availability (see measures_notes.md for the research)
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
# PyMove does generate per-point distance and time-to-previous features, which are two series measures, and the
# two reductions sum/max the distance feature. Those pairings sit outside the frozen Wave 1 plan: they are listed
# here, kept out of ``comparison_libraries``, and added by ``build_cases`` only when ``--case-libraries`` names pymove.
PYMOVE_SUPPLEMENTAL_MEASURES = {"jump_lengths", "waiting_times", "distance_straight_line", "maximum_distance"}
PYMOVE_REDUCTIONS = {"distance_straight_line": "sum", "maximum_distance": "max"}
PYMOVE_WORKAROUNDS = {"waiting_times"}
MOVINGPANDAS_REDUCTIONS = {"distance_straight_line": "sum", "maximum_distance": "max"}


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


def supplemental_libraries(name: str) -> list[str]:
    return ["pymove"] if name in PYMOVE_SUPPLEMENTAL_MEASURES else []


@dataclass(frozen=True)
class Case:
    library: str
    name: str
    backend: str | None = None
    # "raw" = genuinely unsorted input data, no presorted kwarg ("Indexed"); "sorted" = genuinely pre-sorted input data, presorted=True
    # passed to fastmob ops whose signature supports it ("Presorted"). Every
    # library's data path must vary with order -- see METHODOLOGY.md section 2.
    order: str = "raw"
    rung: str | None = None
    rows: int | None = None
    pair_first: str | None = None
    pair_position: int | None = None

    @property
    def label(self) -> str:
        parts = ["measures", self.library]
        if self.backend:
            parts.append(self.backend)
        parts.append(self.name)
        if self.rung:
            parts.append(self.rung)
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


def count_data_rows(path: Path) -> int:
    """Data rows in a CSV (newline count minus the header)."""
    lines = 0
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 24), b""):
            lines += block.count(b"\n")
    return max(lines - 1, 0)


def resolve_ordered_input(data_path: Path, order: str, size: int) -> tuple[Path, bool]:
    """(file, shuffle_head) for ``order`` at ``size`` rows.

    Presorted -> the sorted file. Indexed -> the on-disk unsorted file when
    ``size`` covers it; for a smaller ``size`` the *same head of the sorted
    file* is read and shuffled with a fixed seed, so both orders always
    process identical logical data (the head of a shuffled file would be a
    different sample of users).
    """
    sorted_path = common_datasets.path_for_order(data_path, "sorted")
    if order == "sorted":
        return sorted_path, False
    if size != FULL_SIZE and size < count_data_rows(sorted_path):
        # No sub-full unsorted file exists (and none is needed): shuffle the same head of the sorted file.
        return sorted_path, True
    try:
        return common_datasets.path_for_order(data_path, "raw"), False
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"{exc}; build it with `python scripts/build_derived_data.py --only "
            f"{common_datasets.unsorted_counterpart(sorted_path).stem}`"
        ) from exc


def load_brightkite_pandas(data_path: Path, size: int, shuffle: bool = False) -> Any:
    import pandas as pd

    df = pd.read_csv(data_path, nrows=None if size == FULL_SIZE else size)
    if shuffle:
        df = df.sample(frac=1.0, random_state=42).reset_index(drop=True)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"], errors="coerce")
    if "location_id" not in df.columns:
        df["location_id"] = (
            df["latitude"].round(LOCATION_ID_PRECISION).astype(str) + "_" + df["longitude"].round(LOCATION_ID_PRECISION).astype(str)
        )
    return df


def load_brightkite_polars(data_path: Path, size: int, shuffle: bool = False) -> Any:
    import polars as pl

    df = pl.read_csv(data_path, n_rows=None if size == FULL_SIZE else size, try_parse_dates=True)
    if shuffle:
        df = df.sample(fraction=1.0, shuffle=True, seed=42)
    if "location_id" not in df.columns:
        df = df.with_columns(
            (pl.col("latitude").round(LOCATION_ID_PRECISION).cast(pl.Utf8) + "_" + pl.col("longitude").round(LOCATION_ID_PRECISION).cast(pl.Utf8)).alias(
                "location_id"
            )
        )
    return df


def make_visit_input(df: Any, *, with_purpose: bool = True) -> Any:
    """Visit-like frame for input_kind='visits' -- ports fastmob's own
    the visit-like frame fastmob's individual measures expect."""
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
    """OD input: each visit's area paired with the same user's next area."""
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


def load_case_input(case: Case, data_path: Path, size: int, shuffle: bool = False) -> Any:
    spec = find_spec(case.name)
    backend = case.backend or "pandas"

    if case.library == "fastmob":
        raw = (
            load_brightkite_polars(data_path, size, shuffle) if backend == "polars" else load_brightkite_pandas(data_path, size, shuffle)
        )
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
    raw = load_brightkite_pandas(data_path, size, shuffle)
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


def _humobi_waiting_times(trajectories_frame: Any, time_unit: str = "h") -> Any:
    """Keep HuMobi's transition rule while aligning the mask by row position."""
    frame = trajectories_frame.dropna()
    geometry = frame.geometry
    next_geometry = geometry.groupby(level=0).shift(-1)
    transitions = frame.loc[(next_geometry != geometry).to_numpy()].copy()
    transitions["dt"] = transitions.index.get_level_values(1)
    return transitions.groupby(level=0).dt.progress_apply(
        lambda stamps: (stamps - stamps.shift()).astype(f"timedelta64[{time_unit}]")
    )


def humobi_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    import humobi.measures.collective as hcol
    import humobi.measures.individual as hind
    from humobi.structures.trajectory import TrajectoriesFrame

    _patch_humobi_trajectories_frame_for_dissolve()

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"]).rename(
        columns={"user": "user_id", "check-in_time": "datetime", "latitude": "lat", "longitude": "lon"}
    )
    import pandas as pd

    locations = (
        pd.MultiIndex.from_frame(df[["lat", "lon"]])
        if spec.name in {"number_of_locations", "random_entropy", "uncorrelated_entropy", "location_frequency"}
        else df["location_id"]
    )
    df["labels"] = pd.factorize(locations, sort=False)[0]
    tf = TrajectoriesFrame(df, {"crs": 4326})

    name = spec.name
    if name == "jump_lengths":
        return hind.jump_lengths, {}, tf
    if name == "radius_of_gyration":
        return hind.radius_of_gyration, {"time_evolution": False}, tf
    if name == "number_of_locations":
        return hind.num_of_distinct_locations, {}, tf
    if name == "waiting_times":
        return _humobi_waiting_times, {}, tf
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
    if name in MOVINGPANDAS_REDUCTIONS:
        return _movingpandas_reduce_distance, {
            "operation": name, "reduction": MOVINGPANDAS_REDUCTIONS[name], "overwrite": True, "units": "km",
        }, tc
    if name == "jump_lengths":
        return lambda t, **kw: t.add_distance(**kw), {"overwrite": True, "units": "km"}, tc
    if name == "waiting_times":
        return lambda t, **kw: t.add_timedelta(**kw), {"overwrite": True}, tc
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


def _movingpandas_reduce_distance(collection: Any, *, operation: str, reduction: str, **kwargs: Any) -> Any:
    import pandas as pd

    trajectories = collection.add_distance(**kwargs).trajectories
    values = [
        (trajectory.id, getattr(trajectory.df[trajectory.get_distance_col()], reduction)())
        for trajectory in trajectories
    ]
    return pd.DataFrame(values, columns=["user", operation])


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


def _pymove_reduce_distance(frame: Any, *, reduction: str, **kwargs: Any) -> Any:
    """Per-user sum or max of PyMove's ``dist_to_prev`` feature (metres)."""
    frame.generate_dist_features(**kwargs)
    return getattr(frame.groupby("id")["dist_to_prev"], reduction)()


def _pymove_distance_features(frame: Any, **kwargs: Any) -> Any:
    frame.generate_dist_features(**kwargs)  # inplace on the per-call input copy
    return frame


def _pymove_time_features(frame: Any, **kwargs: Any) -> Any:
    """``generate_time_features`` raises AttributeError on any user with a single record (``.at[user, "datetime"]``
    returns a scalar Timestamp, which has no ``.values``), and Brightkite has such users. The sibling
    ``generate_dist_time_speed_features`` guards that case and also yields ``time_to_prev``, at the price of
    computing distance and speed too, so the comparison is labelled "library + workaround"."""
    frame.generate_dist_time_speed_features(**kwargs)
    return frame


def pymove_callable_for_spec(spec: MeasureSpec, raw_df: Any) -> tuple[Callable[..., Any], dict[str, Any], Any]:
    """PyMove 3.0.1 ``PandasMoveDataFrame`` wiring (metres and seconds, converted outside the timer)."""
    try:
        from pymove import PandasMoveDataFrame
        from pymove.utils.log import set_verbosity

        set_verbosity("WARNING")  # PyMove only draws its tqdm bars at INFO
    except Exception as exc:
        raise SkippedMetric(f"pymove import failed: {exc}") from exc
    if spec.name not in PYMOVE_SUPPLEMENTAL_MEASURES:
        raise SkippedMetric("no pymove analogue: join_with_home_by_id requires pre-known home coordinates")

    df = raw_df.dropna(subset=["user", "check-in_time", "latitude", "longitude"])
    df = df[df["latitude"].between(-90, 90) & df["longitude"].between(-180, 180)]
    if df["check-in_time"].dt.tz is not None:
        df = df.assign(**{"check-in_time": df["check-in_time"].dt.tz_localize(None)})
    # PyMove's generate_* methods assume contiguous, time-ordered rows per user (their sort_values call is
    # a no-op), so the sort happens here, outside the timer, as it does inside the PTRAIL/MovingPandas constructors.
    df = df[["user", "check-in_time", "latitude", "longitude"]].sort_values(["user", "check-in_time"], kind="mergesort")
    frame = PandasMoveDataFrame(
        df.reset_index(drop=True), latitude="latitude", longitude="longitude", datetime="check-in_time", traj_id="user"
    )
    if spec.name == "jump_lengths":
        return _pymove_distance_features, {"label_id": "id"}, frame
    if spec.name == "waiting_times":
        return _pymove_time_features, {"label_id": "id"}, frame
    return _pymove_reduce_distance, {"reduction": PYMOVE_REDUCTIONS[spec.name], "label_id": "id"}, frame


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


def prepare_case_call(case: Case, data_path: Path, size: int, shuffle: bool = False) -> tuple[Any, dict[str, Any], Any]:
    spec = find_spec(case.name)
    if case.library == "fastmob":
        input_value = load_case_input(case, data_path, size, shuffle)
        func = import_fastmob_metric(spec)
        kwargs = dict(spec.kwargs)
        flags = common_runner.presorted_kwargs(func, case.order)
        kwargs.update(flags)
    else:
        raw_df = load_brightkite_pandas(data_path, size, shuffle)
        dispatch = LIBRARY_DISPATCH[case.library]
        func, kwargs, input_value = dispatch(spec, raw_df)

    return func, kwargs, input_value


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.name, args.backend, args.order, args.rung)
    load_start = time.perf_counter_ns() if args.child_mode == "run" else None
    try:
        data_path, shuffle = case_input_path(case, args)
        size = FULL_SIZE if case.rung else args.size
        func, kwargs, input_value = prepare_case_call(case, data_path, size, shuffle)
        flag = next((key for key in ("presorted", "is_sorted") if kwargs.get(key)), None)
        rows = case_input_rows(case, input_value)

        def call(value: Any) -> Any:
            return call_benchmark_func(func, value, kwargs)

        if load_start is not None:
            common_measure.emit_heartbeat("load", (time.perf_counter_ns() - load_start) / 1e9)
        provenance = common_metadata.child_provenance(PROVENANCE_PACKAGES.get(case.library, [case.library]))

        if args.child_mode in {"memory", "memory-cold"}:
            peak = common_measure.measure_call_memory(
                call, input_value, warm=args.child_mode == "memory", fresh_input=not args.no_fresh_input,
            )
            emit_child_result({"status": "ok", "rows": rows, "memory": peak, "provenance": provenance})
            return 0

        times, warmup, output = common_measure.time_calls(
            call, input_value, iterations=args.iterations, fresh_input=not args.no_fresh_input,
            heartbeat=common_measure.emit_heartbeat,
        )
        emit_child_result(
            {
                "status": "ok", "rows": rows, "times_seconds": times, "warmup_seconds": warmup,
                "iterations_completed": len(times), "output_digest": common_measure.output_digest(output),
                "presorted_kwarg": flag,
                "provenance": provenance, **summarize_times(times),
            }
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
    return common_env.resolve_python(library)





def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace) -> dict[str, Any]:
    python = venv_python(case.library)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "maximum_rss_kb": None, "child": {}}
    use_time = child_mode == "run"
    if use_time and not TIME_BIN.exists():
        return {"status": "skipped", "reason": "/usr/bin/time not found", "maximum_rss_kb": None, "child": {}}

    cmd = [str(TIME_BIN), "-v"] if use_time else []
    cmd += [
        str(python), str(Path(__file__).resolve()),
        "--child-mode", child_mode, "--library", case.library, "--name", case.name,
        "--iterations", str(args.iterations), "--data-path", str(args.data_path),
        "--size", str(args.size), "--order", case.order,
    ]
    if case.rung:
        cmd.extend(["--ladder", str(args.ladder), "--rung", case.rung])
    if args.no_fresh_input:
        cmd.append("--no-fresh-input")
    if case.backend:
        cmd.extend(["--backend", case.backend])

    env = common_runner.phased_child_env(python, args.threads, child_mode)

    launch_time = time.monotonic()
    proc = subprocess.Popen(cmd, cwd=REPO_ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True, pass_fds=lock_fds())
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=args.case_timeout_seconds)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGKILL)
        stdout, stderr = proc.communicate()
    wall_elapsed = time.monotonic() - launch_time

    rss = parse_max_rss_kb(stderr)
    child = parse_child_result(stdout)
    common = {"maximum_rss_kb": rss, "stdout": stdout, "wall_elapsed_seconds": wall_elapsed, "stderr": stderr, "returncode": proc.returncode, "child": child,
              "python_executable": str(python)}
    if timed_out:
        return {"status": "timeout", "reason": f"case exceeded timeout of {args.case_timeout_seconds:g} seconds", **common}
    status = child.get("status", "unknown")
    reason = child.get("reason")
    if status == "unknown":
        status = "error"
        reason = stderr.strip()[-500:] or f"child produced no result (exit {proc.returncode})"
    return {"status": status, "reason": reason, **common}


def parse_max_rss_kb(stderr: str) -> int | None:
    match = re.search(r"Maximum resident set size \(kbytes\):\s*(\d+)", stderr)
    return int(match.group(1)) if match else None


def parse_child_result(stdout: str) -> dict[str, Any]:
    for line in stdout.splitlines():
        if line.startswith(RESULT_MARKER):
            return json.loads(line[len(RESULT_MARKER) :])
    return {}


def case_input_path(case: Case, args: argparse.Namespace) -> tuple[Path, bool]:
    if case.rung:
        source = common_datasets.resolve_ladder_input(args.ladder, "brightkite", case.rung, case.order)
        return source.path, False
    return resolve_ordered_input(args.data_path, case.order, args.size)


def measure_case(case: Case, args: argparse.Namespace, *, censor: dict[str, Any] | None = None) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    run = censor or run_timed_child(case, "run", args)
    run_status = run.get("status")
    child = run.get("child", {})
    process_rss = run.get("maximum_rss_kb")
    data_file, shuffled = case_input_path(case, args)
    result = {
        "library": case.library, "backend": case.backend, "name": case.name, "order": case.order,
        "size": case.rows if case.rung else args.size, "rung": case.rung, "censored_by_rung": run.get("censored_by_rung"),
        "rows": child.get("rows"),
        "pair_first": case.pair_first, "pair_position": case.pair_position,
        "presorted_kwarg": child.get("presorted_kwarg"),
        "comparison_mode": "library + reduction"
        if (case.library == "movingpandas" and case.name in MOVINGPANDAS_REDUCTIONS)
        or (case.library == "pymove" and case.name in PYMOVE_REDUCTIONS)
        else "library + workaround" if case.library == "pymove" and case.name in PYMOVE_WORKAROUNDS else None,
        "status": run_status, "reason": run.get("reason"),
        "average_seconds": child.get("average_seconds"), "stdev_seconds": child.get("stdev_seconds"),
        "minimum_seconds": child.get("minimum_seconds"), "warmup_seconds": child.get("warmup_seconds"),
        "iterations_completed": child.get("iterations_completed", 0), "times_seconds": child.get("times_seconds", []),
        **common_runner.timing_diagnostics(run, args.threads),
        "output_digest": child.get("output_digest"),
        "process_max_rss_mb": process_rss / 1024 if isinstance(process_rss, int) else None,
        "provenance": child.get("provenance"), "python_executable": run.get("python_executable"),
        "threads": args.threads, "fresh_input_per_call": not args.no_fresh_input,
        "data_order": ("unsorted_file" if not shuffled else "shuffled_head") if case.order == "raw" else "sorted_file",
        "data_file": data_file.name, "data_file_sha256": common_runner.input_sha256(data_file),
    }
    avg = result["average_seconds"]
    avg_text = f"{avg:.4f}s" if isinstance(avg, (int, float)) else "n/a"
    print(f"finished speed {case.label}: {result['status']} avg={avg_text}", flush=True)
    return result


def build_cases(args: argparse.Namespace) -> list[Case]:
    names = args.names or [m.name for m in ALL_METRICS]
    cases: list[Case] = []
    sizes = [(None, None)]
    if args.rungs:
        sizes = [(rung, common_datasets.resolve_ladder_input(args.ladder, "brightkite", rung, "sorted").rows)
                 for rung in args.rungs]
    for rung, rows in sizes:
        for name in names:
            if args.skip_real_entropy_first_pass and name == "real_entropy":
                continue
            subjects = [("fastmob", backend) for backend in FASTMOB_BACKENDS]
            subjects.extend((library, None) for library in comparison_libraries(name))
            subjects.extend((library, None) for library in supplemental_libraries(name) if library in (args.case_libraries or ()))
            orders = ("raw", "sorted") if args.order == "both" else (args.order,)
            for library, backend in subjects:
                for order, first, position in common_runner.paired_orders(
                    orders, args.pair_seed, "measures", name, library, backend, rung or args.size, args.threads, args.phase,
                ):
                    cases.append(Case(library, name, backend, order, rung, rows, first, position))
    if args.case_libraries:
        cases = [c for c in cases if c.library in args.case_libraries]
    return cases


def list_cases(args: argparse.Namespace) -> list[dict[str, Any]]:
    result = []
    for case in build_cases(args):
        source, shuffled = case_input_path(case, args)
        data_order = "shuffled_head" if shuffled else ("unsorted_file" if case.order == "raw" else "sorted_file")
        name = case.checkpoint_name if case.rung else f"{Path(case.checkpoint_name).stem}_{args.size}.json"
        result.append(common_runner.planned_case(
            args, case, name=case.name, filename=name, source=source, data_order=data_order,
            size=case.rows if case.rung else args.size,
        ))
    return result


def run_suite(args: argparse.Namespace) -> int:
    output_dir = args.output_dir or get_default_output_dir(args.threads)
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = args.checkpoint_dir or (output_dir / "checkpoints")
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    cases = build_cases(args)
    print(f"checkpoint dir: {checkpoint_dir}", flush=True)
    results = []
    code_hash = common_runner.run_code_hash(Path(__file__))
    for idx, case in enumerate(cases, start=1):
        data_file, shuffled = case_input_path(case, args)
        data_order = "shuffled_head" if shuffled else ("unsorted_file" if case.order == "raw" else "sorted_file")
        python = venv_python(case.library)
        case_name = case.checkpoint_name if case.rung else f"{Path(case.checkpoint_name).stem}_{args.size}.json"
        env_id = common_metadata.subject_environment_id(case.library, python) if python else "missing"
        identity = common_runner.checkpoint_identity(args, data_file, data_order, code_hash)
        if case.rung:
            source = common_datasets.resolve_ladder_input(args.ladder, "brightkite", case.rung, case.order)
            if identity["data_file_sha256"] != source.sha256:
                raise ValueError(f"ladder input changed: {source.path}")
        checkpoint_path = common_runner.checkpoint_path(checkpoint_dir, case.library, case.backend, env_id, case_name)
        old = common_runner.read_checkpoint(checkpoint_path)
        state = common_runner.checkpoint_state(old, identity, args.phase)
        should_rerun = args.rerun or should_rerun_status(checkpoint_path, args)
        if args.phase == "memory" and (state in {"stale", "missing"} or should_rerun):
            continue
        if checkpoint_path.exists() and (state in {"stale", "missing"} or should_rerun):
            archived = common_runner.supersede_checkpoint(checkpoint_path, checkpoint_dir)
            print(f"[{idx}/{len(cases)}] archived checkpoint for {case.label}: {archived}", flush=True)
            old = None
        if state == "settled" and not should_rerun:
            result = old
            print(f"[{idx}/{len(cases)}] reused {case.label}: {result.get('status')}", flush=True)
        else:
            rungs, prior = [], []
            if case.rung:
                rungs, prior = common_runner.prior_ladder_checkpoints(
                    args.ladder, "brightkite", case.rung, case.order, identity,
                    lambda rung, rows: checkpoint_path.with_name(replace(case, rung=rung, rows=rows).checkpoint_name),
                )

            def censor(mode=None):
                return common_runner.monotone_skip(prior, rungs, case.rung, mode=mode) if prior else None

            def memory(mode):
                run = censor(mode) or run_timed_child(case, "memory-cold" if mode == "cold" else "memory", args)
                return {**run, "pair_first": case.pair_first, "pair_position": case.pair_position}

            result = common_runner.run_case_phases(
                checkpoint_path, {**identity, "env_id": env_id}, args.phase, old=old,
                speed=lambda: measure_case(case, args, censor=censor()),
                memory=memory,
            )
        if result is None:
            continue
        common_runner.smoke_resume_interrupt(output_dir, idx)
        results.append(result)

    payload = build_payload(args, results)
    json_path = output_dir / "measures_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "measures_benchmarks", "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version_driver": sys.version, "platform": platform.platform(),
            "cpu_model": cpu["model"], "cpu_cores": cpu["cores"],  # logical CPUs; see host.physical_cores
            "host": common_metadata.host_provenance(cpu["model"]),
            "data_path": str(args.data_path), "order": args.order, "size": args.size, "iterations": args.iterations,
            "threads": args.threads, "fresh_input_per_call": not args.no_fresh_input,
            "timing_method": "perf_counter_ns_operation_only_mean_of_n_after_1_warmup",
            "memory_method": "vmhwm_reset_single_call_delta_over_pre_call_rss",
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


# --------------------------------------------------------------------------
# Tables
# --------------------------------------------------------------------------

LIBRARY_LABELS = {
    "skmob": "skmob", "humobi": "HuMobi", "movingpandas": "movingpandas", "ptrail": "ptrail",
    "trackintel": "trackintel", "tracktable": "Tracktable", "transbigdata": "TransBigData", "pymove": "PyMove",
}
JUMP_LENGTHS = "jump_lengths"
TABLE_ORDERS = (("raw", "", "Indexed"), ("sorted", "_presorted", "Presorted"))
TABLE_NOTE = (
    "Cells: mean seconds / peak-RSS increase in MB; Comparison cells follow the order of Comparison libraries. "
    "n/a: not run; >timeout: exceeded the case limit; *: output differs from fastmob's."
)


def _cell(rows: dict[tuple[str, str | None, str], dict[str, Any]], library: str, backend: str | None, name: str, reference: Any = None) -> str:
    row = rows.get((library, backend, name))
    flag = "*" if row is not None and reference is not None and common_measure.digests_disagree(reference, row.get("output_digest")) else ""
    return fmt_pair(row, flag=flag)


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    """Per input order: ``measures_comparable_table``, ``measures_fastmob_only_table`` and ``measures_jump_lengths_table`` (.csv/.tex)."""
    tables_dir = Path(tables_dir)
    for order, suffix, title in TABLE_ORDERS:
        order_rows = [r for r in payload.get("results", []) if r.get("order", "raw") == order]
        if not order_rows:
            continue
        rows = {(r["library"], r.get("backend"), r["name"]): r for r in order_rows}
        names = [spec.name for spec in ALL_METRICS if any(key[2] == spec.name for key in rows)]
        comparable, fastmob_only, jump = [], [], []
        for name in names:
            libs = comparison_libraries(name)
            reference = (rows.get(("fastmob", "pandas", name)) or rows.get(("fastmob", "polars", name)) or {}).get("output_digest")
            base = {"measure": name, "fastmob_pandas": _cell(rows, "fastmob", "pandas", name), "fastmob_polars": _cell(rows, "fastmob", "polars", name)}
            if name == JUMP_LENGTHS:
                jump.append({**base, **{lib: _cell(rows, lib, None, name, reference) for lib in libs}})
            elif libs:
                comparable.append({**base, "libraries": " / ".join(LIBRARY_LABELS[lib] for lib in libs),
                                   "comparison": " / ".join(_cell(rows, lib, None, name, reference) for lib in libs)})
            else:
                fastmob_only.append(base)
        fm_cols = [("measure", "Measure"), ("fastmob_pandas", "Fastmob pandas s / MB"), ("fastmob_polars", "Fastmob polars s / MB")]
        specs = [
            ("measures_comparable_table", comparable, fm_cols + [("libraries", "Comparison libraries"), ("comparison", "Comparison s / MB")],
             f"Runtime and memory for mobility measures with a comparison-library analogue ({title} input)."),
            ("measures_fastmob_only_table", fastmob_only, fm_cols,
             f"Runtime and memory for fastmob-only mobility measures ({title} input)."),
            ("measures_jump_lengths_table", jump,
             fm_cols + [(lib, f"{LIBRARY_LABELS[lib]} s / MB") for lib in comparison_libraries(JUMP_LENGTHS)],
             f"Runtime and memory for jump_lengths across libraries ({title} input)."),
        ]
        for stem, table_rows, columns, caption in specs:
            if not table_rows:
                continue
            write_csv_rows(tables_dir / f"{stem}{suffix}.csv", table_rows)
            write_latex_table(
                tables_dir / f"{stem}{suffix}.tex", caption=caption, label=f"tab:{stem}{suffix}",
                columns=columns, rows=table_rows, note=TABLE_NOTE,
            )


def regenerate_tables(args: argparse.Namespace) -> int:
    payload = json.loads(args.results_json.read_text(encoding="utf-8"))
    write_tables(payload, args.output_dir or args.results_json.parent / "tables")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    common_runner.add_phase_arg(parser)
    common_runner.add_pair_arg(parser)
    common_runner.add_ladder_args(parser)
    parser.add_argument("--child-mode", choices=["run", "memory", "memory-cold"], default=None)
    parser.add_argument(
        "--threads", choices=["default", "1"], default="default",
        help="'1' pins every library to one thread and writes to a separate *_threads1 results directory.",
    )
    parser.add_argument("--no-fresh-input", action="store_true", help="Reuse one input object across iterations (not recommended).")
    parser.add_argument("--library", choices=LIBRARIES, default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--name", default="jump_lengths")
    parser.add_argument("--iterations", type=int, default=DEFAULT_ITERATIONS)
    parser.add_argument("--size", type=int, default=DEFAULT_SIZE)
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument(
        "--order", choices=["raw", "sorted", "both"], default="raw",
        help="'raw' = Indexed: the unsorted file, no presorted kwarg, for every library. 'sorted' = Presorted: "
        "the sorted file, presorted=True for fastmob ops that accept it. --data-path may name either file of "
        "a *_sorted_*/*_unsorted_* pair; the one matching --order is always used.",
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--names", choices=[m.name for m in ALL_METRICS], nargs="+")
    parser.add_argument("--case-libraries", choices=LIBRARIES, nargs="+", default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--rerun-statuses", choices=["ok", "skipped", "error", "timeout"], nargs="+", default=None)
    parser.add_argument("--list-cases", action="store_true", help="List case identities as JSON and exit")
    parser.add_argument("--case-timeout-seconds", type=float, default=common_runner.DEFAULT_CHILD_TIMEOUT)
    parser.add_argument("--skip-real-entropy-first-pass", action="store_true")
    parser.add_argument("--tables-from", dest="results_json", type=Path, default=None, help="Rebuild the tables from a measures_benchmarks.json.")
    args = parser.parse_args(argv)
    if (args.rung or args.rungs) and args.ladder is None:
        parser.error("--rung and --rungs require --ladder")
    return args


@campaign_entrypoint
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.list_cases:
        print(json.dumps(list_cases(args)))
        return 0
    if args.child_mode:
        return run_child(args)
    if args.results_json:
        return regenerate_tables(args)
    return run_suite(args)


if __name__ == "__main__":
    raise SystemExit(main())
