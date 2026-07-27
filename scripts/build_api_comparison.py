"""Builds FASTMOB_API_COMPARISION.csv: one row per fastmob public function/
capability, one column per benchmark library, cell = the closest-match
function/method name in that library (or empty if none).

This mapping is manually curated (semantic matching across mobility-domain
functions is not reliable to fully automate), informed by:
  - fastmob/API_COVERAGE.md (row source)
  - each <library>/API_COVERAGE.md in this repo (candidate matches)
  - fastmob/benchmarks/skmob_public_api_catalog.json (authoritative
    fastmob<->skmob name mapping, written by the fastmob project itself)
  - fastmob/benchmarks/movingpandas_skmob_api_catalog.json (authoritative
    skmob<->movingpandas relationship catalog, reused here since fastmob's
    names mirror skmob's)

A cell is filled only for a genuine close match (same or near-equivalent
operation on similar input). Loose/partial analogues are still included
but noted as such in the companion .md; no-equivalent cells are left empty.
"""
import csv

LIBS = [
    "HuMobi",
    "MovingPandas",
    "PTRAIL",
    "PyMove",
    "scikit-mobility",
    "stplanr",
    "trackintel",
    "Tracktable",
    "TransBigData",
    "MoveTK",
]

# category, fastmob_name, {lib: match}
ROWS = [
# ---- individual measures ----
("individual measure", "distance_straight_line", {
    "MovingPandas": "TrajectoryCollection.add_distance",
    "PTRAIL": "KinematicFeatures.create_distance_from_start_column",
    "scikit-mobility": "skmob.measures.individual.distance_straight_line",
    "Tracktable": "geomath.end_to_end_distance",
}),
("individual measure", "home_location", {
    "PyMove": "join_with_home_by_id",
    "scikit-mobility": "skmob.measures.individual.home_location",
    "TransBigData": "mobile_identify_home",
}),
("individual measure", "jump_lengths", {
    "HuMobi": "humobi.measures.collective.jump_lengths",
    "MovingPandas": "TrajectoryCollection.add_distance",
    "PTRAIL": "KinematicFeatures.create_distance_column",
    "scikit-mobility": "skmob.measures.individual.jump_lengths",
    "trackintel": "geogr.calculate_distance_matrix / Positionfixes.calculate_distance_matrix",
    "Tracktable": "geomath.distance",
    "TransBigData": "getdistance",
    "MoveTK": "movetk::geom::ComputeLength",
}),
("individual measure", "k_radius_of_gyration", {
    "scikit-mobility": "skmob.measures.individual.k_radius_of_gyration",
}),
("individual measure", "max_distance_from_home", {
    "scikit-mobility": "skmob.measures.individual.max_distance_from_home",
}),
("individual measure", "maximum_distance", {
    "MovingPandas": "TrajectoryCollection.add_distance (derived, max of)",
    "scikit-mobility": "skmob.measures.individual.maximum_distance",
}),
("individual measure", "number_of_locations", {
    "HuMobi": "humobi.measures.individual.num_of_distinct_locations",
    "PTRAIL": "KinematicFeatures.get_number_of_locations",
    "scikit-mobility": "skmob.measures.individual.number_of_locations",
}),
("individual measure", "number_of_visits", {
    "scikit-mobility": "skmob.measures.individual.number_of_visits",
}),
("individual measure", "radius_of_gyration", {
    "HuMobi": "humobi.measures.individual.radius_of_gyration",
    "scikit-mobility": "skmob.measures.individual.radius_of_gyration",
    "trackintel": "metrics.radius_gyration",
    "Tracktable": "geomath.radius_of_gyration",
}),
("individual measure", "waiting_times", {
    "HuMobi": "humobi.measures.individual.waiting_times",
    "MovingPandas": "TrajectoryCollection.add_timedelta",
    "scikit-mobility": "skmob.measures.individual.waiting_times",
}),
("individual measure", "random_entropy", {
    "HuMobi": "humobi.measures.individual.random_entropy",
    "scikit-mobility": "skmob.measures.individual.random_entropy",
}),
("individual measure", "uncorrelated_entropy", {
    "HuMobi": "humobi.measures.individual.unc_entropy",
    "scikit-mobility": "skmob.measures.individual.uncorrelated_entropy",
}),
("individual measure", "real_entropy", {
    "HuMobi": "humobi.measures.individual.real_entropy",
    "scikit-mobility": "skmob.measures.individual.real_entropy",
}),
("individual measure", "trajectory_entropy", {
    "TransBigData": "entropy",
}),
("individual measure", "trajectory_predictability", {
    "HuMobi": "humobi.measures.individual.real_predictability",
}),
("individual measure", "location_frequency", {
    "HuMobi": "humobi.measures.individual.visitation_frequency",
    "scikit-mobility": "skmob.measures.individual.location_frequency",
}),
("individual measure", "individual_mobility_network", {
    "scikit-mobility": "skmob.measures.individual.individual_mobility_network",
}),
("individual measure", "recency_rank", {
    "scikit-mobility": "skmob.measures.individual.recency_rank",
}),
("individual measure", "frequency_rank", {
    "scikit-mobility": "skmob.measures.individual.frequency_rank",
}),
("individual measure", "regularity", {
    "HuMobi": "humobi.measures.individual.regularity",
}),
("individual measure", "mean_area_volume", {}),
("individual measure", "diversity", {}),
("individual measure", "fast_diversity", {}),
("individual measure", "compute_profiles", {}),
("individual measure", "exploration_profiling", {}),
("individual measure", "intermittance_and_degree_of_return", {}),
("individual measure", "jump_lengths_km", {}),
("individual measure", "radius_of_gyration_km", {}),

# ---- collective measures ----
("collective measure", "mean_square_displacement", {
    "HuMobi": "humobi.measures.individual.mean_square_displacement",
    "scikit-mobility": "skmob.measures.collective.mean_square_displacement",
}),
("collective measure", "visits_per_location", {
    "HuMobi": "humobi.measures.individual.visitation_frequency",
    "scikit-mobility": "skmob.measures.collective.visits_per_location",
}),
("collective measure", "homes_per_location", {
    "scikit-mobility": "skmob.measures.collective.homes_per_location",
}),
("collective measure", "visits_per_time_unit", {
    "scikit-mobility": "skmob.measures.collective.visits_per_time_unit",
}),
("collective measure", "random_location_entropy", {
    "scikit-mobility": "skmob.measures.collective.random_location_entropy",
}),
("collective measure", "uncorrelated_location_entropy", {
    "scikit-mobility": "skmob.measures.collective.uncorrelated_location_entropy",
}),
("collective measure", "od_matrix", {
    "HuMobi": "humobi.measures.collective.flows",
    "stplanr": "od_to_odmatrix / odmatrix_to_od",
    "TransBigData": "odagg_grid / odagg_shape",
}),
("collective measure", "od_metrics_per_area", {}),
("collective measure", "common_part_of_commuters", {
    "scikit-mobility": "skmob.measures.evaluation.common_part_of_commuters",
}),
("collective measure", "common_part_of_commuters_distance", {
    "scikit-mobility": "skmob.measures.evaluation.common_part_of_commuters_distance",
}),
("collective measure", "common_part_of_links", {
    "scikit-mobility": "skmob.measures.evaluation.common_part_of_links",
}),
("collective measure", "od_matrix_common_part_of_commuters", {}),
("collective measure", "trajectory_common_part_of_commuters", {}),
("collective measure", "trajectory_common_part_of_commuters_multi", {}),
("collective measure", "co_presence_graph_from_visits", {}),
("collective measure", "graph_from_edges", {}),
("collective measure", "NetworkGraph", {}),
("collective measure", "clustering_coefficients", {}),
("collective measure", "topological_overlap", {}),
("collective measure", "degree_preserving_random_graph", {}),
("collective measure", "random_persistence", {}),
("collective measure", "infer_social_ties", {}),

# ---- motifs / activity ----
("motif / activity", "discover_daily_motifs_from_agents", {}),
("motif / activity", "compute_daily_motifs_distribution", {}),
("motif / activity", "motif_distribution_jensen_shannon_divergence", {}),
("motif / activity", "daily_activity_distribution", {
    "TransBigData": "plot_activity (visual only, no distribution function)",
}),
("motif / activity", "activity_transition_matrix", {}),
("motif / activity", "activity_transition_matrix_jensen_shannon_divergence", {}),
("motif / activity", "activity_distribution_jensen_shannon_divergence", {}),
("motif / activity", "visit_purpose_distribution", {}),

# ---- visitation-law / power-law fitting ----
("visitation-law fitting", "fit_visitation_law", {}),
("visitation-law fitting", "fit_values_to_truncated_powerlaw", {}),
("visitation-law fitting", "log_truncated_powerlaw", {}),
("visitation-law fitting", "visitation_law_curve", {}),
("visitation-law fitting", "bin_visitation_law_data", {}),
("visitation-law fitting", "compute_visitation_law_data", {}),
("visitation-law fitting", "stvd_emd", {}),
("visitation-law fitting", "daily_location_lognormal_fit", {}),

# ---- evaluation / statistics ----
("evaluation / statistics", "r_squared", {
    "scikit-mobility": "skmob.measures.evaluation.r_squared",
}),
("evaluation / statistics", "rmse", {
    "scikit-mobility": "skmob.measures.evaluation.rmse",
}),
("evaluation / statistics", "nrmse", {
    "scikit-mobility": "skmob.measures.evaluation.nrmse",
}),
("evaluation / statistics", "mse", {
    "scikit-mobility": "skmob.measures.evaluation.mse",
}),
("evaluation / statistics", "max_error", {
    "scikit-mobility": "skmob.measures.evaluation.max_error",
}),
("evaluation / statistics", "information_gain", {
    "scikit-mobility": "skmob.measures.evaluation.information_gain",
}),
("evaluation / statistics", "pearson_correlation", {
    "scikit-mobility": "skmob.measures.evaluation.pearson_correlation",
}),
("evaluation / statistics", "spearman_correlation", {
    "scikit-mobility": "skmob.measures.evaluation.spearman_correlation",
}),
("evaluation / statistics", "kullback_leibler_divergence", {
    "scikit-mobility": "skmob.measures.evaluation.kullback_leibler_divergence",
}),
("evaluation / statistics", "jensen_shannon_divergence", {}),
("evaluation / statistics", "wasserstein_distance", {}),
("evaluation / statistics", "column_distribution_jensen_shannon_divergence", {}),
("evaluation / statistics", "column_distribution_wasserstein_distance", {}),
("evaluation / statistics", "histogram_jensen_shannon_divergence", {}),
("evaluation / statistics", "matrix_jensen_shannon_divergence", {}),
("evaluation / statistics", "profile_metric_wasserstein_distance", {}),
("evaluation / statistics", "radius_of_gyration_wasserstein_distance", {}),
("evaluation / statistics", "time_bin_matrix_jensen_shannon_divergence", {}),
("evaluation / statistics", "visits_per_user_jensen_shannon_divergence", {}),
("evaluation / statistics", "visits_per_user_wasserstein_distance", {}),
("evaluation / statistics", "dwell_time_wasserstein_distance", {}),
("evaluation / statistics", "distribution_summary", {}),
("evaluation / statistics", "safe_wasserstein", {}),

# ---- preprocessing ----
("preprocessing", "filter", {
    "MovingPandas": "OutlierCleaner / SpeedSplitter",
    "PTRAIL": "Filters.hampel_outlier_detection (fastmob's method=\"hampel\" ports this directly) / Filters.filter_by_max_speed (and other filter_by_* variants)",
    "PyMove": "clean_gps_jumps_by_distance",
    "scikit-mobility": "skmob.preprocessing.filtering.filter",
    "trackintel": "preprocessing.util.applyParallel + geogr.filter.spatial_filter",
    "MoveTK": "movetk::outlierdetection::OutlierDetection (fastmob's method=\"greedy\"/\"smart_greedy\"/\"zheng\" port Greedy/SmartGreedy/Zheng directly; OutputSensitive not yet implemented)",
}),
("preprocessing", "compress", {
    "MovingPandas": "MinDistanceGeneralizer.generalize",
    "PTRAIL": "preprocessing.filters (redundant-point removal, no direct compress)",
    "PyMove": "preprocessing.compression.compress",
    "scikit-mobility": "skmob.preprocessing.compression.compress",
    "MoveTK": "movetk::simplification::DouglasPeucker / ImaiIri / Agarwal / ChanChin",
}),
("preprocessing", "simplify", {
    "MovingPandas": "DouglasPeuckerGeneralizer / TopDownTimeRatioGeneralizer / MinDistanceGeneralizer / MinTimeDeltaGeneralizer / MaxDistanceGeneralizer (fastmob's method=\"douglas_peucker\"/\"top_down_time_ratio\"/\"min_distance\"/\"min_time_delta\"/\"max_distance\" port these directly)",
    "MoveTK": "movetk::simplification::DouglasPeucker / ChanChin / ImaiIri (fastmob's method=\"chan_chin\"/\"imai_iri\" port these directly; Agarwal not yet implemented)",
}),
("preprocessing", "segment", {
    "MovingPandas": "AngleChangeSplitter / ObservationGapSplitter / SpeedSplitter / StopSplitter / TemporalSplitter / ValueChangeSplitter (fastmob's method=\"angle_change\"/\"observation_gap\"/\"speed\"/\"stop\"/\"temporal\"/\"value_change\" port all six directly)",
}),
("preprocessing", "stay_locations", {
    "HuMobi": "humobi.preprocessing.filters.stop_detection",
    "MovingPandas": "TrajectoryStopDetector.get_stop_points",
    "PyMove": "preprocessing.stay_point_detection.create_or_update_move_and_stop_by_radius",
    "scikit-mobility": "skmob.preprocessing.detection.stay_locations",
    "trackintel": "Positionfixes.generate_staypoints",
    "TransBigData": "traj_stay_move / mobile_stay_duration",
    "MoveTK": "movetk::segmentation::BrownianBridge (stop model, not point detector)",
}),
("preprocessing", "cluster", {
    "PyMove": "clustering.dbscan_clustering",
    "scikit-mobility": "skmob.preprocessing.clustering.cluster",
    "Tracktable": "cluster_trajectories / compute_cluster_labels (DBSCAN over trajectories)",
    "MoveTK": "movetk::clustering::SubTrajectoryClustering",
}),
("preprocessing", "predict_transport_mode", {
    "trackintel": "trackintel.analysis.predict_transport_mode / Triplegs.predict_transport_mode (exact name match; fastmob's own docstring cites trackintel's predict_transport_mode as its reference)",
}),
("preprocessing", "calculate_modal_split", {
    "trackintel": "trackintel.analysis.calculate_modal_split / Triplegs.calculate_modal_split (exact name match)",
}),
("preprocessing", "create_activity_flag", {
    "trackintel": "trackintel.analysis.create_activity_flag / Staypoints.create_activity_flag (exact name match; fastmob's own docstring cites trackintel's create_activity_flag as its reference)",
}),
("preprocessing", "identify_locations", {
    "trackintel": "trackintel.analysis.location_identifier(method=\"FREQ\") / freq_method (per-user home/work labeling by visit frequency; fastmob's own docstring cites trackintel's location_identifier(method=\"FREQ\") as its reference)",
}),
("preprocessing", "cdr_to_trips_df", {}),
("preprocessing", "cdr_to_visitation_df", {}),
("preprocessing", "trajectory_to_od", {
    "scikit-mobility": "TrajDataFrame.to_flowdataframe",
}),
("preprocessing", "latlng_to_h3", {
    "TransBigData": "geohash_encode (geohash grid code, not H3, but same row-level lat/lng -> spatial-cell-id purpose)",
}),

# ---- trajectory hierarchy (fastmob.core: Positionfixes -> Staypoints -> Triplegs/Locations
# -> Trips -> Tours, mirroring trackintel's own identically-named model classes and
# generate_* method names function-for-function) ----
("trajectory hierarchy", "Positionfixes", {
    "trackintel": "trackintel.model.positionfixes.Positionfixes (generate_staypoints, generate_triplegs -- same method names as fastmob's own)",
}),
("trajectory hierarchy", "Staypoints", {
    "trackintel": "trackintel.model.staypoints.Staypoints (generate_locations, generate_trips, create_activity_flag -- same method names as fastmob's own)",
}),
("trajectory hierarchy", "Triplegs", {
    "trackintel": "trackintel.model.triplegs.Triplegs (predict_transport_mode, calculate_modal_split, generate_trips -- same method names as fastmob's own)",
}),
("trajectory hierarchy", "Trips", {
    "trackintel": "trackintel.model.trips.Trips / TripsDataFrame (generate_tours)",
}),
("trajectory hierarchy", "Tours", {
    "trackintel": "trackintel.model.tours.Tours",
}),
("trajectory hierarchy", "Locations", {
    "trackintel": "trackintel.model.locations.Locations",
}),

# ---- trajectory (fastmob.trajectory: interpolation + pairwise distance/similarity) ----
("trajectory", "interpolate", {
    "MoveTK": "movetk::interpolation::Interpolator<linear_interpolator_tag> / <kinematic_interpolator_tag> / RandomInterpolator (fastmob's method=\"linear\"/\"kinematic\"/\"random_walk\" port these three strategies directly; method=\"cubic_spline\" is fastmob's own addition, not from MoveTK)",
    "PTRAIL": "Interpolation.interpolate_position (fastmob's method=\"linear\"/\"cubic_spline\"/\"kinematic\"/\"random_walk\" port all four of PTRAIL's own ip_type values directly)",
}),
("trajectory", "interpolate_at", {
    "MovingPandas": "Trajectory.get_position_at / interpolate_position_at (fastmob's method=\"linear\"/\"nearest\" port get_position_at's method=\"interpolated\"/\"nearest\" directly)",
}),
("trajectory", "trajectory_distance", {
    "MoveTK": "movetk::metric::Discrete_Frechet / Discrete_Hausdorff, movetk::similarity::LongestCommonSubSequence (fastmob's method=\"frechet\"/\"hausdorff\"/\"lcss\" port these three directly; MoveTK's own similarity/DynamicTimeWarping.h is a 0-byte stub in this checkout, so fastmob's method=\"dtw\" has no working MoveTK implementation to port from)",
    "MovingPandas": "Trajectory.hausdorff_distance (Euclidean on planar/CRS units vs. fastmob's haversine great-circle distance)",
    "trackintel": "geogr.calculate_distance_matrix(dist_metric=\"dtw\"/\"frechet\") (both delegate to the third-party similaritymeasures package, the same reference fastmob's own correctness tests validate method=\"dtw\"/\"frechet\" against)",
}),
("trajectory", "smooth", {
    "TransBigData": "traj_smooth (\"Smooth Trajectory Using Kalman Filter\" -- same Kalman constant-velocity approach as fastmob's method=\"kalman_cv\")",
}),
("trajectory", "cluster_trajectory_shapes", {
    "Tracktable": "applications.cluster.cluster_trajectories_shape (box-DBSCAN over a per-trajectory distance-geometry/cotravel feature vector, same shape-clustering concept as fastmob's own)",
}),
("trajectory", "cluster_trajectory_shapes_from_segments", {
    "Tracktable": "applications.cluster.cluster_trajectories_shape (same underlying shape-clustering kernel, applied per pre-segmented group instead of per independent trajectory)",
}),

# ---- network (road/rail graph construction + routing) ----
("network", "fetch_road_network", {
    "stplanr": "overline / overline2 / rnet_* (route-network graph construction from line geometries; fastmob builds directly from raw Overture road segments)",
}),
("network", "build_road_graph", {
    "stplanr": "overline / overline2 / rnet_* (route-network graph construction, cached to disk)",
}),
("network", "fetch_rail_network", {
    "TransBigData": "metro_network / split_subwayline",
}),
("network", "build_rail_graph", {
    "TransBigData": "metro_network / split_subwayline (cached to disk)",
}),
("network", "RoadNetwork", {
    "stplanr": "route / route_dodgr / route_osrm / route_google",
}),
("network", "snap_locations_to_graph", {
    "TransBigData": "traj_mapmatch",
}),
("network", "od_desire_lines", {
    "stplanr": "od_coords2line / od2line (\"Convert origin-destination coordinates into desire lines\" -- exact conceptual match)",
}),
("network", "haversine_m_batch", {}),

# ---- models ----
("model", "Gravity", {
    "scikit-mobility": "skmob.models.gravity.Gravity",
}),
("model", "Radiation", {
    "scikit-mobility": "skmob.models.radiation.Radiation",
}),
("model", "EPR", {
    "scikit-mobility": "skmob.models.epr.EPR",
}),
("model", "DensityEPR", {
    "scikit-mobility": "skmob.models.epr.DensityEPR",
}),
("model", "SpatialEPR", {
    "scikit-mobility": "skmob.models.epr.SpatialEPR",
}),
("model", "Ditras", {
    "scikit-mobility": "skmob.models.epr.Ditras",
}),
("model", "GeoSim", {
    "scikit-mobility": "skmob.models.geosim.GeoSim",
}),
("model", "STS_epr", {
    "scikit-mobility": "skmob.models.sts_epr.STS_epr",
}),
("model", "MarkovDiaryGenerator", {
    "scikit-mobility": "skmob.models.markov_diary_generator.MarkovDiaryGenerator",
    "HuMobi": "markovian_sequences_generator (sequence-level, not full diary model)",
}),
("model", "NextLocationPredictor", {
    "HuMobi": "predictors.markov.MarkovChain (.move / .move_from_build; a working order-k Markov next-symbol predictor, distinct from humobi's own excluded/WIP humobi.models package)",
}),
("model", "compute_distance_matrix", {
    "scikit-mobility": "skmob.models.gravity.compute_distance_matrix / skmob.models.sts_epr.compute_distance_matrix",
    "trackintel": "geogr.calculate_distance_matrix",
}),
("model", "compute_od_matrix", {
    "scikit-mobility": "skmob.models.epr.compute_od_matrix",
    "stplanr": "od_to_odmatrix",
    "TransBigData": "odagg_grid / odagg_shape",
}),
("model", "exponential_deterrence_func", {
    "scikit-mobility": "skmob.models.gravity.exponential_deterrence_func",
}),
("model", "powerlaw_deterrence_func", {
    "scikit-mobility": "skmob.models.gravity.powerlaw_deterrence_func",
}),
("model", "ci", {
    "scikit-mobility": "skmob.models.gravity.ci",
}),

# ---- privacy ----
("privacy", "LocationAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationAttack",
}),
("privacy", "LocationSequenceAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationSequenceAttack",
}),
("privacy", "LocationTimeAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationTimeAttack",
}),
("privacy", "LocationFrequencyAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationFrequencyAttack",
}),
("privacy", "LocationProbabilityAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationProbabilityAttack",
}),
("privacy", "LocationProportionAttack", {
    "scikit-mobility": "skmob.privacy.attacks.LocationProportionAttack",
}),
("privacy", "UniqueLocationAttack", {
    "scikit-mobility": "skmob.privacy.attacks.UniqueLocationAttack",
}),
("privacy", "HomeWorkAttack", {
    "scikit-mobility": "skmob.privacy.attacks.HomeWorkAttack",
}),

