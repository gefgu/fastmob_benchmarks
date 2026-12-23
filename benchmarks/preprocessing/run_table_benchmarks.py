"""Run pre-processing/post-processing benchmarks with process-level memory measurements.

Methodology: see ``METHODOLOGY.md`` at the repo root. Each case runs in a fresh
child process; the operation alone is timed (mean of N iterations, fresh input
copy per call) and peak memory is a separate single-call pass using the
kernel's resettable RSS high-water mark. "Indexed" loads a genuinely unsorted
file for every library; "Presorted" loads the sorted file.

Compares fastmob against whichever of skmob/movingpandas/ptrail has an
equivalent for each operation (see ``comparison_libraries``). The motif suite
lives in ``../motifs/run_table_benchmarks.py``.

The spec table and helpers are defined in this file (only the shared
``benchmarks._common`` helpers are imported), so comparison-library child
processes need nothing but this repository on ``sys.path``. Each library runs
under the interpreter ``benchmarks._common.env.resolve_python`` returns.
"""

from __future__ import annotations

import argparse
import importlib
import inspect
import json
import os
import re
import signal
import subprocess
import sys
import time
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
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
from benchmarks._common.captions import rows_phrase  # noqa: E402
from benchmarks._common.fmt import fmt_pair, fmt_speedup  # noqa: E402
from benchmarks._common.output import (  # noqa: E402
    FULL_SIZE,
    size_label,
    write_csv_rows,
    write_json,
    write_latex_table,
)
from benchmarks._common.sysinfo import build_env_slug, detect_cpu_info  # noqa: E402

# GeoLife, not Brightkite: this suite used to run against Brightkite
# check-in data (sparse, event-based -- median ~105min/mean ~5.8h gap
# between a user's own consecutive points). That's a fine fit for
# filter/compress/cluster/stay_locations/simplify_*, but a poor one for
# interpolate_linear/smooth_kalman/distance_* (continuous-trajectory
# operations -- filling "gaps" between unrelated check-ins, denoising
# jitter that isn't there, comparing shapes that barely exist at
# check-in-level sparsity). GeoLife is continuous GPS-trace data (~6s
# median gap between a user's own consecutive points) already used
# elsewhere in this repo (../trajectory_hierarchy, ../network) for exactly
# this reason.
GEOLIFE_FILE = "geolife_sorted_full.csv"
DEFAULT_DATA_PATH = common_datasets.DATA_DIR / GEOLIFE_FILE  # the *sorted* file; "raw" order derives the unsorted one
DEFAULT_ITERATIONS = 5
PROVENANCE_PACKAGES = {
    "fastmob": ["fastmob", "polars", "pandas", "numpy"],
    "skmob": ["scikit-mobility", "pandas", "numpy"],
    "movingpandas": ["movingpandas", "geopandas", "pandas", "numpy"],
    "ptrail": ["ptrail", "pandas", "numpy"],
    "pymove": ["pymove", "pandas", "numpy"],
}
TIME_BIN = Path("/usr/bin/time")
RESULT_MARKER = "__FASTMOB_PREPROCESSING_BENCH_RESULT__="
GEOLIFE_COLUMNS = ["user", "check-in_time", "latitude", "longitude"]
LOCATION_ID_PRECISION = 3  # decimal degrees (~111m grid cells at the equator)

FASTMOB_BACKENDS = ("pandas", "polars")
LIBRARIES = ("fastmob", "skmob", "movingpandas", "ptrail", "pymove")
DEFAULT_SIZES = (1_000, 10_000, 100_000, 1_000_000, 4_000_000)

DISTANCE_OPERATIONS = {"distance_dtw", "distance_frechet", "distance_hausdorff", "distance_lcss"}

INPUT_OUTPUT = {
    "filter": "Trajectory -> Filtered trajectory",
    "compress": "Trajectory -> Compressed trajectory",
    "stay_locations": "Trajectory -> Staypoints",
    "cluster": "Staypoints/trajectory -> Cluster labels",
    "simplify_douglas_peucker": "Trajectory -> Simplified trajectory",
    "simplify_top_down_time_ratio": "Trajectory -> Simplified trajectory",
    "simplify_min_distance": "Trajectory -> Simplified trajectory",
    "simplify_min_time_delta": "Trajectory -> Simplified trajectory",
    "simplify_max_distance": "Trajectory -> Simplified trajectory",
    "outlier_hampel": "Trajectory -> Outlier-filtered trajectory",
    "outlier_greedy": "Trajectory -> Outlier-filtered trajectory",
    "outlier_smart_greedy": "Trajectory -> Outlier-filtered trajectory",
    "outlier_zheng": "Trajectory -> Outlier-filtered trajectory",
    "segment_angle_change": "Trajectory -> Segments",
    "segment_observation_gap": "Trajectory -> Segments",
    "segment_speed": "Trajectory -> Segments",
    "segment_stop": "Trajectory -> Segments",
    "segment_value_change": "Trajectory -> Segments",
    "segment_temporal": "Trajectory -> Segments",
    "interpolate_linear": "Trajectory -> Gap-filled trajectory",
    "smooth_kalman": "Trajectory -> Smoothed trajectory",
    "distance_dtw": "Two trajectories -> Distance (km)",
    "distance_frechet": "Two trajectories -> Distance (km)",
    "distance_hausdorff": "Two trajectories -> Distance (km)",
    "distance_lcss": "Two trajectories -> Similarity [0, 1]",
}


# --------------------------------------------------------------------------
# Helpers.
# --------------------------------------------------------------------------


summarize_times = common_measure.summarize_times


def get_default_output_dir(threads: str = "default") -> Path:
    return Path(__file__).resolve().parent / "results" / build_env_slug(library="fastmob", threads=threads)


def call_benchmark_func(func: Callable[..., Any], input_value: Any, kwargs: dict[str, Any]) -> Any:
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        warnings.simplefilter("ignore", UserWarning)
        return func(input_value, **kwargs)


# --------------------------------------------------------------------------
# Benchmark spec table (PREPROCESSING_METRICS: the preprocessing operations plus
# interpolate_linear, smooth_kalman and the four fastmob.trajectory similarity
# metrics). skmob_module_path deliberately points at a
# nonexistent submodule (a clean import failure -> treated as "no analogue")
# for every operation confirmed, by direct source inspection, to have no
# real skmob equivalent (verified against skmob's source).
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class BenchmarkSpec:
    name: str
    fastmob_module_path: str
    skmob_module_path: str
    func_name: str
    kwargs: dict[str, Any]
    movingpandas_api: str | None = None
    ptrail_api: str | None = None
    pymove_api: str | None = None


