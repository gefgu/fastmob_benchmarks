"""trajectory_hierarchy benchmark: fastmob's Positionfixes -> Staypoints -> Triplegs ->
Trips -> Tours (+ Locations) pipeline, timed per-stage in-process.

Call order and return shapes verified directly against fastmob's nightly-branch source
(`fastmob/core/{positionfixes,staypoints,triplegs,trips,tours}_dataframe.py`), which unlike
trackintel returns a single new object per stage rather than an updated-input tuple:

    pfs.generate_staypoints(...)              -> sp
    sp.create_activity_flag(...)              -> sp_activity      (adds 'activity')
    sp_activity.generate_locations(...)       -> (locs, sp_loc)    (adds 'location_id', keeps 'activity')
    pfs.generate_triplegs(sp, ...)            -> tpls
    tpls.generate_trips(sp_loc, ...)          -> trips             (needs sp's 'activity' col)
    trips.generate_tours(sp_loc)              -> tours             (needs sp's 'location_id' + 'staypoint_id')

Run through a fastmob nightly build's interpreter, e.g.:
    /mnt/raid5/gustavo/fastmob/.venv/bin/python \
        benchmarks/trajectory_hierarchy/compute_fastmob.py \
        --data data/geolife_sorted_n5.csv --label n5 --backend pandas
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import error_stage, run_timed_stage, write_json  # noqa: E402

# Parameter equivalence with trackintel (see README): spatial_radius_km=0.1 <-> dist_threshold=100m,
# minutes_for_a_stop=20.0 <-> time_threshold=20.0, epsilon_km=0.1 <-> epsilon=100m, min_samples=1 <-> num_samples=1.
SPATIAL_RADIUS_KM = 0.1
MINUTES_FOR_A_STOP = 20.0
TIME_THRESHOLD_MIN = 20.0
GAP_THRESHOLD_MIN = 15.0
EPSILON_KM = 0.1
MIN_SAMPLES = 1


def load_positionfixes(data_path: Path, backend: str):
    from fastmob.core import Positionfixes

    if backend == "polars":
        import polars as pl

        df = pl.read_csv(data_path, try_parse_dates=True)
    else:
        import pandas as pd

        df = pd.read_csv(data_path)
        df["check-in_time"] = pd.to_datetime(df["check-in_time"])

    # Column names ('user'/'check-in_time'/'latitude'/'longitude') are already in fastmob's
    # auto-detection candidate lists (see benchmarks/trajectory/speed_suite.py upstream), so
    # no renaming is needed.
    return Positionfixes(df, sort=True)


def run_pipeline(pfs, iterations: int) -> dict:
    stages: dict[str, dict] = {}

    def stage_staypoints():
        # no_data_for_minutes must match trackintel's gap_threshold (default 1e12 = effectively
        # disabled otherwise, unlike trackintel's default gap_threshold=15) -- both parameters
        # exclude a stay from spanning a tracking gap longer than this many minutes.
        return pfs.generate_staypoints(
            spatial_radius_km=SPATIAL_RADIUS_KM,
            minutes_for_a_stop=MINUTES_FOR_A_STOP,
            no_data_for_minutes=GAP_THRESHOLD_MIN,
        )

    print("Stage: generate_staypoints")
    sp, stages["generate_staypoints"] = run_timed_stage(stage_staypoints, iterations=iterations)
    print(f"  -> {len(sp):,} staypoints from {len(pfs):,} positionfixes")

    def stage_activity_flag():
        return sp.create_activity_flag(method="time_threshold", time_threshold_min=TIME_THRESHOLD_MIN)

    print("Stage: create_activity_flag")
    sp_activity, stages["create_activity_flag"] = run_timed_stage(stage_activity_flag, iterations=iterations)

    def stage_locations():
        return sp_activity.generate_locations(epsilon_km=EPSILON_KM, min_samples=MIN_SAMPLES, agg_level="user")

    print("Stage: generate_locations")
    (locs, sp_loc), stages["generate_locations"] = run_timed_stage(stage_locations, iterations=iterations)
    print(f"  -> {len(locs):,} locations")

    def stage_triplegs():
        return pfs.generate_triplegs(sp, gap_threshold_min=GAP_THRESHOLD_MIN)

    print("Stage: generate_triplegs")
    tpls, stages["generate_triplegs"] = run_timed_stage(stage_triplegs, iterations=iterations)
    print(f"  -> {len(tpls):,} triplegs")

    def stage_trips():
        return tpls.generate_trips(sp_loc, gap_threshold_min=GAP_THRESHOLD_MIN)

    print("Stage: generate_trips")
    trips, stages["generate_trips"] = run_timed_stage(stage_trips, iterations=iterations)
    print(f"  -> {len(trips):,} trips")

    def stage_tours():
        return trips.generate_tours(sp_loc)

    print("Stage: generate_tours")
    try:
        tours, stages["generate_tours"] = run_timed_stage(stage_tours, iterations=iterations)
        print(f"  -> {len(tours):,} tours")
    except Exception as exc:  # noqa: BLE001
        print(f"  error: {exc}")
        stages["generate_tours"] = error_stage(str(exc))

    return stages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--label", required=True)
    parser.add_argument("--backend", choices=["pandas", "polars"], default="pandas")
    parser.add_argument("--iterations", type=int, default=3)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent / "results" / "raw")
    args = parser.parse_args()

    pfs = load_positionfixes(args.data, args.backend)
    print(f"Loaded {len(pfs):,} positionfixes for tier '{args.label}' (backend={args.backend})")

    stages = run_pipeline(pfs, args.iterations)

    payload = {
        "metadata": {
            "library": "fastmob",
            "backend": args.backend,
            "label": args.label,
            "data_path": str(args.data),
            "n_positionfixes": len(pfs),
            "iterations": args.iterations,
            "params": {
                "spatial_radius_km": SPATIAL_RADIUS_KM,
                "minutes_for_a_stop": MINUTES_FOR_A_STOP,
                "time_threshold_min": TIME_THRESHOLD_MIN,
                "gap_threshold_min": GAP_THRESHOLD_MIN,
                "epsilon_km": EPSILON_KM,
                "min_samples": MIN_SAMPLES,
            },
        },
        "stages": stages,
    }
    output_path = args.output_dir / f"fastmob_{args.backend}_{args.label}.json"
    write_json(payload, output_path)
    print(f"\nWrote {output_path}")


if __name__ == "__main__":
    main()
