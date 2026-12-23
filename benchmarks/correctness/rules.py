"""Tier-1 pairing decisions recorded in run_plan.md section 8."""

NOT_EQUIVALENT = {
    ("preprocessing", "compress", "movingpandas"): "Drops points instead of merging them",
    ("preprocessing", "simplify_douglas_peucker", "movingpandas"): "Planar tolerance in degrees",
    ("preprocessing", "compress", "pymove"): "Collapses detected stop segments only and keeps moving points",
    ("preprocessing", "stay_locations", "pymove"): "Labels points in stop segments instead of returning stay locations",
    ("preprocessing", "segment_stop", "pymove"): "Splits at adjacent-point distance and labels stops by summed time",
    ("measures", "distance_straight_line", "ptrail"): "Distance from start instead of cumulative path length",
    ("measures", "distance_straight_line", "tracktable"): "End-to-end distance instead of cumulative path length",
    ("measures", "jump_lengths", "humobi"): "Planar distances in degrees",
    ("measures", "jump_lengths", "trackintel"): "Distances on staypoints",
    ("measures", "radius_of_gyration", "humobi"): "Planar distances in degrees",
    ("measures", "radius_of_gyration", "movingpandas"): "Harness-written computation using planar degrees",
    ("measures", "radius_of_gyration", "trackintel"): "Gyration on staypoints",
    ("measures", "home_location", "transbigdata"): "Stay-duration grid method",
    ("measures", "work_location", "trackintel"): "OSNA method on staypoints",
    ("measures", "work_location", "transbigdata"): "Distinct trip and stay workflow",
    ("measures", "mean_square_displacement", "humobi"): "Per-user time evolution",
    ("measures", "visits_per_location", "humobi"): "Wired to a travelled-distance distribution",
    ("measures", "od_matrix", "humobi"): "Flow totals per cell lack origin-destination pairs",
    ("measures", "od_matrix", "transbigdata"): "OD aggregated to a 500 m grid",
}

CANONICAL = {
    "preprocessing": {"filter", "simplify_douglas_peucker", "segment_stop", "interpolate_linear"},
    "measures": set(),
}