PREPROCESSING_METRICS: tuple[BenchmarkSpec, ...] = (
    BenchmarkSpec(
        "filter", "fastmob.preprocessing", "skmob.preprocessing.filtering", "filter", {},
        pymove_api="filters.clean_gps_speed_max_radius",
    ),
    BenchmarkSpec(
        "compress",
        "fastmob.preprocessing",
        "skmob.preprocessing.compression",
        "compress",
        {},
        movingpandas_api="MinDistanceGeneralizer.generalize",
        pymove_api="compression.compress_segment_stop_to_point",
    ),
    BenchmarkSpec(
        "stay_locations",
        "fastmob.preprocessing",
        "skmob.preprocessing.detection",
        "stay_locations",
        {},
        movingpandas_api="TrajectoryStopDetector.get_stop_points",
        pymove_api="stay_point_detection.create_or_update_move_stop_by_dist_time",
    ),
    BenchmarkSpec("cluster", "fastmob.preprocessing", "skmob.preprocessing.clustering", "cluster", {}),
    BenchmarkSpec(
        "simplify_douglas_peucker",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_simplify_analogue",
        "simplify",
        {"method": "douglas_peucker", "epsilon_km": 0.05},
        movingpandas_api="DouglasPeuckerGeneralizer.generalize",
    ),
    BenchmarkSpec(
        "simplify_top_down_time_ratio",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_simplify_analogue",
        "simplify",
        {"method": "top_down_time_ratio", "epsilon_km": 0.05},
        movingpandas_api="TopDownTimeRatioGeneralizer.generalize",
    ),
    BenchmarkSpec(
        "simplify_min_distance",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_simplify_analogue",
        "simplify",
        {"method": "min_distance", "min_distance_km": 0.2},
        movingpandas_api="MinDistanceGeneralizer.generalize",
    ),
    BenchmarkSpec(
        "simplify_min_time_delta",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_simplify_analogue",
        "simplify",
        {"method": "min_time_delta", "min_time_delta_s": 600.0},
        movingpandas_api="MinTimeDeltaGeneralizer.generalize",
    ),
    BenchmarkSpec(
        "simplify_max_distance",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_simplify_analogue",
        "simplify",
        {"method": "max_distance", "epsilon_km": 0.05},
        movingpandas_api="MaxDistanceGeneralizer.generalize",
    ),
    BenchmarkSpec(
        "outlier_hampel",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_hampel_analogue",
        "filter",
        {"method": "hampel"},
        ptrail_api="Filters.hampel_outlier_detection",
    ),
    BenchmarkSpec(
        "outlier_greedy",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_greedy_analogue",
        "filter",
        {"method": "greedy", "max_speed_kmh": 100.0},
    ),
    BenchmarkSpec(
        "outlier_smart_greedy",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_smart_greedy_analogue",
        "filter",
        {"method": "smart_greedy", "max_speed_kmh": 100.0},
    ),
    BenchmarkSpec(
        "outlier_zheng",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_zheng_analogue",
        "filter",
        {"method": "zheng", "max_speed_kmh": 100.0, "min_seg_size": 1},
    ),
    BenchmarkSpec(
        "segment_angle_change",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "angle_change", "min_angle": 45.0, "min_speed_kmh": 0.0},
        movingpandas_api="AngleChangeSplitter.split",
    ),
    BenchmarkSpec(
        "segment_observation_gap",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "observation_gap", "gap_s": 3600.0},
        movingpandas_api="ObservationGapSplitter.split",
        pymove_api="segmentation.by_max_time",
    ),
    BenchmarkSpec(
        "segment_speed",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "speed", "speed_kmh": 0.0, "duration_s": 300.0},
        movingpandas_api="SpeedSplitter.split",
    ),
    BenchmarkSpec(
        "segment_stop",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "stop", "stop_radius_km": 0.2, "minutes_for_a_stop": 20.0},
        movingpandas_api="StopSplitter.split",
        pymove_api="stay_point_detection.create_or_update_move_stop_by_dist_time",
    ),
    BenchmarkSpec(
        "segment_value_change",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "value_change", "col_name": "location id"},
        movingpandas_api="ValueChangeSplitter.split",
    ),
    BenchmarkSpec(
        "segment_temporal",
        "fastmob.preprocessing",
        "skmob.preprocessing.no_segment_analogue",
        "segment",
        {"method": "temporal", "mode": "day"},
        movingpandas_api="TemporalSplitter.split",
    ),
    BenchmarkSpec(
        "interpolate_linear",
        "fastmob.trajectory",
        "skmob.preprocessing.no_interpolate_analogue",
        "interpolate",
        {"method": "linear", "sampling_rate_s": 3600.0},
        ptrail_api="Interpolation.interpolate_position",
    ),
    BenchmarkSpec(
        "smooth_kalman",
        "fastmob.trajectory",
        "skmob.preprocessing.no_smooth_analogue",
        "smooth",
        {"method": "kalman_cv"},
        movingpandas_api="KalmanSmootherCV.smooth",
    ),
    BenchmarkSpec(
        "distance_dtw",
        "fastmob.trajectory",
        "skmob.preprocessing.no_distance_analogue",
        "trajectory_distance",
        {"method": "dtw"},
    ),
    BenchmarkSpec(
        "distance_frechet",
        "fastmob.trajectory",
        "skmob.preprocessing.no_distance_analogue",
        "trajectory_distance",
        {"method": "frechet"},
    ),
    BenchmarkSpec(
        "distance_hausdorff",
        "fastmob.trajectory",
        "skmob.preprocessing.no_distance_analogue",
        "trajectory_distance",
        {"method": "hausdorff"},
    ),
    BenchmarkSpec(
        "distance_lcss",
        "fastmob.trajectory",
        "skmob.preprocessing.no_distance_analogue",
        "trajectory_distance",
        {"method": "lcss"},
    ),
)


# Ops whose fastmob call accepts a kwarg to skip its own internal sort/index
# work when the caller already knows the input is sorted by (user, time).
@dataclass(frozen=True)
class Case:
    library: str
    operation: str
    size: int
    backend: str | None = None
    order: str = "raw"
    rung: str | None = None
    pair_first: str | None = None
    pair_position: int | None = None

    @property
    def key(self) -> str:
        backend = self.backend or "none"
        return f"preprocessing:{self.library}:{backend}:{self.operation}:{self.size}:{self.order}"

    @property
    def label(self) -> str:
        parts = ["preprocessing", self.library]
        if self.backend:
            parts.append(self.backend)
        parts.extend([self.operation, self.rung or ("fixed_pair" if self.order == "none" else size_label(self.size))])
        # Every library runs on both orderings (Indexed = unsorted file,
        # Presorted = sorted file); "raw"/Indexed keeps the unsuffixed name.
        if self.order == "sorted":
            parts.append("sorted")
        return "_".join(parts)

    @property
    def checkpoint_name(self) -> str:
        return f"{self.label}.json"