# ---- tessellation ----
("tessellation", "tessellate_squared", {
    "HuMobi": "humobi.misc.create_grid",
    "PyMove": "grid.create_all_polygons_on_grid",
    "scikit-mobility": "skmob.tessellation.tilers.SquaredTessellationTiler",
    "TransBigData": "area_to_grid / GPS_to_grids_rect",
}),
("tessellation", "tessellate_voronoi", {
    "scikit-mobility": "skmob.tessellation.tilers.VoronoiTessellationTiler",
}),
("tessellation", "tessellate_h3", {
    "scikit-mobility": "skmob.tessellation.tilers.H3TessellationTiler",
    "TransBigData": "geohash_togrid (geohash, not H3, but same purpose)",
}),
("tessellation", "bbox_from_name", {
    "scikit-mobility": "skmob.utils.utils.bbox_from_name",
    "stplanr": "geo_bb",
}),
("tessellation", "bbox_from_points", {
    "scikit-mobility": "skmob.utils.utils.bbox_from_points",
    "stplanr": "bb2poly / bbox_scale",
    "TransBigData": "area_to_params",
}),

# ---- IO ----
("io", "read", {
    "scikit-mobility": "skmob.read (TrajDataFrame.from_file)",
    "trackintel": "io.read_positionfixes_csv (and read_*_csv/gpd/postgis family)",
    "Tracktable": "rw.load / TrajectoryReaderTerrestrial",
    "MoveTK": "movetk::io::TrajectoryReader / ProbeReader",
}),
("io", "write", {
    "scikit-mobility": "skmob.write (TrajDataFrame.to_file)",
    "trackintel": "io.write_positionfixes_csv (and write_*_csv/postgis family)",
    "Tracktable": "TrajectoryWriterTerrestrial",
    "MoveTK": "movetk::io::TrajectoryWriterTerrestrial (domain writer)",
}),
("io", "load_geolife_trajectories", {
    "scikit-mobility": "skmob.io.file.load_geolife_trajectories",
}),

