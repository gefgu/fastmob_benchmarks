"""trajectory_hierarchy benchmark: trackintel's Positionfixes -> Staypoints -> Triplegs ->
Trips -> Tours (+ Locations) pipeline, timed per-stage in-process.

Call order and return shapes verified directly against the installed trackintel==1.4.2
package (`trackintel/preprocessing/{positionfixes,staypoints,triplegs,trips}.py`):

    pfs.generate_staypoints(...)         -> (pfs, sp)
    sp.create_activity_flag(...)         -> sp                 (adds 'is_activity')
    sp.generate_locations(...)           -> (sp, locs)          (adds 'location_id')
    pfs.generate_triplegs(sp, ...)       -> (pfs, tpls)
    tpls.generate_trips(sp, ...)         -> (sp, tpls, trips)
    trips.generate_tours(staypoints=sp)  -> (trips, tours)

Run through trackintel's own environment (`scripts/setup_benchmark_env.sh`; `$TRACKINTEL_PYTHON`
overrides `.venvs/trackintel`):
    $TRACKINTEL_PYTHON benchmarks/trajectory_hierarchy/compute_trackintel.py \
        --data data/geolife_sorted_n5.csv --label n5
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd
import trackintel as ti

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import error_stage, run_timed_stage, write_json  # noqa: E402

# Parameter equivalence with fastmob (see README): dist_threshold=100m <-> spatial_radius_km=0.1,
# time_threshold/minutes_for_a_stop=20.0, epsilon=100m <-> epsilon_km=0.1, num_samples=1 <-> min_samples=1.
DIST_THRESHOLD_M = 100
TIME_THRESHOLD_MIN = 20.0
GAP_THRESHOLD_MIN = 15.0
EPSILON_M = 100
NUM_SAMPLES = 1


def load_positionfixes(data_path: Path) -> "ti.Positionfixes":
    df = pd.read_csv(data_path)
    df["tracked_at"] = pd.to_datetime(df["check-in_time"], utc=True)
    gdf = gpd.GeoDataFrame(
        df, geometry=gpd.points_from_xy(df["longitude"], df["latitude"]), crs="EPSG:4326"
    )
    gdf = gdf.rename(columns={"user": "user_id"})[["user_id", "tracked_at", "geometry"]]
    gdf = gdf.sort_values(["user_id", "tracked_at"], kind="mergesort").reset_index(drop=True)
    return ti.Positionfixes(gdf)


def run_pipeline(pfs, iterations: int) -> dict:
    stages: dict[str, dict] = {}

    def stage_staypoints():
        return pfs.generate_staypoints(
            method="sliding",
            dist_threshold=DIST_THRESHOLD_M,
            time_threshold=TIME_THRESHOLD_MIN,
            gap_threshold=GAP_THRESHOLD_MIN,
        )

    print("Stage: generate_staypoints")
    (pfs_sp, sp), stages["generate_staypoints"] = run_timed_stage(stage_staypoints, iterations=iterations)
    print(f"  -> {len(sp):,} staypoints from {len(pfs):,} positionfixes")

    def stage_activity_flag():
        return sp.create_activity_flag(method="time_threshold", time_threshold=TIME_THRESHOLD_MIN)

    print("Stage: create_activity_flag")
    sp_flagged, stages["create_activity_flag"] = run_timed_stage(stage_activity_flag, iterations=iterations)

    def stage_locations():
        return sp_flagged.generate_locations(
            method="dbscan", epsilon=EPSILON_M, num_samples=NUM_SAMPLES, agg_level="user"
        )

    print("Stage: generate_locations")
    (sp_loc, locs), stages["generate_locations"] = run_timed_stage(stage_locations, iterations=iterations)
    print(f"  -> {len(locs):,} locations")

    def stage_triplegs():
        return pfs_sp.generate_triplegs(staypoints=sp, method="between_staypoints", gap_threshold=GAP_THRESHOLD_MIN)

    print("Stage: generate_triplegs")
    (pfs_tpl, tpls), stages["generate_triplegs"] = run_timed_stage(stage_triplegs, iterations=iterations)
    print(f"  -> {len(tpls):,} triplegs")

    def stage_trips():
        return tpls.generate_trips(sp_loc, gap_threshold=GAP_THRESHOLD_MIN)

    print("Stage: generate_trips")
    (sp_trip, tpls_trip, trips), stages["generate_trips"] = run_timed_stage(stage_trips, iterations=iterations)
    print(f"  -> {len(trips):,} trips")

    def stage_tours():
        return trips.generate_tours(staypoints=sp_trip)

    print("Stage: generate_tours")
    try:
        (trips_tour, tours), stages["generate_tours"] = run_timed_stage(stage_tours, iterations=iterations)
        print(f"  -> {len(tours):,} tours")
    except Exception as exc:  # noqa: BLE001
        print(f"  error: {exc}")
        stages["generate_tours"] = error_stage(str(exc))

    return stages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--label", required=True)
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent / "results" / "raw")
    args = parser.parse_args()

    pfs = load_positionfixes(args.data)
    print(f"Loaded {len(pfs):,} positionfixes for tier '{args.label}'")

    stages = run_pipeline(pfs, args.iterations)

    payload = {
        "metadata": {
            "library": "trackintel",
            "label": args.label,
            "data_path": str(args.data),
            "n_positionfixes": len(pfs),
            "iterations": args.iterations,
            "params": {
                "dist_threshold_m": DIST_THRESHOLD_M,
                "time_threshold_min": TIME_THRESHOLD_MIN,
                "gap_threshold_min": GAP_THRESHOLD_MIN,
                "epsilon_m": EPSILON_M,
                "num_samples": NUM_SAMPLES,
            },
        },
        "stages": stages,
    }
    output_path = args.output_dir / f"trackintel_{args.label}.json"
    write_json(payload, output_path)
    print(f"\nWrote {output_path}")


if __name__ == "__main__":
    main()