def emit_child_result(payload: dict[str, Any]) -> None:
    print(f"{RESULT_MARKER}{json.dumps(payload, sort_keys=True)}")


def find_spec(operation: str) -> BenchmarkSpec:
    for spec in PREPROCESSING_METRICS:
        if spec.name == operation:
            return spec
    raise ValueError(f"Unknown preprocessing operation: {operation}")


# --------------------------------------------------------------------------
# Input loading
# --------------------------------------------------------------------------


def add_synthetic_location_id_pandas(df: Any, precision: int = LOCATION_ID_PRECISION) -> Any:
    """A cheap categorical "place" column for ``segment_value_change``.

    GeoLife has no POI/location-id column (unlike Brightkite, a check-in
    dataset where "location id" is a real venue id) -- it's raw continuous
    GPS. Rounding lat/lng to a coarse grid gives a stand-in categorical
    column that changes when the user moves to a meaningfully different
    area, without pulling in an H3 dependency into the skmob/movingpandas/
    ptrail venvs (only fastmob's own venv has ``fastmob.preprocessing.
    latlng_to_h3``).
    """
    df["location id"] = df["latitude"].round(precision).astype(str) + "_" + df["longitude"].round(precision).astype(str)
    return df


def add_synthetic_location_id_polars(df: Any, precision: int = LOCATION_ID_PRECISION) -> Any:
    import polars as pl

    return df.with_columns(
        (pl.col("latitude").round(precision).cast(pl.Utf8) + "_" + pl.col("longitude").round(precision).cast(pl.Utf8)).alias(
            "location id"
        )
    )


def head_or_full(df: Any, size: int) -> Any:
    """``df.head(size)``, except ``FULL_SIZE`` (-1) means "all rows".

    pandas/polars ``.head(-1)`` means "all rows except the last one", not
    "all rows" -- calling ``.head(FULL_SIZE)`` directly silently drops the
    final row instead of returning the full dataset.
    """
    return df if size == FULL_SIZE else df.head(size)


def count_data_rows(path: Path) -> int:
    """Data rows in a CSV (newline count minus the header)."""
    lines = 0
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 24), b""):
            lines += block.count(b"\n")
    return max(lines - 1, 0)


def load_ordered_frame(load: Callable[[Path], Any], data_path: Path, size: int, order: str) -> Any:
    """The benchmark input frame for ``order`` ("sorted"=Presorted, "raw"=Indexed).

    Presorted reads ``data_path`` (the on-disk sorted file). Indexed reads its
    genuinely unsorted counterpart on disk when ``size`` covers the whole file;
    for a smaller ``size`` it takes the same first ``size`` rows as Presorted
    (identical content) and shuffles them with a fixed seed, so both orders
    always process the same logical data. Never a flag against one sorted file.
    """
    if order == "sorted":
        return head_or_full(load(data_path), size)
    unsorted_path = common_datasets.unsorted_counterpart(data_path)
    if not unsorted_path.exists():
        raise FileNotFoundError(f"Indexed order needs the unsorted file {unsorted_path} (see METHODOLOGY.md)")
    if size == FULL_SIZE or size >= count_data_rows(data_path):
        return load(unsorted_path)
    frame = head_or_full(load(data_path), size)
    if hasattr(frame, "sample") and type(frame).__module__.startswith("polars"):
        return frame.sample(fraction=1.0, shuffle=True, seed=42)
    return frame.sample(frac=1.0, random_state=42).reset_index(drop=True)


def load_geolife_pandas(data_path: Path) -> Any:
    import pandas as pd

    df = pd.read_csv(data_path, usecols=GEOLIFE_COLUMNS)
    df["check-in_time"] = pd.to_datetime(df["check-in_time"], errors="coerce")
    return add_synthetic_location_id_pandas(df)


def load_geolife_polars(data_path: Path) -> Any:
    import polars as pl

    df = pl.read_csv(data_path, columns=GEOLIFE_COLUMNS, try_parse_dates=True)
    return add_synthetic_location_id_polars(df)


def clean_comparison_pandas(df: Any) -> Any:
    """Drop rows that strict comparison libraries reject before timing them."""
    required = ["user", "check-in_time", "latitude", "longitude", "location id"]
    cleaned = df.dropna(subset=required).copy()
    cleaned = cleaned[cleaned["latitude"].between(-90, 90) & cleaned["longitude"].between(-180, 180)].reset_index(drop=True)
    return cleaned


def load_clean_geolife_movingpandas(data_path: Path, size: int, order: str = "sorted") -> Any:
    import geopandas as gpd
    import pandas as pd

    import movingpandas as mpd

    df = clean_comparison_pandas(load_ordered_frame(load_geolife_pandas, data_path, size, order))
    gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df["longitude"], df["latitude"]), crs="EPSG:4326")
    gdf["check-in_time"] = pd.to_datetime(gdf["check-in_time"])
    gdf = gdf.set_index("check-in_time")
    return mpd.TrajectoryCollection(gdf, traj_id_col="user")


def load_clean_geolife_ptrail(data_path: Path, size: int, order: str = "sorted") -> Any:
    from ptrail.core.TrajectoryDF import PTRAILDataFrame
    from ptrail.features.kinematic_features import KinematicFeatures

    df = clean_comparison_pandas(load_ordered_frame(load_geolife_pandas, data_path, size, order))
    if df["check-in_time"].dt.tz is not None:
        df["check-in_time"] = df["check-in_time"].dt.tz_localize(None)
    tdf = PTRAILDataFrame(df, latitude="latitude", longitude="longitude", datetime="check-in_time", traj_id="user")
    return KinematicFeatures.create_speed_column(tdf)


def load_clean_geolife_pymove(data_path: Path, size: int, order: str = "sorted") -> Any:
    """GeoLife as a PyMove ``PandasMoveDataFrame`` (columns id, datetime, lat, lon).

    PyMove assumes each user's rows are already contiguous and time-ordered:
    ``_prepare_generate_data`` calls ``sort_values`` without assigning the result, so
    its ``sort=True`` argument does nothing. The frame is therefore sorted by
    (user, time) here, outside the timer, the same way the PTRAIL and MovingPandas
    constructors sort before the timed call. Indexed and Presorted inputs thus reach
    PyMove in the same state.
    """
    from pymove import PandasMoveDataFrame

    df = clean_comparison_pandas(load_ordered_frame(load_geolife_pandas, data_path, size, order))
    if df["check-in_time"].dt.tz is not None:
        df["check-in_time"] = df["check-in_time"].dt.tz_localize(None)
    df = df[["user", "check-in_time", "latitude", "longitude"]].sort_values(["user", "check-in_time"], kind="mergesort")
    return PandasMoveDataFrame(
        df.reset_index(drop=True), latitude="latitude", longitude="longitude", datetime="check-in_time", traj_id="user"
    )