# ---- dataset loading ----
("dataset loading", "load_dataset", {
    "scikit-mobility": "skmob.data.load.DatasetBuilder.prepare",
    "Tracktable": "data_directory (path to bundled tracktable-data example datasets)",
}),
("dataset loading", "list_datasets", {
    "scikit-mobility": "skmob.data.load.list_datasets",
}),
("dataset loading", "get_dataset_info", {
    "scikit-mobility": "skmob.data.load.get_dataset_info",
}),

# ---- backend / misc utility ----
("utility", "is_arrow_backed", {}),
("utility", "sort_by_uid_and_datetime", {
    "scikit-mobility": "skmob.core.trajectorydataframe.sort_by_uid_and_datetime",
    "PyMove": "MoveDataFrame.sort_values (generic pandas override, not mobility-specific)",
}),
("utility", "timezone_conversion", {
    "scikit-mobility": "skmob.core.trajectorydataframe.timezone_conversion",
    "trackintel": "preprocessing.util (timezone handling helpers)",
}),

# ---- visualization (fastmob.vis / fastmob_vis, optional: pip install fastmob[vis]) ----
# fastmob.vis's ECDF/heatmap/mobility-law/motif/profile charts are
# diagnostic-statistics plots with no direct equivalent elsewhere; only
# plot_stvd_comparison (a spatial choropleth over a Leaflet basemap) has
# genuine analogues, matched below against each library's general-purpose
# map-plotting capability.
("visualization", "plot_jump_lengths_ecdf", {}),
("visualization", "plot_visits_frequency_ecdf", {}),
("visualization", "plot_radius_of_gyration_ecdf", {}),
("visualization", "plot_trip_duration_ecdf", {}),
("visualization", "plot_dwell_time_ecdf", {}),
("visualization", "plot_visit_purpose_distribution", {}),
("visualization", "plot_visit_purpose_comparison", {}),
("visualization", "plot_activity_transition_matrix", {}),
("visualization", "plot_activity_transition_difference", {}),
("visualization", "plot_daily_activity_distribution", {}),
("visualization", "plot_daily_activity_difference", {}),
("visualization", "plot_distance_frequency_law", {}),
("visualization", "plot_lognormal_fits", {}),
("visualization", "plot_truncated_powerlaw_fits", {}),
("visualization", "plot_motif_literature_comparison", {}),
("visualization", "plot_mobility_profiles", {}),
("visualization", "plot_profile_metrics", {}),
("visualization", "plot_stvd_comparison", {
    "MovingPandas": "Trajectory.explore (GeoPandas/folium-leaflet map plot)",
    "PyMove": "MoveDataFrameAbstractModel.plot_trajs (trajectory-on-map plotting)",
    "scikit-mobility": "FlowDataFrame.plot_flows / TrajDataFrame.plot_trajectory (folium choropleth/point map)",
    "trackintel": "trackintel.plot (positionfixes/staypoints/locations on a map)",
    "Tracktable": "data_generators.heatmap_point.generate_heatmap_points (spatial density heatmap)",
    "TransBigData": "visualization_data / visualization_od / plot_map (map-based data/OD visualization)",
}),
]