def make_skmob_tdf(skmob_module: Any, df: Any) -> Any:
    return skmob_module.TrajDataFrame(
        df.copy(), latitude="latitude", longitude="longitude", datetime="check-in_time", user_id="user"
    )


def make_skmob_cluster_tdf(skmob_module: Any, df: Any) -> Any:
    valid_df = df.dropna(subset=["latitude", "longitude"]).copy()
    return make_skmob_tdf(skmob_module, valid_df)


DISTANCE_PAIR_SCAN_ROWS = 1_000_000

# distance_dtw/frechet/hausdorff/lcss are pairwise O(n*m) dynamic-programming
# comparisons, not O(n) per-row operations -- they do not get a "size" tier
# the way every other operation in this suite does. A naive DTW/Frechet DP
# table between two full GeoLife users (~100k-250k points each) needs on the
# order of n*m*8 bytes: at ~200k points/side that's ~320GB, which OOM-kills
# the process outright regardless of how much time it's given. This caps
# each trajectory at a fixed, size-tier-independent length small enough for
# the DP table to fit comfortably in memory, chosen to match the scale
# typically used in the trajectory-similarity literature (hundreds to low
# thousands of points per trajectory), not scaled with the operation's
# nominal "size" argument at all.
DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY = 3_000


def load_distance_pair(data_path: Path, size: int, backend: str) -> tuple[Any, Any]:
    """Two single-user trajectories for the distance_* metrics.

    ``trajectory_distance`` compares exactly one pair of single-user
    point-sequences (not a whole multi-user dataframe like every other
    operation here), so this picks the two most-active GeoLife users and
    takes the first ``DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY`` chronological
    rows from each -- see that constant's comment for why this ignores
    ``size`` entirely rather than scaling with it like every other
    operation.

    Only scans the first ``DISTANCE_PAIR_SCAN_ROWS`` of the file (GeoLife is
    block-sorted by user, so this already spans several complete users --
    each real user tops out around 100k-250k rows) rather than the whole
    ~24.9M-row file: reading the entire file just to pick 2 users out of it
    was slow enough to make every distance_* case hit the timeout, wrongly
    looking like a fastmob/trajectory_distance performance problem when it
    was actually this loader doing 25x more I/O than it needed to.
    """
    import pandas as pd

    raw = pd.read_csv(data_path, usecols=GEOLIFE_COLUMNS, nrows=DISTANCE_PAIR_SCAN_ROWS)
    raw["check-in_time"] = pd.to_datetime(raw["check-in_time"], errors="coerce")
    raw = raw.dropna(subset=["user", "check-in_time", "latitude", "longitude"])
    counts = raw["user"].value_counts()
    user_a, user_b = counts.index[0], counts.index[1]
    per_user = DISTANCE_PAIR_MAX_POINTS_PER_TRAJECTORY

    def user_slice(user_id: Any) -> Any:
        rows = raw[raw["user"] == user_id].drop(columns=["user"]).sort_values("check-in_time").reset_index(drop=True)
        return rows.head(per_user)

    traj_a, traj_b = user_slice(user_a), user_slice(user_b)
    if backend == "polars":
        import polars as pl

        traj_a, traj_b = pl.from_pandas(traj_a), pl.from_pandas(traj_b)
    return traj_a, traj_b


def load_case_input(case: Case, data_path: Path) -> Any:
    size, order = (FULL_SIZE, "sorted") if case.rung else (case.size, case.order)
    if case.operation in DISTANCE_OPERATIONS:
        if case.library != "fastmob":
            raise ValueError(f"{case.operation} has no {case.library} analogue")
        return load_distance_pair(data_path, size, case.backend)

    if case.library == "fastmob":
        if case.backend == "polars":
            return load_ordered_frame(load_geolife_polars, data_path, size, order)
        return load_ordered_frame(load_geolife_pandas, data_path, size, order)

    if case.library == "skmob":
        skmob_module = importlib.import_module("skmob")
        raw_df = clean_comparison_pandas(load_ordered_frame(load_geolife_pandas, data_path, size, order).copy())
        if case.operation == "cluster":
            return make_skmob_cluster_tdf(skmob_module, raw_df)
        return make_skmob_tdf(skmob_module, raw_df)

    if case.library == "movingpandas":
        return load_clean_geolife_movingpandas(data_path, size, order)

    if case.library == "ptrail":
        return load_clean_geolife_ptrail(data_path, size, order)

    if case.library == "pymove":
        return load_clean_geolife_pymove(data_path, size, order)

    raise ValueError(f"Unsupported library: {case.library}")


def case_input_rows(case: Case, input_value: Any) -> int:
    if case.operation in DISTANCE_OPERATIONS:
        traj_a, traj_b = input_value
        return len(traj_a) + len(traj_b)
    return len(input_value)


# --------------------------------------------------------------------------
# Callable resolution per library
# --------------------------------------------------------------------------


class SkippedMetric(Exception):
    """Raised when a metric cannot be benchmarked in the selected library."""


def patch_numpy_nan_for_skmob() -> None:
    """Restore the NumPy alias still referenced by scikit-mobility 1.3.x."""
    try:
        import numpy as np
    except Exception:  # noqa: BLE001
        return
    if not hasattr(np, "NaN"):
        np.NaN = np.nan  # type: ignore[attr-defined]


def import_metric(spec: BenchmarkSpec, library: str) -> Callable[..., Any]:
    if library == "skmob":
        patch_numpy_nan_for_skmob()
    try:
        module_path = spec.fastmob_module_path if library == "fastmob" else spec.skmob_module_path
        module = importlib.import_module(module_path)
    except Exception as exc:
        raise SkippedMetric(f"import failed: {exc}") from exc
    try:
        return getattr(module, spec.func_name)
    except AttributeError as exc:
        raise SkippedMetric(f"metric not available: {spec.func_name}") from exc


def metric_kwargs_for_library(spec: BenchmarkSpec, library: str, func: Callable[..., Any]) -> dict[str, Any]:
    kwargs = dict(spec.kwargs)
    if library != "skmob":
        return kwargs
    try:
        signature = inspect.signature(func)
    except (TypeError, ValueError):
        return kwargs
    accepts_extra_kwargs = any(param.kind == inspect.Parameter.VAR_KEYWORD for param in signature.parameters.values())
    if "show_progress" in signature.parameters or accepts_extra_kwargs:
        kwargs.setdefault("show_progress", False)
    return kwargs


def movingpandas_callable_for_spec(spec: BenchmarkSpec) -> tuple[Callable[[Any], Any], dict[str, Any]]:
    try:
        import movingpandas as mpd
    except Exception as exc:
        raise SkippedMetric(f"movingpandas import failed: {exc}") from exc

    if spec.name == "compress":
        return lambda tc, **kwargs: mpd.MinDistanceGeneralizer(tc).generalize(**kwargs), {"tolerance": 200}
    if spec.name == "stay_locations":
        return (
            lambda tc, **kwargs: mpd.TrajectoryStopDetector(tc).get_stop_points(**kwargs),
            {"max_diameter": 400, "min_duration": timedelta(minutes=20)},
        )
    if spec.name in {
        "simplify_douglas_peucker",
        "simplify_top_down_time_ratio",
        "simplify_min_distance",
        "simplify_min_time_delta",
        "simplify_max_distance",
    }:
        generalizer_cls = {
            "simplify_douglas_peucker": mpd.DouglasPeuckerGeneralizer,
            "simplify_top_down_time_ratio": mpd.TopDownTimeRatioGeneralizer,
            "simplify_min_distance": mpd.MinDistanceGeneralizer,
            "simplify_min_time_delta": mpd.MinTimeDeltaGeneralizer,
            "simplify_max_distance": mpd.MaxDistanceGeneralizer,
        }[spec.name]
        tolerance = {
            "simplify_douglas_peucker": 0.0005,
            "simplify_top_down_time_ratio": 0.0005,
            "simplify_min_distance": 200.0,
            "simplify_min_time_delta": timedelta(minutes=10),
            "simplify_max_distance": 0.0005,
        }[spec.name]
        return lambda tc, **kwargs: generalizer_cls(tc).generalize(**kwargs), {"tolerance": tolerance}
    if spec.name in {
        "segment_angle_change",
        "segment_observation_gap",
        "segment_speed",
        "segment_stop",
        "segment_value_change",
        "segment_temporal",
    }:
        splitter_cls = {
            "segment_angle_change": mpd.AngleChangeSplitter,
            "segment_observation_gap": mpd.ObservationGapSplitter,
            "segment_speed": mpd.SpeedSplitter,
            "segment_stop": mpd.StopSplitter,
            "segment_value_change": mpd.ValueChangeSplitter,
            "segment_temporal": mpd.TemporalSplitter,
        }[spec.name]
        split_kwargs = {
            "segment_angle_change": {"min_angle": 45.0, "min_speed": 0.0},
            "segment_observation_gap": {"gap": timedelta(hours=1)},
            "segment_speed": {"speed": 0.0, "duration": timedelta(minutes=5)},
            "segment_stop": {"max_diameter": 400.0, "min_duration": timedelta(minutes=20)},
            "segment_value_change": {"col_name": "location id"},
            "segment_temporal": {"mode": "day"},
        }[spec.name]
        return lambda tc, **kwargs: splitter_cls(tc).split(**kwargs), split_kwargs
    if spec.name == "smooth_kalman":
        return (
            lambda tc, **kwargs: mpd.KalmanSmootherCV(tc).smooth(**kwargs),
            {"process_noise_std": 0.05, "measurement_noise_std": 0.1},
        )
    raise SkippedMetric("no benchmarkable MovingPandas analogue")


def patch_hampel_for_ptrail() -> None:
    """Shim the installed ``hampel`` package back to the array-return API.

    PTRAIL's own ``helpers.hampel_help`` (``from hampel import hampel``,
    then ``df.index[outlier_indices]`` on the *direct* return value) was
    written against a pre-1.0 ``hampel`` release that returned the outlier
    index array directly. The only compatible-with-current-pandas release
    on PyPI is 1.0.2, which instead returns a ``Result`` namedtuple with an
    ``.outlier_indices`` field -- so PTRAIL's own hampel filter raises
    ``IndexError`` (fancy-indexing a pandas Index with a ``Result`` object)
    on every input, regardless of size, unless patched. This rebinds the
    name in ``ptrail.preprocessing.helpers``'s own namespace (reassigning
    ``hampel.hampel`` itself would not work: PTRAIL already did
    ``from hampel import hampel``, an independent binding). Applied before
    ``hampel_outlier_detection`` forks its worker processes, so the patch
    is inherited by them too.
    """
    import ptrail.preprocessing.helpers as ptrail_helpers
    from hampel import hampel as original_hampel

    if getattr(ptrail_helpers.hampel, "_fastmob_bench_patched", False):
        return

    def hampel_compat(data: Any, *args: Any, **kwargs: Any) -> Any:
        return original_hampel(data, *args, **kwargs).outlier_indices

    hampel_compat._fastmob_bench_patched = True  # type: ignore[attr-defined]
    ptrail_helpers.hampel = hampel_compat


def ptrail_callable_for_spec(spec: BenchmarkSpec) -> tuple[Callable[[Any], Any], dict[str, Any]]:
    if spec.name == "outlier_hampel":
        try:
            from ptrail.preprocessing.filters import Filters

            patch_hampel_for_ptrail()
        except Exception as exc:
            raise SkippedMetric(f"ptrail import failed: {exc}") from exc
        return lambda tdf, **kwargs: Filters.hampel_outlier_detection(tdf, **kwargs), {"column_name": "Speed"}
    if spec.name == "interpolate_linear":
        try:
            from ptrail.preprocessing.interpolation import Interpolation
        except Exception as exc:
            raise SkippedMetric(f"ptrail import failed: {exc}") from exc
        return (
            lambda tdf, **kwargs: Interpolation.interpolate_position(tdf, **kwargs),
            {"sampling_rate": 3600.0, "ip_type": "linear"},
        )
    raise SkippedMetric("no benchmarkable PTRAIL analogue")