def main():
    # sanity: no duplicate fastmob function names
    seen = set()
    for _, name, _ in ROWS:
        if name in seen:
            raise SystemExit(f"duplicate row: {name}")
        seen.add(name)

    out_path = "FASTMOB_API_COMPARISION.csv"
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fastmob_function"] + LIBS + ["category"])
        for category, name, matches in ROWS:
            row = [name] + [matches.get(lib, "") for lib in LIBS] + [category]
            w.writerow(row)

    n_rows = len(ROWS)
    per_lib_matches = {lib: 0 for lib in LIBS}
    for _, _, matches in ROWS:
        for lib in LIBS:
            if matches.get(lib):
                per_lib_matches[lib] += 1

    print(f"Wrote {out_path}: {n_rows} fastmob functions x {len(LIBS)} libraries")
    print()
    for lib in LIBS:
        n = per_lib_matches[lib]
        print(f"  {lib:18s} {n:3d} / {n_rows}  ({100*n/n_rows:5.1f}%)")

    # rows with zero matches across all libraries
    zero_match = [name for _, name, matches in ROWS if not any(matches.get(lib) for lib in LIBS)]
    print(f"\n  fastmob functions with NO match in any library: {len(zero_match)} / {n_rows}")
    for n in zero_match:
        print(f"    - {n}")

    # per-category coverage
    print("\n  Per-category average coverage (matches / (rows * libs)):")
    cats = {}
    for category, name, matches in ROWS:
        c = cats.setdefault(category, {"rows": 0, "matches": 0})
        c["rows"] += 1
        c["matches"] += sum(1 for lib in LIBS if matches.get(lib))
    for cat, d in cats.items():
        pct = 100 * d["matches"] / (d["rows"] * len(LIBS))
        print(f"    {cat:26s} {d['rows']:3d} rows, {pct:5.1f}% avg coverage")


if __name__ == "__main__":
    main()