def pymove_callable_for_spec(spec: BenchmarkSpec) -> tuple[Callable[[Any], Any], dict[str, Any]]:
    """PyMove 3.0.1 wiring. Units: metres, seconds, metres per second.

    Every call runs ``inplace=True`` on the fresh per-call input copy and returns that frame, so the
    timer excludes the defensive ``.copy()`` PyMove would otherwise make. PyMove silences its
    tqdm bars below INFO, so the level is raised to avoid measuring terminal output.
    """
    try:
        from pymove.utils.log import set_verbosity

        set_verbosity("WARNING")
        from pymove.preprocessing import filters, segmentation, stay_point_detection
    except Exception as exc:
        raise SkippedMetric(f"pymove import failed: {exc}") from exc

    if spec.name == "filter":
        # fastmob default max_speed_kmh=500 -> 500 / 3.6 m/s

        def filter_call(frame: Any, **kwargs: Any) -> Any:
            filters.clean_gps_speed_max_radius(frame, inplace=True, **kwargs)
            return frame

        return filter_call, {"label_id": "id", "speed_max": 500.0 / 3.6}
    if spec.name == "segment_observation_gap":

        def gap_call(frame: Any, **kwargs: Any) -> Any:
            segmentation.by_max_time(frame, inplace=True, **kwargs)
            return frame

        return gap_call, {"label_id": "id", "max_time_between_adj_points": 3600.0, "drop_single_points": False}
    if spec.name in {"segment_stop", "stay_locations"}:
        # Defaults of the fastmob call: 0.2 km radius, 20 minutes.

        def stop_call(frame: Any, **kwargs: Any) -> Any:
            stay_point_detection.create_or_update_move_stop_by_dist_time(frame, inplace=True, **kwargs)
            return frame

        return stop_call, {"dist_radius": 200.0, "time_radius": 1200.0, "label_id": "id"}
    if spec.name == "compress":
        from pymove.preprocessing import compression

        def compress_call(frame: Any, **kwargs: Any) -> Any:
            compression.compress_segment_stop_to_point(frame, inplace=True, **kwargs)
            return frame

        return compress_call, {
            "point_mean": "centroid", "drop_moves": False, "label_id": "id", "dist_radius": 200.0, "time_radius": 1200.0,
        }
    raise SkippedMetric("no benchmarkable PyMove analogue")


def preprocessing_callable(case: Case) -> tuple[Any, dict[str, Any]]:
    spec = find_spec(case.operation)
    if case.library == "pymove":
        return pymove_callable_for_spec(spec)
    if case.library == "movingpandas":
        return movingpandas_callable_for_spec(spec)
    if case.library == "ptrail":
        return ptrail_callable_for_spec(spec)

    func = import_metric(spec, case.library)
    kwargs = metric_kwargs_for_library(spec, case.library, func)
    if case.library == "fastmob":
        kwargs.update(common_runner.presorted_kwargs(func, case.order))
    if case.operation in DISTANCE_OPERATIONS:
        raw_func = func
        func = lambda pair, **kw: raw_func(pair[0], pair[1], **kw)  # noqa: E731
    return func, kwargs


# --------------------------------------------------------------------------
# Child process execution
# --------------------------------------------------------------------------


def run_child(args: argparse.Namespace) -> int:
    case = Case(args.library, args.operation, args.size, args.backend, args.order, args.rung)
    load_start = time.perf_counter_ns() if args.child_mode == "run" else None
    try:
        input_value = load_case_input(case, data_file_for(case, args) if case.rung else args.data_path)
        rows = case_input_rows(case, input_value)
        func, kwargs = preprocessing_callable(case)
        flag = next((key for key in ("presorted", "is_sorted") if kwargs.get(key)), None)

        def call(value: Any) -> Any:
            return call_benchmark_func(func, value, kwargs)

        if load_start is not None:
            common_measure.emit_heartbeat("load", (time.perf_counter_ns() - load_start) / 1e9)
        provenance = common_metadata.child_provenance(PROVENANCE_PACKAGES.get(case.library, [case.library]))

        if args.child_mode in {"memory", "memory-cold"}:
            # Single-call peak-RSS pass (kept apart from timing so sampling never perturbs it).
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
                "status": "ok",
                "rows": rows,
                "times_seconds": times,
                "warmup_seconds": warmup,
                "iterations_completed": len(times),
                "output_digest": common_measure.output_digest(output),
                "presorted_kwarg": flag,
                "provenance": provenance,
                **summarize_times(times),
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


def venv_python(library: str, backend: str | None = None) -> Path | None:
    return common_env.resolve_python(library)





def run_timed_child(case: Case, child_mode: str, args: argparse.Namespace) -> dict[str, Any]:
    python = venv_python(case.library, case.backend)
    if python is None:
        return {"status": "skipped", "reason": f"venv python not found for {case.library}", "maximum_rss_kb": None, "child": {}}
    use_time = child_mode == "run"
    if use_time and not TIME_BIN.exists():
        return {"status": "skipped", "reason": "/usr/bin/time not found", "maximum_rss_kb": None, "child": {}}

    cmd = [str(TIME_BIN), "-v"] if use_time else []
    cmd += [
        str(python),
        str(Path(__file__).resolve()),
        "--child-mode",
        child_mode,
        "--library",
        case.library,
        "--operation",
        case.operation,
        "--size",
        str(case.size),
        "--iterations",
        str(args.iterations),
        "--data-path",
        str(args.data_path),
        "--order",
        case.order,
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


def data_file_for(case: Case, args: argparse.Namespace) -> Path:
    if case.rung:
        return common_datasets.resolve_ladder_input(args.ladder, "geolife", case.rung, case.order).path
    if case.order == "sorted" or case.operation in DISTANCE_OPERATIONS:
        return args.data_path
    if case.size != FULL_SIZE and case.size < count_data_rows(args.data_path):
        return args.data_path
    return common_datasets.unsorted_counterpart(args.data_path)


def case_data_order(case: Case, data_file: Path, args: argparse.Namespace) -> str:
    if case.order == "none":
        return "fixed_pair"
    if case.order == "sorted" or case.operation in DISTANCE_OPERATIONS:
        return "sorted_file"
    return "shuffled_head" if not case.rung and data_file == args.data_path else "unsorted_file"


def measure_case(case: Case, args: argparse.Namespace, *, censor: dict[str, Any] | None = None) -> dict[str, Any]:
    print(f"starting {case.label}", flush=True)
    run = censor or run_timed_child(case, "run", args)
    run_status = run.get("status")
    child = run.get("child", {})
    process_rss = run.get("maximum_rss_kb")
    data_file = data_file_for(case, args)
    result = {
        "library": case.library,
        "backend": case.backend,
        "operation": case.operation,
        "order": case.order,
        "size": "fixed_pair" if case.order == "none" else case.size,
        "rung": case.rung,
        "pair_first": case.pair_first, "pair_position": case.pair_position,
        "presorted_kwarg": child.get("presorted_kwarg"),
        "censored_by_rung": run.get("censored_by_rung"),
        "label": size_label(case.size),
        "rows": child.get("rows"),
        "status": run_status,
        "reason": run.get("reason"),
        "average_seconds": child.get("average_seconds"),
        "stdev_seconds": child.get("stdev_seconds"),
        "minimum_seconds": child.get("minimum_seconds"),
        "warmup_seconds": child.get("warmup_seconds"),
        "iterations_completed": child.get("iterations_completed", 0),
        "times_seconds": child.get("times_seconds", []),
        **common_runner.timing_diagnostics(run, args.threads),
        "output_digest": child.get("output_digest"),
        "process_max_rss_mb": process_rss / 1024 if isinstance(process_rss, int) else None,
        "provenance": child.get("provenance"),
        "python_executable": run.get("python_executable"),
        "threads": args.threads,
        "fresh_input_per_call": not args.no_fresh_input,
        "data_order": case_data_order(case, data_file, args),
        "data_file": data_file.name,
        "data_file_sha256": common_runner.input_sha256(data_file) if data_file.exists() else None,
    }
    elapsed = result["average_seconds"]
    elapsed_text = f"{elapsed:.4f}s" if isinstance(elapsed, (int, float)) else "n/a"
    print(f"finished speed {case.label}: {result['status']} avg={elapsed_text}", flush=True)
    return result


def comparison_libraries(operation: str) -> list[str]:
    """Which comparison libraries have a real analogue for ``operation``.

    Derived directly from the spec table: skmob is considered available iff
    its module path is a real (non-sentinel) submodule, and
    movingpandas/ptrail iff their ``*_api`` field is set. No hardcoded
    per-operation allowlist -- that used to silently omit ``stay_locations``
    (skmob has a real ``skmob.preprocessing.detection.stay_locations``)
    despite the spec already describing it correctly.
    """
    spec = find_spec(operation)
    libs = []
    if not spec.skmob_module_path.rsplit(".", 1)[-1].startswith("no_"):
        libs.append("skmob")
    if spec.movingpandas_api:
        libs.append("movingpandas")
    if spec.ptrail_api:
        libs.append("ptrail")
    return libs


# Libraries outside the frozen Wave 1 plan. ``comparison_libraries`` (which the frozen plan, the tiers and the V0
# correctness gate use) never lists them; ``build_cases`` adds them only when ``--case-libraries`` names them.
SUPPLEMENTAL_LIBRARIES = ("pymove",)


def supplemental_libraries(operation: str) -> list[str]:
    return ["pymove"] if find_spec(operation).pymove_api else []


def concrete_orders(order: str) -> tuple[str, ...]:
    return ("raw", "sorted") if order == "both" else (order,)


def build_cases(args: argparse.Namespace) -> list[Case]:
    cases: list[Case] = []
    operations = args.operations or [spec.name for spec in PREPROCESSING_METRICS]
    orders = concrete_orders(args.order)
    sizes = [(size, None) for size in args.sizes]
    if args.rungs:
        sizes = [(common_datasets.resolve_ladder_input(args.ladder, "geolife", rung, "sorted").rows, rung)
                 for rung in args.rungs]
    for index, (size, rung) in enumerate(sizes):
        for operation in operations:
            if operation in DISTANCE_OPERATIONS:
                if index == 0:
                    cases.extend(Case("fastmob", operation, FULL_SIZE, backend, "none") for backend in FASTMOB_BACKENDS)
                continue
            subjects = [("fastmob", backend) for backend in FASTMOB_BACKENDS]
            subjects.extend((library, None) for library in comparison_libraries(operation))
            subjects.extend(
                (library, None) for library in supplemental_libraries(operation) if library in (args.case_libraries or ())
            )
            for library, backend in subjects:
                for order, first, position in common_runner.paired_orders(
                    orders, args.pair_seed, "preprocessing", operation, library, backend, rung or size, args.threads, args.phase,
                ):
                    cases.append(Case(library, operation, size, backend, order, rung, first, position))
    return [case for case in cases if case_matches_filters(case, args)]


def case_matches_filters(case: Case, args: argparse.Namespace) -> bool:
    if args.case_libraries and case.library not in args.case_libraries:
        return False
    return not (args.case_backends and (case.backend or "none") not in args.case_backends)


def list_cases(args: argparse.Namespace) -> list[dict[str, Any]]:
    result = []
    for case in build_cases(args):
        source = data_file_for(case, args)
        result.append(common_runner.planned_case(
            args, case, name=case.operation, filename=case.checkpoint_name, source=source,
            data_order=case_data_order(case, source, args), size="fixed_pair" if case.order == "none" else case.size,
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
        data_file = data_file_for(case, args)
        data_order = case_data_order(case, data_file, args)
        python = venv_python(case.library, case.backend)
        case_name = case.checkpoint_name
        env_id = common_metadata.subject_environment_id(case.library, python) if python else "missing"
        identity = common_runner.checkpoint_identity(args, data_file, data_order, code_hash)
        if case.rung:
            source = common_datasets.resolve_ladder_input(args.ladder, "geolife", case.rung, case.order)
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
                    args.ladder, "geolife", case.rung, case.order, identity,
                    lambda rung, rows: checkpoint_path.with_name(replace(case, size=rows, rung=rung).checkpoint_name),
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
        partial_payload = build_payload(args, results)
        write_json(partial_payload, output_dir / "preprocessing_benchmarks_partial.json")
        write_tables(partial_payload, output_dir / "tables_partial")

    payload = build_payload(args, results)
    json_path = output_dir / "preprocessing_benchmarks.json"
    write_json(payload, json_path)
    write_tables(payload, output_dir / "tables")
    print(f"Wrote {json_path}", flush=True)
    print(f"Wrote tables under {output_dir / 'tables'}", flush=True)
    return 0


def build_payload(args: argparse.Namespace, results: list[dict[str, Any]]) -> dict[str, Any]:
    cpu = detect_cpu_info()
    return {
        "metadata": {
            "suite": "preprocessing_benchmarks",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "python_version_driver": sys.version,
            "cpu_model": cpu["model"],
            "cpu_cores": cpu["cores"],  # logical CPUs; see host.physical_cores
            "host": common_metadata.host_provenance(cpu["model"]),
            "data_path": str(args.data_path),
            "orders": list(concrete_orders(args.order)),
            "sizes": args.sizes,
            "iterations": args.iterations,
            "threads": args.threads,
            "fresh_input_per_call": not args.no_fresh_input,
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


def select_largest_size(rows: list[dict[str, Any]]) -> int | None:
    completed_sizes = [int(r["size"]) for r in rows if r.get("status") == "ok"]
    return max(completed_sizes, key=lambda s: float("inf") if s == FULL_SIZE else s) if completed_sizes else None


def row_map(rows: list[dict[str, Any]], order: str = "raw") -> dict[tuple[str, str | None, str, int], dict[str, Any]]:
    return {(r["library"], r.get("backend"), r["operation"], int(r["size"])): r for r in rows if r.get("order", "raw") == order}


def best_comparison(operation: str, size: int, rows_by_key: dict[tuple[str, str | None, str, int], dict[str, Any]]) -> tuple[str, dict[str, Any] | None]:
    """The fastest completed comparison library (strongest baseline), else the first non-ok row."""
    candidates = [(library, rows_by_key.get((library, None, operation, size))) for library in comparison_libraries(operation)]
    candidates = [(library, row) for library, row in candidates if row is not None]
    ok = [(lib, row) for lib, row in candidates if row.get("status") == "ok" and isinstance(row.get("average_seconds"), (int, float))]
    if ok:
        return min(ok, key=lambda item: item[1]["average_seconds"])
    for wanted_statuses in ({"timeout", "error"}, {"skipped"}):
        for library, row in candidates:
            if row.get("status") in wanted_statuses:
                return library, row
    return "n/a", None


def comparison_cell(row: dict[str, Any] | None, flag: str = "") -> str:
    """``fmt_pair`` using this suite's memory key (older checkpoints only carry ``operation_rss_delta_mb``)."""
    key = "operation_memory_mb" if row is None or "operation_memory_mb" in row else "operation_rss_delta_mb"
    return fmt_pair(row, memory_key=key, flag=flag)


TABLE_ORDERS = (("raw", "", "Indexed"), ("sorted", "_presorted", "Presorted"))


def write_tables(payload: dict[str, Any], tables_dir: Path) -> None:
    """One table per input ordering: ``preprocessing_table.*`` (Indexed) and ``..._presorted.*``."""
    tables_dir.mkdir(parents=True, exist_ok=True)
    rows = payload.get("results", [])
    for order, suffix, title in TABLE_ORDERS:
        order_rows = [r for r in rows if r.get("order", "raw") == order]
        size = select_largest_size(order_rows)
        if size is None:
            continue
        write_order_table(order_rows, order, suffix, title, size, tables_dir)
    fixed_pairs = [r for r in rows if r.get("size") == "fixed_pair" and r.get("order") == "none"]
    if fixed_pairs:
        write_csv_rows(tables_dir / "preprocessing_fixed_pairs.csv", [
            {"operation": row["operation"], "backend": row["backend"], "status": row["status"],
             "time_memory": comparison_cell(row)} for row in fixed_pairs
        ])


def write_order_table(rows: list[dict[str, Any]], order: str, suffix: str, title: str, size: int, tables_dir: Path) -> None:
    by_key = row_map(rows, order)
    table_rows = []
    for spec in PREPROCESSING_METRICS:
        operation = spec.name
        pandas_row = by_key.get(("fastmob", "pandas", operation, size))
        polars_row = by_key.get(("fastmob", "polars", operation, size))
        comp_lib, comp_row = best_comparison(operation, size, by_key)
        fast_for_speedup = polars_row if polars_row and polars_row.get("status") == "ok" else pandas_row
        reference = (pandas_row or polars_row or {}).get("output_digest")
        flag = "*" if comp_row is not None and common_measure.digests_disagree(reference, comp_row.get("output_digest")) else ""
        table_rows.append(
            {
                "operation": operation,
                "input_output": INPUT_OUTPUT.get(operation, "Trajectory -> Result"),
                "comparison_library": comp_lib,
                "comparison_time_memory": comparison_cell(comp_row, flag),
                "fastmob_pandas_time_memory": comparison_cell(pandas_row),
                "fastmob_polars_time_memory": comparison_cell(polars_row),
                "speedup": fmt_speedup(comp_row, fast_for_speedup),
            }
        )
    write_csv_rows(tables_dir / f"preprocessing_table{suffix}.csv", table_rows)
    write_latex_table(
        tables_dir / f"preprocessing_table{suffix}.tex",
        caption=f"Runtime and memory for pre-/post-processing operations {rows_phrase(size)} ({title} input).",
        label=f"tab:preprocessing_benchmark{suffix}",
        columns=[
            ("operation", "Operation"),
            ("input_output", "Input $\\rightarrow$ Output"),
            ("comparison_library", "Comparison"),
            ("comparison_time_memory", "Comparison s / MB"),
            ("fastmob_pandas_time_memory", "Fastmob pandas s / MB"),
            ("fastmob_polars_time_memory", "Fastmob polars s / MB"),
            ("speedup", "Speedup"),
        ],
        rows=table_rows,
        note=(
            "Cells: mean seconds / peak-RSS increase in MB; speedup = comparison mean over fastmob mean "
            "(polars when available). n/a: no analogue or environment; >timeout: exceeded the case limit; "
            "*: output row count differs from fastmob's."
        ),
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
        help="'1' pins every library to one thread (POLARS_MAX_THREADS/RAYON/OMP/MKL/OPENBLAS=1) and writes to a "
        "separate *_threads1 results directory; 'default' leaves each library's own parallelism.",
    )
    parser.add_argument("--no-fresh-input", action="store_true", help="Reuse one input object across iterations (not recommended).")
    parser.add_argument("--library", choices=LIBRARIES, default="fastmob")
    parser.add_argument("--backend", choices=FASTMOB_BACKENDS, default=None)
    parser.add_argument("--operation", default="filter")
    parser.add_argument("--size", type=int, default=4_000_000)
    parser.add_argument("--iterations", type=int, default=DEFAULT_ITERATIONS)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(DEFAULT_SIZES))
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument(
        "--order",
        choices=["raw", "sorted", "both", "none"],
        default="raw",
        help="'sorted' = Presorted: the sorted file, with the presorted/is_sorted kwarg for fastmob ops that take it. "
        "'raw' = Indexed: the genuinely unsorted counterpart file (or a seeded shuffle of the same head for "
        "sub-full sizes), no kwarg -- for EVERY library. 'both' runs both.",
    )
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--operations", choices=[spec.name for spec in PREPROCESSING_METRICS], nargs="+")
    parser.add_argument("--case-libraries", choices=LIBRARIES, nargs="+", default=None)
    parser.add_argument("--case-backends", choices=[*FASTMOB_BACKENDS, "none"], nargs="+", default=None)
    parser.add_argument("--tables-from", dest="results_json", type=Path, default=None)
    parser.add_argument("--checkpoint-dir", type=Path, default=None)
    parser.add_argument("--rerun", action="store_true", help="Recompute cases even when checkpoint JSON exists.")
    parser.add_argument(
        "--rerun-statuses",
        choices=["ok", "skipped", "error", "timeout"],
        nargs="+",
        default=None,
        help="Recompute only existing checkpoints with one of these statuses.",
    )
    parser.add_argument("--list-cases", action="store_true", help="List case identities as JSON and exit")
    parser.add_argument("--case-timeout-seconds", type=float, default=common_runner.DEFAULT_CHILD_TIMEOUT)
    args = parser.parse_args(argv)
    if (args.rung or args.rungs) and args.ladder is None:
        parser.error("--rung and --rungs require --ladder")
    if args.order == "none" and (not args.child_mode or args.operation not in DISTANCE_OPERATIONS):
        parser.error("order 'none' is reserved for fixed-pair distance children")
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
