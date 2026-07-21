# Tracktable: API Coverage

Auto-generated from the installed package (`tracktable==1.7.3`, see `requirements.txt`) via introspection (function signatures + parsed docstrings, including Boost.Python-wrapped compiled classes, not just plain Python functions). Only public, library-defined functions/classes are listed. Excluded: `tracktable.examples` (demo scripts), `tracktable.render`/`tracktable.script_helpers` (plotting/CLI, not analysis API), `tracktable.analysis` (deprecated — its contents moved to `algorithms`/`applications`/`domain`, see the deprecation note this generates), and a handful of low-level `tracktable.lib._*` internal binding modules that just duplicate what's re-exported through the domain modules.

## Conventions

Tracktable is organized by **domain**: `tracktable.domain.terrestrial` (lon/lat + altitude), `cartesian2d`, `cartesian3d`, `feature_vectors` — each exposes its own `TrajectoryPoint`/`Trajectory`/`BoundingBox`/reader/writer classes (compiled Boost.Python bindings over a C++ Boost.Geometry core, e.g. `tracktable.lib._terrestrial.TrajectoryPointTerrestrial`, re-exported as `tracktable.domain.terrestrial.TrajectoryPoint`). Point coordinates are set/read via indexing (`p[0] = lon`), not named attributes. Trajectory-level algorithms (length, distance, interpolation, simplification, ...) live in `tracktable.core.geomath` as flat functions taking a `Trajectory`/`TrajectoryPoint` and returning a scalar or new point/trajectory — see `tracktable.algorithms.*` for clustering/distance-geometry/boxiness, and `tracktable.applications.*` for higher-level pipelines (trajectory assembly from points, anomaly detection, prediction).

Regenerate with (from this directory):
```bash
.venv/bin/python ../scripts/gen_api_doc.py tracktable API_COVERAGE.md "Tracktable" --skip-modules "tracktable.examples,tracktable.render,tracktable.script_helpers,tracktable.analysis,tracktable.lib._boost_libs,tracktable.lib._core_types,tracktable.lib._domain_algorithm_overloads,tracktable.lib._c_python,tracktable.lib.libTracktableCore,tracktable.lib.libTracktableDomain,tracktable.lib._logging,tracktable.lib._tracktable_hello"
```


## Module `tracktable.algorithms.boxiness`

### `tracktable.algorithms.boxiness` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `bearing(origin, destination)` | **origin** (*BasePoint or TrajectoryPoint*): start point<br>**destination** (*BasePoint or TrajectoryPoint*): end point | Bearing from origin to destination. | Compute angular bearing between two points Source: http://gagravarr.livejournal.com/109998.html with modifications. Domain Information: Terrestrial: Returned in degrees. 0 is due north, 90 is due eas… |
| `calculate_bearings_histogram(trajectory, scale_by_length=True, normalize=True, simplify_trajectory=False, error_tolerance=1e-05)` | **trajectory** (*Tracktable trajectory*): The trajectory for which we will create a scaled relative bearings histogram. Keyword Arguments:<br>**scale_by_length** (*bool*): If true, then instead of traditional bining (each bearing value counts as one), we add the length of the segment with the corresponding bearing to the bin. The…<br>**normalize** (*bool*): If true, will yield a relative histogram (bins sum to 1) instead of an absolute histogram. (Default: True)<br>**simplify_trajectory** (*bool*): We can opt to smooth the trajectory using Tracktable's simplify function. This can help if we have particularly noisy data, but should be used with caution, as…<br>**error_tolerance** (*float*): The simplify function will not exceed this positional error tolerance, measured in the trajectory's native distance represeted in km. (Default: 0.00001) | Relative histogram of bearings, where dict keys define bins and dict values are percentages in each bin. Keys are degrees 0 through 359 (but will only exist fo… | Calculates a bearings histogram, which can use the usual binning method or bin by segment length, and can also be optionally normalized. |
| `calculate_boxiness(trajectories, window=5, simplify_trajectory=False, error_tolerance=1e-05, ignore_zero_degree_quartet=True)` | **trajectories** (*list of Tracktable trajectories*): We will score each of these trajectories for "boxiness" and store the score as a trajectory property. Keyword Arguments:<br>**window** (*Odd int*): To account for imperfect boxes, we sum our quartet products over a window of this width (in degrees), centered at the peak quartet product. Note: Even integers…<br>**simplify_trajectory** (*bool*): We can opt to smooth the trajectory using Tracktable's simplify function. This can help if we have particularly noisy data, but should be used with caution, as…<br>**error_tolerance** (*float*): The simplify function will not exceed this positional error tolerance, measured in the trajectory's native distance represented in km. (Default: 0.00001)<br>**ignore_zero_degree_quartet** (*bool*): GPS rounding can cause trajectories that don't move to create a box-like pattern (since GPS point round to a grid). To ignore these, we can opt to ignore all b… |  | Calculates a boxiness score for each trajectory and appends it as a property, to be accessed as trajectory.property['boxiness']. .. note:: In actuality, this score will be higher for trajectories tha… |
| `calculate_zigzaginess(trajectories, buffer=5)` | **trajectories** (*list of Tracktable trajectories*): We will score each of these trajectories for "boxiness" and store the score as a trajectory property. Keyword Arguments:<br>**buffer** (*int*): To account for imperfect zigzags, we need to buffer for a given number of degrees the calculation of the zigzaginess score. (Default: 5) |  | Calculates a zigzaginess score for each trajectory and appends it as a property, to be accessed as trajectory.property['zigzaginess']. |
| `distance(hither, yon)` | **hither** (*BasePoint, TrajectoryPoint, Trajectory, or LineString*): start here<br>**yon** (*BasePoint, TrajectoryPoint, Trajectory, or LineString*): measure distance to here | Distance between hither and yon | Return the distance between two points or trajectories This function will compute the distance between two objects in domain-specific units. The objects being measured must be from the same domain. D… |
| `length(trajectory)` | **trajectory** (*Trajectory*): Path whose length we want | Length in domain-dependent units | Return the length of a path in domain-dependent units This is the total length of all segments in the trajectory. Domain Information: Terrestrial: distance in km Cartesian2D: distance in units Cartes… |
| `simplify(trajectory, tolerance)` | **trajectory** (*Trajectory*): Trajectory to simplify<br>**tolerance** (*float*): Error tolerance measured in the trajectory's native distance | Simplified version of trajectory | Geometric simplification for trajectory This function reduces the number of points in a trajectory without introducing positional error greater than the supplied tolerance. Under the hood it uses Dou… |
| `sort_by_boxiness(trajectories, calculate_boxiness=True, window=5, simplify_trajectory=False, error_tolerance=1e-05, ignore_zero_degree_quartet=True)` | **trajectories** (*list of Tracktable trajectories*): We will score each of these trajectories for "boxiness" and store the score as a trajectory property. Keyword Arguments:<br>**calculate_boxiness** (*bool*): Calculates boxiness as stores it as a property for each trajectory (trajectory.properties['boxiness']). This property must be calculated and stored before the …<br>**window** (*Odd int*): To account for imperfect boxes, we sum our quartet products over a window of this width (in degrees), centered at the peak quartet product. Note: Even integers…<br>**simplify_trajectory** (*bool*): We can opt to smooth the trajectory using Tracktable's simplify function. This can help if we have particularly noisy data, but should be used with caution, as…<br>**error_tolerance** (*float*): The simplify function will not exceed this positional error tolerance, measured in the trajectory's native distance represented in km. (Default: 0.00001)<br>**ignore_zero_degree_quartet** (*bool*): GPS rounding can cause trajectories that don't move to create a box-like pattern (since GPS point round to a grid). To ignore these, we can opt to ignore all b… | List of trajectories sorted based off of their boxiness score. | Sorts a list of trajectories by boxiness. Before sorting, boxiness will be calculated for each trajectory and stored as a property (trajectory.properties['boxiness']). If boxiness has already been ca… |
| `sort_by_zigzaginess(trajectories, calculate_zigzaginess=True, buffer=5)` | **trajectories** (*list of Tracktable trajectories*): We will score each of these trajectories for "boxiness" and store the score as a trajectory property. Keyword Arguments:<br>**buffer** (*int*): To account for imperfect zigzags, we need to buffer for a given number of degrees the calculation of the zigzaginess score. (Default: 5)<br>**calculate_zigzaginess** (*bool*): Calculates zigzaginess as stores it as a property for each trajectory (trajectory.properties['zigzaginess']). This property must be calculated and stored befor… | List of trajectories sorted based off of their zigzaginess score | Sorts a list of trajectories by zigzaginess. Before sorting, zigzaginess will be calculated for each trajectory and stored as a property (trajectory.properties['zigzaginess']). If zigzaginess has alr… |

## Module `tracktable.algorithms.dbscan`

### `tracktable.algorithms.dbscan` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `cluster_labels_to_dict(cluster_labels, feature_vectors)` | **cluster_labels** (*Array of Tuples*): pairs of cluster ids and vector ids. The vector ids map to the index of points in the feature vector. This is usually generated from the compute_cluster_labels…<br>**feature_vectors** (*Array of Tuples*): the feature vectors used to compute the cluster labels. | Dictionary of cluster labels mapped to feature vectors. | Returns a dictionary from array of cluster label pairs. The dictionary uses the cluster labels as keys. The values of each key is an array of tuples containing the feature vector data. In the case of… |
| `compute_cluster_labels(feature_vectors, search_box_half_span, min_cluster_size)` | **feature_vectors** (*list*): The points to cluster.<br>**search_box_half_span** (*int*): The cluster labels with respect to two parameters: the search box size (defining "nearby" points)<br>**min_cluster_size** (*int*): The minimum number of points that you're willing to call a cluster. | You will get back a list of (vertex_id, cluster_id) pairs. If you supplied a list of points as input the vertex IDs will be indices into that list. If you supp… | Use DBSCAN to compute clusters for a set of points. DBSCAN is a clustering algorithm that looks for regions of high density in a set of points. Connected regions of high density are identified as clu… |
| `convert_to_feature_vector(coords)` | **coords** (*list or tuple of numbers*): Sequence of feature values | Input values bundled up in a FeatureVectorNN data structure as described above Note: In the future, it would be great if the user never had to care about this … | Package up a list of numbers as a feature vector Conceptually, a feature vector is just a list of numbers. However, in Tracktable, the functions that work with feature vectors (DBSCAN and the R-tree)… |
| `is_decorated(point)` | **point** (*tuple*): Usually this will be the first point from a feature vector. It will either only contain the point data or it may also contain other features and labels. | Boolean indicating the point is decorated or not | Returns True if point is decorated A decorated point contains more than the individual point data. |

## Module `tracktable.algorithms.distance_geometry`

### `tracktable.algorithms.distance_geometry` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `distance_geometry_by_distance(trajectory, depth)` | **trajectory** (*Tracktable trajectory*): Input curve to analyze<br>**depth** (*int*): How many levels to compute. Must be greater than zero. | List of distance geometry values laid out consecutively by increasing depth. Raises: ValueError: ``depth`` is not a positive integer BoostPythonArgumentExcepti… | Compute distance geometry signature sampled by length This function computes the multilevel distance geometry for a given trajectory. Each level *d* approximates the input trajectory with *d* equal-l… |
| `distance_geometry_by_time(trajectory, depth)` | **trajectory** (*Tracktable trajectory*): Input curve to analyze<br>**depth** (*int*): How many levels to compute. Must be greater than zero. | List of distance geometry values laid out consecutively by increasing depth. Raises: ValueError: ``depth`` is not a positive integer BoostPythonArgumentExcepti… | Compute distance geometry signature sampled by time This function computes the multilevel distance geometry for a given trajectory. Each level *d* approximates the input trajectory with *d* equal-len… |

## Module `tracktable.applications.anomaly_detection`

### `tracktable.applications.anomaly_detection` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `ECEF_from_feet(point, altitudeString='altitude')` | **points** (*A point to convert*)<br>**altitudeString** (*String label of altitude property*) | Single Cartesian 3D point | Convert point to ECEF using altitude in feet Converts Terrestrial points to cartesian coordinates. |
| `anomaly_detection(trajectories_to_analyze, historical_trajectories=[], historical_points_rtree=None, point_idx_to_traj_idx={}, num_historical_trajectories=0, nearness_radius=5, consider_direction=False, num_control_points=4, start_fraction=0, end_fraction=1, anomaly_threshold=0, include_segments=False, ram_limited=False, filename=None)` | **trajectories_to_analyze** (*list*): list of Tracktable trajectorys We will compare each of these trajectories to all of the historical trajectories to determine anomalous behavior. Keyword Argume…<br>**historical_trajectories** (*list*): list of Tracktable trajectorys, opt. We will compare each trajectory in trajectories_to_analyze to these trajectories to determine anomalous behavior. If not s…<br>**historical_points_rtree** (*Tracktable RTree object*): We will compare each trajectory in trajectories_to_analyze to these trajectory points to determine anomalous behavior. If not specified, historical_trajectorie…<br>**point_idx_to_traj_idx** (*dict*): A quick lookup to check what trajectory index a point index from the rtree corresponds to. If not specified, will be created. (Default: {})<br>**num_historical_trajectories** (*int*): The total number of historical trajectories. (Default: 0)<br>**nearness_radius** (*float*): The inradius, in km, of the cubes centered at each control point. Only trajectories within all of these cubes will be considered passersby. (Default: 5)<br>**consider_direction** (*bool*): CURRENTLY UNABLE TO CONSIDER DIRECTION If true, we will only consider a historical trajectory to be a passerby if it is traveling the same direction as the tra…<br>**num_control_points** (*int*): The number of equally-spaced points to sample along each trajectory when looking for passersby. (Default: 4)<br>**start_fraction** (*float*): The fraction along the trajectory where you want to start sampling control points when looking for passersby. (Default: 0)<br>**end_fraction** (*float*): The fraction along the trajectory where you want to stop sampling control points when looking for passersby. (Default: 1)<br>**anomaly_threshold** (*int*): Trajectories with total passersby equal to or less than this number will be considered anomalous. (Default: 0)<br>**include_segments** (*bool*): Flag to find historical passersby with by spliting the trajectories into segments, requires additional computational resources (Default: False)<br>**ram_limited** (*bool*): Create an rtree from points WITHOUT creating a points list by adding points to the tree one at a time, helps build rtrees on resource constrained systems. (Def…<br>**filename** (*bool*): CURRENTLY UNABLE TO OUTPUT ANOMALIES TO FILE. File to output anomalies to. (Default: False) | List that contains the index for every trajectory index that passes by the given trajectory. | Analyzes a list of trajectories against a list of historical trajectories to detect anomalies. Anomalies are any trajectories with no historical trajectories that pass by them. "Passing by" a traject… |
| `compute_bounding_box(point_sequence, buffer=())` | **point_sequence** (*BasePoint or TrajectoryPoint iterable*): Iterable of points Keyword Arguments:<br>**buffer** (*tuple*): Ratios to extend the bounding box. This defaults to an empty tuple which means no padding is added. (Default: ()) | Bounding box with min_corner, max_corner attributes | Compute a bounding box for a sequence of points. This function will construct a domain-specific bounding box over an arbitrary sequence of points. Those points must all have the same type. It can als… |
| `count_anomalies(nearby_trajectories)` | **nearby_trajectories** (*list*): nearby trajectories that pass by the anomalous trajectories. | Number of anomalous trajectories | Given a dictionary with test trajectory indices as keys and passerby historical trajectory indices as values (as a list), count how many test trajectories have no historical trajectories passing by. |
| `create_points_list(trajectories)` | **trajectories** (*list*): List of trajectories to get points of. | List of points | Create a list of points for a list of trajectories. |
| `create_points_list_and_lookup(trajectories, create_lookup=True)` | **trajectories** (*list*): List of trajectories to get points of. Keyword Arguments:<br>**create_lookup** (*bool*): Create a dictionary for reverse-lookup of trajectory index. (Default: True) | List of points and lookup | Create a list and lookup of points for a list of trajectories. |
| `create_rtree(trajectories=None, reader=None, ram_limited=False)` | trajectories, reader, ram_limited | R-Tree of points and trajectory index | Create an rtree. Keyword Arguments: trajectories (list): trajectories to create an rtree from. (Default: None) reader (Tracktable trajectory reader): Trajectory reader to create an rtree from. (Defau… |
| `get_trajectory_segments(trajectory)` | **trajectory** (*Trajectory*): Trajectory to get the segments of. | list of trajectory segments | Represents a trajectory by a list of segments |
| `intersects(thing1, thing2)` | **thing1** (*points, trajectories, linestrings or bounding boxes*): Geometry object used for intersection calculation<br>**thing2** (*points, trajectories, linestrings or bounding boxes*): Geometry object used for intersection calculation | True or False | Check to see whether two geometries intersect The geometries in question must be from the same domain. They can be points, trajectories, linestrings or bounding boxes. |
| `point_at_length_fraction(trajectory, length_fraction)` | **trajectory** (*Trajectory*): Path to sample<br>**length_fraction** (*float*): Value between 0 and 1. 0 is the beginning and 1 is the end. | TrajectoryPoint at specified fraction | Return a point from a trajectory at a specific fraction of its distance This function will estimate a point at a trajectory at some specific fraction of its total travel distance. If the supplied fra… |
| `points_to_rtree(points)` | **points** (*list*): List of points to put into an R-Tree. | R-Tree of points | Put points into R-Tree. |
| `traj_reader_to_rtree(reader)` | **reader** (*Tracktable trajectory reader*): Trajectory reader to create an rtree from. | R-Tree of points and trajectory index | Create an rtree given the trajectory reader, avoiding the need to store any tracks. |
| `trajectories_to_rtree(trajectories, create_lookup=True)` | **trajectories** (*list*): List of trajectories to put into R-Tree. Keyword Arguments:<br>**create_lookup** (*bool*): Create a dictionary for reverse-lookup of trajectory index. (Default: True) | R-Tree of points and lookup | Put trajectories in R-Tree. |
| `trajectories_to_rtree_ram_limited(trajectories)` | **trajectories** (*list*): trajectories to create an rtree from. | R-Tree of points and trajectory index | Create an rtree from points WITHOUT creating a points list by adding points to the tree one at a time. |

## Module `tracktable.applications.assemble_trajectories`


### `tracktable.applications.assemble_trajectories.AssembleTrajectoryFromPoints`

Turn a sequence of points into a set of trajectories We begin with an input sequence of TrajectoryPoints sorted by increasing timestamp. As we iterate over that sequence, we separate points by their object IDs and build up a new trajectory for each object ID. When we see a gap of duration 'separati…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize an assembler Separation time will be set to 30 minutes and separation distance will be set to infinity by default. Trajectory minimum length will be set to 2. |
| `trajectories(self)` | *(none)* | Trajectories built from input points | Return trajectories assembled from input points. Once you have supplied a point source in the 'input' attribute (which can be any iterable but is commonly the output of a PointSource) you can call tr… |

## Module `tracktable.applications.cluster`

### `tracktable.applications.cluster` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `cluster_name(cluster_id)` | **cluster_id** (*int*): Cluster ID to retrieve the name for. | The name of the cluser ID. | Retrieve the cluster name for the given cluster ID. |
| `cluster_trajectories(trajectories, feature_vector_function, search_box_span, *args, min_cluster_size=2, **kwargs)` | **trajectories** (*list*): Trajectories to cluster.<br>**feature_vector_function** (*function*): Function to use when generating the feature vector.<br>**search_box_span** (*int*): The cluster labels with respect to two parameters: the search box size (defining "nearby" points). Keyword Arguments:<br>**min_cluster_size** (*int*): The minimum number of points that you're willing to call a cluster. (Default: 2) | list of ordered pairs. The first value of each ordered pair corresponds to trajectory index (matching the ordering of the given list of trajectories), and the … | Create a cotravel feature vector for each trajectory and use box-DBSCAN to cluster the trajectories. |
| `cluster_trajectories_rendezvous(trajectories, start_fraction=0, end_fraction=1, num_control_points=10, epsilon_longitude=0.02, epsilon_latitude=0.02, epsilon_timestamp=3000, min_cluster_size=2)` | **trajectories** (*list*): Trajectories to cluster. Keyword Arguments:<br>**start_fraction** (*float*): The fraction along the trajectory where you want to start sampling control points when looking for passersby. (Default: 0)<br>**end_fraction** (*float*): The fraction along the trajectory where you want to stop sampling control points when looking for passersby. (Default: 1)<br>**num_control_points** (*int*): The number of equally-spaced points to sample along each trajectory when clustering. (Default: 10)<br>**epsilon_longitude** (*float*): The longitude in degrees to bound the DBSCAN clsutering (Default: 0.02)<br>**epsilon_latitude** (*float*): The latitude in degrees to bound the DBSCAN clsutering (Default: 0.02)<br>**epsilon_timestamp** (*int*): The timestamp in seconds to bound the DBSCAN clsutering (Default: 3000)<br>**min_cluster_size** (*int*): The minimum number of points that you're willing to call a cluster. (Default: 2) | list of ordered pairs. The first value of each ordered pair corresponds to trajectory index (matching the ordering of the given list of trajectories), and the … | Create a cotravel feature vector for each trajectory and use box-DBSCAN to cluster the trajectories. |
| `cluster_trajectories_shape(trajectories, depth=4, epsilon=0.05, min_cluster_size=2)` | **trajectories** (*list*): Trajectories to cluster. Keyword Arguments:<br>**depth** (*int*): How many levels to compute. Must be greater than zero.(Default: 4)<br>**epsilon** (*float*): The epsilon value to generate the search box span. (Default: 0.05)<br>**min_cluster_size** (*int*): The minimum number of points that you're willing to call a cluster. (Default: 2) | list of ordered pairs. The first value of each ordered pair corresponds to trajectory index (matching the ordering of the given list of trajectories), and the … | Create a cotravel feature vector for each trajectory and use box-DBSCAN to cluster the trajectories. |
| `group_clusters(cluster_labels, trajectories)` | **cluster_labels** (*list*): Labels for the cluster.<br>**trajectories** (*list*): Trajectories to group together. | The clusters of trajectories. | Group clusters together with labels corresponding to trajectories. |
| `point_at_time(trajectory, when)` | **trajectory** (*Trajectory*): Path to sample<br>**when** (*datetime*): Timestamp for which we want the point | TrajectoryPoint at specified time | Return a point from a trajectory at a specific time This function will estimate a point at a trajectory at some specific time. If the supplied timestamp does not fall exactly on a vertex of the traje… |
| `print_cluster_sizes(clusters)` | **clusters** (*dict*): Clsuters to print information about. |  | Print the cluster id and the number of trajectories in the cluster. |
| `time_at_fraction(trajectory, fraction)` | **trajectory** (*Trajectory*): Path to sample<br>**fraction** (*float*): Value between 0 and 1. 0 is the beginning and 1 is the end. | Timestamp (datetime) at specified fraction | Return a time from a trajectory at a specific fraction of its duration This function will estimate a time in a trajectory at some specific fraction of its total travel duration. If the supplied fract… |

## Module `tracktable.applications.prediction`

### `tracktable.applications.prediction` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `align(rtree, all_points, trajectories, observed_trajectory, neighbor_distance, quiet=False)` | **rtree** (*R-Tree*): an rtree containing all of the points from historical trajectories<br>**all_points** (*list*): a list of all the points in the rtree<br>**trajectories** (*list*): a list of all the historical trajectories<br>**observed_trajectory** (*Tracktable trajectory*): Trajectory<br>**neighbor_distance** (*int*): points within this distance to the observed trajectory are considered close to it/nearby<br>**quiet** (*bool*): disable output, no tqdm output | a dictionary of historical trajectories that align with the observed trajectory. Maps trajectory indices in trajectories to the number of sample points the his… | Find historical trajectories that are close to at least one sample point of the observed trajectory |
| `find_relevant_trajectories_location(points, prediction_dictionary)` | **points** (*dict*): the points dictionary returned from predict_location (first argument of the list)<br>**prediction_dictionary** (*dict*): dictionary returned from processing historical trajectories | A list of relevant trajectories | Finds the trajectory objects associated with the historical trajectories that were well aligned with the observed trajectory |
| `find_relevant_trajectories_origin_destination(results, prediction_dictionary)` | **results** (*dict*): a results dictionary returned from predict_origin_destination<br>**prediction_dictionary** (*dict*): dictionary returned from processing historical trajectories | A list of relevant trajectories | Finds the trajectory objects associated with the historical trajectories that were well aligned with the observed trajectory |
| `find_same_direction_trajectories(observed_trajectory, historical_trajectories, prediction_dictionary, quiet=False)` | **observed_trajectory** (*Tracktable trajectory*): Trajectory<br>**historical_trajectories** (*list*): list of historical trajectories<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data<br>**quiet** (*bool*): produce no output, no tqdm output | a list of trajectory indices of trajectories that go in the same direction as the observed trajectory | Find the historical trajectories that go in the same direction as the observed trajectory |
| `find_weights_origin_destination(observed_trajectory, historical_trajectories, prediction_dictionary, weight_function)` | **observed_trajectory** (*Tracktable trajectory*): Trajectory<br>**historical_trajectories** (*list*): list of historical trajectories<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data<br>**weight_function** (*function*): function that takes one parameter, distance, and returns a weight inversely related to distance | a list. The first element is a list of origin/destination pairs sorted by weight, the second is a dictionary mapping origin/destination pairs to historical tra… | If an origin/destination prediction is being made, find the weights for each origin destination |
| `find_weights_trajectories(observed_trajectory, historical_trajectories, prediction_dictionary, weight_function)` | **observed_trajectory** (*Tracktable trajectory*): Trajectory<br>**historical_trajectories** (*list*): list of historical trajectories<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data<br>**weight_function** (*function*): function that takes one parameter, distance, and returns a weight inversely related to distance | a list. The first element is a list of trajectory ids sorted by weight, the second is an empty dictionary this is a place holder to keep format consistent with… | If an location prediction is being made, find the weights for each historical trajectory |
| `find_well_aligned_trajectories(observed_trajectory, prediction_dictionary, neighbor_distance, quiet=False)` | **observed_trajectory** (*Tracktable trajectory*): Trajectory<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data<br>**neighbor_distance** (*int*): points within this distance to the observed trajectory are considered close to it/nearby<br>**quiet** (*bool*): produce no output, no tqdm output | a list of well-aligned trajectories' indices | Find the well-aligned trajectories for a given observed trajectory in historical data. A historical trajectory is well aligned to an observed trajectory if it is within neighbor_distance to each of t… |
| `interpolate(start, end, t)` | **start** (*BasePoint or TrajectoryPoint*): point 1<br>**end** (*BasePoint or TrajectoryPoint*): point 2<br>**t** (*float in [0, 1]*): interpolant | New point interpolated between start and end | Interpolate between two points This function will interpolate linearly between two points. It is aware of the underlying coordinate system: interpolation on the globe will be done along great circles… |
| `km_to_radians(distance)` | **distance** (*distance in km*) | distance in radians | Convert distance from km to radians given that we are working on the surface of the earth |
| `matplotlib_cmap_to_dict(colormap_name, num_colors=16)` | **colormap_name** (*string*): Name of one of Matplotlib's built-in color maps. Keyword Arguments:<br>**num_colors** (*int*): How many entries to put into the output. Defaults to 16. | Colormap in dictionary format Raises: ValueError: no such color map exists Note: It would be easy to extend this function to fit the color map to a range other… | Convert a Matplotlib colormap into a dict for Folium Folium expects its color maps as a dictionary whose keys are floats between zero and one and whose values are the color to which that value should… |
| `predict_location(observed_trajectory, prediction_dictionary, minutes, neighbor_distance=5, samples=4)` | **observed_trajectory** (*Tracktable trajectory*): the observed trajectory for which to make a prediction<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data<br>**minutes** (*int*): Number of minutes forward to predict Keyword Arguments:<br>**neighbor_distance** (*int*): points within this distance (km) to the observed trajectory are considered close to it/nearby. (Default: 5)<br>**samples** (*int*): the number of points to represent the observed trajectory with. (Default: 4) | a list. The first element is a dictionary of predicted points, the second element is a dictionary of paths to the points, and the third is a dictionary of weig… | Predicts the location of the trajectory in the specified amount of minutes |
| `predict_origin_destination(observed_trajectory, prediction_dictionary, neighbor_distance=5, samples=4, printResults=True)` | **observed_trajectory** (*Tracktable trajectory*): the observed trajectory for which to make a prediction<br>**prediction_dictionary** (*dict*): prediction dictionary object returned from process_historical data Keyword Arguments:<br>**printResults** (*bool*): Flag to print the results of prediction to the logger (Default: True)<br>**neighbor_distance** (*int*): points within this distance (km) to the observed trajectory are considered close to it/nearby. (Default: 5)<br>**samples** (*int*): the number of points to represent the observed trajectory with. (Default: 4) | a dictionary of results | Predicts the origin and destination of an observed trajectory |
| `process_historical_trajectories(data_file, raw_data=None, separation_time=20, separation_distance=100, minimum_length=20, minimum_total_distance=200, only_commercial=True, quiet=False)` | **data_file** (*file*): .csv, .tsv, or .traj file containing historical trajectory information Keyword Arguments:<br>**raw_data** (*Tracktable trajectories*): Trajectories that need processed and aren't coming from a file. . (Default: None)<br>**separation_time** (*int*): Maximum permissible time (in minutes) difference between adjacent points in a trajectory. (Default: 20)<br>**separation_distance** (*int*): Maximum permissible geographic distance (km) between adjacent points in a trajectory. (Default: 100)<br>**minimum_length** (*int*): Complete trajectories with fewer than this many points will be discarded. (Default: 20)<br>**minimum_total_distance** (*int*): require trajectories be longer than this distance (km). (Default: 200)<br>**only_commercial** (*bool*): True if you want to work with only commercial flights. (Default: True)<br>**quiet** (*bool*): produce no output, no tqdm output | A dictionary of data structures which will be used in the prediction algorithm. | Process historical trajectories from a file, filter them, and construct all of the data structures needed for prediction |
| `render_trajectories(trajectories, backend='', simplify_traj=False, simplify_tol=0.0001, **kwargs)` | **trajectories** (*single Tracktable trajectory or list of trajectories*): Trajectories to render Keyword Arguments:<br>**backend** (*str*): Which back end to use.  This can be 'folium' to force Folium interactive rendering or 'cartopy' to force static images. Defaults to None, which lets the render…<br>**simplify_traj** (*bool*): Simplify trajectories prior to rendering them (Default: False)<br>**simplify_tol** (*float*): Tolerance to use when simplifying trajectories (Default: 0.0001)<br>**map_canvas** (*map object for given backend*): rather than create a new map, append to this given map<br>**obj_ids** (*str or list of str*): only display trajecteories whose object id matches the given string or a string from the given list of strings.<br>**map_bbox** (*[minLon, minLat, maxLon, maxLat]*): Bounding box for custom map extent. By default automatically set to make all trajectories visible.<br>**show_lines** (*bool*): whether or not to show the line segments of the trajecotry (Default: True)<br>**gradient_hue** (*float or list of floats*): hue or list of hues (one per trajectory) to be used in definig the gradient color map (dark to light) for the trajectories. Only used if line_color and color_m…<br>**linewidth** (*float*): Width of the trajectory segments. (Default: folium 2.5, cartopy 2)<br>**show_points** (*bool*): whether or not to show the points along the trajecotry (Default: False)<br>**point_size** (*float*): radius of the points along the path (Default: folium 0.6, cartopy 10.0) point_color = (name of standard color as string, hex color string or matplotlib color o…<br>**dot_size** (*float*): radius of a dot drawn at the latest point of each trajectory (Default: folium 0.7, cartopy 10.0) dot_color (name of standard color as string, hex color string …<br>**trajectory_scalar_generator** (*function*): Function to generate scalars for a trajectory (Default: path_length_fraction_generator)<br>**trajectory_linewidth_generator** (*function*): Function to generate path widths for a trajectory (Default: None)<br>**color_scale** (*matplotlib.colors.Normalize(*): or LogNorm()): Linear or logarithmic scale (Default: matplotlib.colors.Normalize(vmin=0, vmax=1))<br>**show** (*bool*): whether or not to show the result (if possible) (default True) if saving to a file, might not want to view.<br>**save** (*bool*): whether or not to save the result to a file. For folium the results can be saved to an html file. For cartopy the results can be saved as an image. If no filen…<br>**filename** (*str*): Path and filename to save the results to, if save is set to True. If no filename is given, a default filename including the timestamp is used.<br>**map_projection** (*Cartopy CRS*): Cartopy CRS projection object (optional), used for Cartopy rendering only. (Default: None)<br>**transform** (*Matplotlib axes to render into, used for Cartopy rendering only. (Default: cartopy.crs.PlateCarree())*)<br>**tiles** (*str*): Map tiles to use during image generation, the name or server url can be used. Options include OpenStreetMaps, StamenTerrain, StamenToner, StamenWatercolor, Car…<br>**attr** (*str*): Map tile attribution; only required if passing custom tile URL, used for Folium rendering only. (Default: ".")<br>**crs** (*str*): Defines coordinate reference systems for projecting geographical points into pixel (screen) coordinates and back, used for Folium rendering only. (Default: "EP…<br>**point_popup_properties** (*list*): Point properties, used for Folium rendering only.<br>**show_distance_geometry** (*bool*): Boolean to enable displaying distance geometry for a given trajectory, used for Folium rendering only. (Default: False)<br>**distance_geometry_depth** (*int*): Level of distance geometry to display, used for Folium rendering only. (Default: 4)<br>**show_scale** (*bool*): Boolean to draw the distance scale of the map, used for Folium rendering only. (Default: True)<br>**max_zoom** (*int*): Maximum allowed zoom level for the tile layer that is created, used for Folium rendering only. (Default: 22)<br>**fast** (*bool*): Bool for reduced/faster processing of the folium map, used for Folium rendering only. (Default: False)<br>**animate** (*bool*): Animate the tracks. Used for Folium rendering only. (Default: False)<br>**anim_display_update_interval** (*timedelta*): time between map updates (smaller values yields faster animation rates) (currently maps to Folium's TimestampedGeoJson transition_time). (Default: timedelta(mi…<br>**anim_timestamp_update_step** (*timedelta*): time duration between updates (in the data time frame). The timestamp for the displayed data will increase by this amount every time the animation is updated. …<br>**anim_trail_duration** (*timedelta*): how long (in the data time frame) a trail should persist behind the most recent point (duration for features to remain on the map after "their time" has passed…<br>**anim_loop** (*bool*): Whether the animation should loop and continue playing after the first time. (Default: True)<br>**use_markers** (*bool*): Bool for using marker object instead of dots for airports and ports, used for Folium rendering only. (Default: False)<br>**popup_width** (*int*): Size of the popup window that displays airport/port information, used for Folium rendering only (Default: 250)<br>**draw_airports** (*bool*): Whether or not to draw airports (Default: False)<br>**draw_all_airports** (*bool*): Render all of the ports in the map_bbox, used for Cartopy rendering only. (Default: False)<br>**airport_list** (*list(str*): ): IATA code of airports to render onto the map (Default: [])<br>**airport_bounding_box** (*BoundingBox or tuple/list of points*): Bounding box for rendering airports within. (Default: None) airport_color (name of standard color as string, hex color string or matplotlib color object): Colo…<br>**airport_label_size** (*int*): Size (in points) for airport name labels, used for Cartopy rendering only. (Default: 12)<br>**airport_dot_size** (*float*): Radius of a airport dot (Default: folium 1, cartopy 2)<br>**airport_label_color** (*str*): Color name or hex string for airport names, used for Cartopy rendering only. (Default: 'white')<br>**airport_zorder** (*int*): Color name or hex string for airport names, used for Cartopy rendering only. (Default: 6)<br>**draw_ports** (*bool*): Whether or not to draw ports (Default: False)<br>**draw_all_ports** (*bool*): Render all of the ports in the map_bbox, used for Cartopy rendering only. (Default: False)<br>**port_list** (*list(str*): ): Name or WPI index number of ports to render onto the map (Default: []) port_color (name of standard color as string, hex color string or matplotlib color ob…<br>**port_country** (*str*): Name of country to render ports in. (Default: None)<br>**port_water_body** (*str*): Name of body of water to render ports on. (Default: None)<br>**port_wpi_region** (*str*): Name of WPI region to render ports in. (Default: None)<br>**port_bounding_box** (*BoundingBox or tuple/list of points*): Bounding box for rendering ports within. (Default: None)<br>**port_and_country_seperate** (*bool*): Bool for searching the ports database for a port and not considering it's country to see if it's rendered. i.e. You want to render a port in the U.K. while ren…<br>**port_label_size** (*int*): Size (in points) for port name labels, used for Cartopy rendering only. (Default: 12)<br>**port_dot_size** (*float*): radius of a port dot (Default: folium 1, cartopy 2)<br>**port_label_color** (*str*): Color name or hex string for port names, used for Cartopy rendering only. (Default: 'white')<br>**port_zorder** (*int*): Color name or hex string for port names, used for Cartopy rendering only. (Default: 6)<br>**draw_arrows** (*bool*): Whether or not to draw arrows from airport/port labels to dots, used for Cartopy rendering only. (Default: True)<br>**prefer_canvas** (*bool*): Whether or not to prefer canvas rendering over SVG, used for Folium rendering only. (Default: False)<br>**draw_shorelines** (*bool*): Whether or not to draw shorelines (Default: False)<br>**draw_rivers** (*bool*): Whether or not to draw rivers (Default: False)<br>**draw_borders** (*bool*): Whether or not to draw borders (Default: False) shoreline_color (name of standard color as string, hex color string or matplotlib color object): Color of the s…<br>**shoreline_fill_polygon** (*bool*): Whether or not to fill in the inside of the shoreline polygon (Default: True) shoreline_fill_color (name of standard color as string, hex color string or matpl…<br>**popup_width** (*int*): Size of the popup window that displays airport/port information, used for Folium rendering only (Default: 375)<br>**shoreline_list** (*list(int*): ): GSHHS index number of the shoreline polygons to render (Default: [])<br>**river_list** (*list(int*): ): WDBII index number of the river polygons to render (Default: [])<br>**border_list** (*list(int*): ): WDBII index number of the border polygons to render (Default: [])<br>**shoreline_bounding_box** (*BoundingBox*): Bounding box for rendering shorelines within. (Default: None)<br>**river_bounding_box** (*BoundingBox*): Bounding box for rendering rivers within. (Default: None)<br>**border_bounding_box** (*BoundingBox*): Bounding box for rendering borders within. (Default: None)<br>**shoreline_resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**shoreline_level** (*string*): See the docstring for build_shoreline_dict() for more information about levels. (Default: "L1")<br>**river_resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**river_level** (*string*): See the docstring for build_river_dict() for more information about levels. (Default: "L01")<br>**border_resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**border_level** (*string*): See the docstring for build_border_dict() for more information about levels. (Default: "L1")<br>**display_polygon_tooltip** (*bool*): Whether or not to display the tooltip when hovering over a polygon, used for folium rendering only (Default: True)<br>**draw_all_shorelines** (*bool*): Render all of the shorelines in the map_bbox, used for Cartopy rendering only. (Default: False)<br>**draw_all_rivers** (*bool*): Render all of the rivers in the map_bbox, used for Cartopy rendering only. (Default: False)<br>**draw_all_borders** (*bool*): Render all of the borders in the map_bbox, used for Cartopy rendering only. (Default: False) |  | Render a list of trajectories interactively or as a static image This function will render a list of trajectories using Folium (for interactive display) if you are in a Jupyter notebook or using Cart… |
| `sample_trajectory(trajectory, samples)` | **trajectory** (*Tracktable trajectory*): trajectory to sample<br>**samples** (*int*): number of points to represent the trajectory with | list of sampled points | Represent a trajectory as a list of samples evenly spaced points |
| `write_trajectories(filename, relevant_trajectories)` | **filename** (*str*): file to write the relevant trajectories to, must end in .traj<br>**relevant_trajectories** (*list*): list of trajectory objects to write to file<br>**Returns** (*writes relevant trajectories to the specified file*) |  | Writes relevant trajectories to a .traj file |

### `tracktable.applications.prediction.InputFile`

File-like object.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, file)` | file |  | Initialize self.  See help(type(self)) for accurate signature. |
| `get_bytes_and_reset(self)` | *(none)* |  |  |
| `next(self)` | *(none)* |  |  |
| `read(self, size=-1)` | size |  |  |

## Module `tracktable.applications.trajectory_splitter`

### `tracktable.applications.trajectory_splitter` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `elapsed_seconds(point1, point2)` | **point1** (*Tracktable point*): The eariler occurring trajectory point.<br>**point2** (*Tracktable point*): The later occurring trajectory point. | The time that has elapsed from the first point to the second point, in seconds. | Calculate the time (in seconds) between two trajectory points.  Assumes that point1 is the earlier point. |
| `split_when_idle(trajectory, idle_time_threshold=3600, collocation_radius_threshold=0.2525, min_points=10)` | **trajectory** (*Tracktable trajectory*): The trajectory to split. Keyword Arguments:<br>**idle_time_threshold** (*int*): Consider a trajectory area idle if it spends at least idle_time_threshold seconds in the same place.  (Default: 3600 (one hour))<br>**collocation_radius_threshold** (*float*): Consider a trajectory area idle if it stays within an area of PI * collocation_radius_threshold^2 in terms of km. (Default: 0.2525 (creating an area threshold …<br>**min_points** (*int*): The minimum number of points for a non-idle subinterval of the trajectory to become a new trajectory.  (Default: 10) | A list of trajectories that are each subintervals of the input trajectory, and do not contain any idle regions (as defined by the input thresholds). | If over any subset of points the trajectory stays within an area of .. math:: PI * collocation_radius_threshold^2, for at least idle_time_threshold seconds, call this an idle area.  Attempt to create… |

## Module `tracktable.core`

### `tracktable.core` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `data_directory()` | *(none)* | Path to Tracktable example data files. | Return path to Tracktable example data files .. important:: This function as been superseded by the ``tracktable_data`` package's ``retrieve()`` function. We bundle a few example data files inside Tr… |

## Module `tracktable.core.conversions`

### `tracktable.core.conversions` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `degrees(rad)` | **radians** (*float*): Angle measured in radians | Angle measured in degrees | Convert radians to degrees. |
| `km_to_radians(km)` | **km** (*float*): distance in kilometers | Distance measured in radians | Convert kilometers on the surface of the Earth to radians. |
| `m_per_sec_to_km_per_hr(mps)` | **mps** (*float*): Speed in meters per second | Speed in kilometers per hour | Convert speed: meters/sec -> km/hour |
| `m_per_sec_to_mi_per_hr(mps)` | **mps** (*float*): Speed in meters per second | Speed in miles per hour | Convert speed: meters/sec -> miles/hour |
| `m_per_sec_to_nm_per_hr(mps)` | **mps** (*float*): Speed in meters per second | Speed in nautical miles per hour | Convert meters per second to nautical miles per hour (knots) |
| `meters_to_miles(meters)` | **meters** (*float*): Distance in meters | Distance in miles | Convert meters to statute miles |
| `miles_to_meters(miles)` | **miles** (*float*): Distance in miles | Distance in meters | Convert statute miles to meters |
| `miles_to_nm(m)` | **miles** (*float*): Distance in miles | Distance in nautical miles | Convert statute miles to nautical miles |
| `miles_to_radians(miles)` | **miles** (*float*): distance in miles | Distance measured in radians | Convert miles on the surface of the Earth to radians. |
| `nm_to_miles(nm)` | **nm** (*float*): Distance in nautical miles | Distance in miles | Convert nautical miles to statute miles |
| `radians(deg)` | **degrees** (*float*): Angle measured in degrees | Angle measured in radians | Convert degrees to radians. |
| `radians_to_km(rad)` | **radians** (*float*): Distance in radians | Distance measured in kilometers | Convert radians on the surface of the Earth to kilometers. |
| `radians_to_miles(rad)` | **radians** (*float*): Distance in radians | Distance measured in miles | Convert radians on the surface of the Earth to miles. |

## Module `tracktable.core.geomath`

### `tracktable.core.geomath` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `ECEF(point, ratio=1.0, altitudeString='')` | **points** (*A point to convert*)<br>**ratio** (*conversion ratio from km to result*)<br>**altitudeString** (*String label of altitude property*) | Single Cartesian 3D point | Convert point to ECEF. Altitude is in km. Converts Terrestrial points to cartesian coordinates. |
| `ECEF_from_meters(point, altitudeString='altitude')` | **points** (*A point to convert*)<br>**altitudeString** (*String label of altitude property*) | Single Cartesian 3D point | Convert point to ECEF using altitude in meters Converts Terrestrial points to cartesian coordinates. |
| `almost_equal(a, b, relative_tolerance=1e-06)` | **a** (*float*): First number<br>**b** (*float*): Second number Keyword Arguments:<br>**relative_tolerance** (*float*): Numbers must be close to within this fraction of their average to be considered equal (Default: 1e-6) | True/false depending on whether or not they're equal-ish | Check two numbers for equality within a tolerance |
| `altitude(thing)` | **thing** (*TrajectoryPoint or (lon, lat, altitude*): tuple): Object with an 'altitude' property or tuple of numbers | *Altitude as float*: Raises: AttributeError: if attempt at access fails | Return the altitude from a point or tuple It is often convenient to specify a point as a (lon, lat, altitude) tuple instead of a full-fledged TrajectoryPoint. By using this function to look up altitu… |
| `convex_hull_area(trajectory)` | **trajectory** (*Trajectory*): Trajectory whose hull you want to measure | Area of the trajectory's convex hull | Compute the area of the convex hull of a trajectory Area will be returned in the native area units of the domain. This is square kilometers for the terrestrial domain and untyped squared units for Ca… |
| `convex_hull_aspect_ratio(trajectory)` | **trajectory** (*Trajectory*): Trajectory whose shape you want to measure | Aspect ratio of the trajectory's convex hull | Compute the aspect ratio of the convex hull of a trajectory Aspect ratio is a dimensionless number. It refers to the ratio of the shortest axis of the polygon over the longest. Note that we compute a… |
| `convex_hull_centroid(trajectory)` | **trajectory** (*Trajectory*): Trajectory whose shape you want to measure | Centroid ratio of the trajectory's convex hull | Compute the centroid of the convex hull of a trajectory Centroid will be returned in the native units of the domain. This is: latitude, longitude (altitude) for the terrestrial domain; and x, y (z) f… |
| `convex_hull_perimeter(trajectory)` | **trajectory** (*Trajectory*): Trajectory whose hull you want to measure | Perimeter of the trajectory's convex hull | Compute the perimeter of the convex hull of a trajectory Perimeter length will be returned in the native distance units of the domain. This is kilometers for the terrestrial domain and untyped units … |
| `current_length(point)` | **Point** (*TrajectoryPoint*): Point to which we want the length | Length in domain-dependent units | Return the current length of a path in domain-dependent units This is the length up to the given point in a trajectory. Domain Information: Terrestrial: distance in km Cartesian2D: distance in units … |
| `current_length_fraction(point)` | **point** (*Point*): Point whose current length fraction we want | Fraction of total length up to this point. | Return the fraction length of a point in a trajectory This is the fraction length of all segments in the trajectory up to the given point. |
| `current_time_fraction(point)` | **point** (*Point*): Point whose current duration fraction we want | Fraction of total duration up to this point. | Return the fraction duration of a point in trajectory This is the fraction duration of all segments in the trajectory up to the given point. |
| `end_to_end_distance(trajectory)` | **trajectory** (*Trajectory*): Path whose length we want | Length in domain-dependent units | Return the distance between a path's endpoints This is just the crow-flight distance between start and end points rather than the total distance traveled. Domain Information: Terrestrial: distance in… |
| `extrapolate(start, end, t)` | **start** (*BasePoint or TrajectoryPoint*): point 1<br>**end** (*BasePoint or TrajectoryPoint*): point 2<br>**t** (*float*): interpolant | New point interpolated between start and end | Extrapolate between two points This function will extrapolate linearly between two points. It is aware of the underlying coordinate system: interpolation on the globe will be done along great circles… |
| `geometric_mean(points)` | **points** (*BasePoint or TrajectoryPoint iterable*): Points for which you want a mean | Single point of the same type that came in | Compute mean of input points This is the regular mean: just the component-wise average of the coordinates. Note: This does not yet do the right thing with terrestrial points. It should normalize thei… |
| `geometric_median(points)` | **points** (*BasePoint or TrajectoryPoint iterable*): Points for which you want a median | Single point of the same type that came in | Compute L1 multivariate median of points The multivariate median generalizes the standard 1D median to two or more dimensions. |
| `kms_to_lat(kms, latitude)` | **kms** (*float*): Kilometers<br>**latitude** (*float*): Latitude | degrees-latitude conversion for a distance in km, at a given latitude | kms_to_lat(kms: float, latitude: float between -90 and 90) -> float (in latitude) Compute the degrees-latitude conversion for a distance in km, at a given latitude. |
| `kms_to_lon(kms, latitude)` | **kms** (*float*): Kilometers<br>**latitude** (*float*): Latitude | degrees-longitude conversion for a distance in km, at a given latitude | kms_to_lon(kms: float, latitude: float between -90 and 90) -> float (in longitude) Compute the degrees-longitude conversion for a distance in km, at a given latitude. This is because as you move towa… |
| `latitude(thing)` | **thing** (*TrajectoryPoint or (lon, lat*): tuple): Object with an 'latitude' property or tuple of numbers | *Latitude as float*: Raises: AttributeError: if attempt at access fails | Return the latitude from a point or tuple It is often convenient to specify a point as a (lon, lat) tuple instead of a fullfledged TrajectoryPoint. By using this function to look up latitude we can c… |
| `latitude_degree_size(latitude)` | **latitude** (*float*): Latitude | The distance between adjacent degrees of latitude | latitude_degree_size(latitude: float between -90 and 90) -> float (in km) Compute the distance between adjacent degrees of latitude centered on a given parallel. This measurement is 111.694km at the … |
| `latitude_or_y(thing)` | **thing** (*TrajectoryPoint, (lon, lat*): tuple or (x, y) point): Object with an 'latitude' or 'y' property or tuple of numbers | *Latitude/Y as float*: Raises: AttributeError: if attempt at access fails | Return the latitude or Y-coordinate from a point or tuple |
| `longitude(thing)` | **thing** (*TrajectoryPoint or (lon, lat*): tuple): Object with an 'longitude' property or tuple of numbers | *Longitude as float*: Raises: AttributeError: if attempt at access fails | Return the longitude from a point or tuple It is often convenient to specify a point as a (lon, lat) tuple instead of a fullfledged TrajectoryPoint. By using this function to look up longitude we can… |
| `longitude_degree_size(latitude)` | **latitude** (*float*): Latitude | The distance between adjacent degrees of longitude | longitude_degree_size(latitude: float between -90 and 90) -> float (in km) Compute the distance between adjacent degrees of longitude at a given latitude. This varies from 111.32km at the equator to … |
| `longitude_or_x(thing)` | **thing** (*TrajectoryPoint, (lon, lat*): tuple or (x, y) point): Object with an 'longitude' or 'x' property or tuple of numbers | *Longitude/X as float*: Raises: AttributeError: if attempt at access fails | Return the longitude or X-coordinate from a point or tuple |
| `point_at_fraction(trajectory, time_fraction)` | **trajectory** (*Trajectory*): Path to sample<br>**time_fraction** (*float*): Value between 0 and 1. 0 is the beginning and 1 is the end. | TrajectoryPoint at specified fraction | WARNING: This function is deprecated. Use point_at_time_fraction instead. Return a point from a trajectory at a specific fraction of its duration This function will estimate a point at a trajectory a… |
| `point_at_time_fraction(trajectory, time_fraction)` | **trajectory** (*Trajectory*): Path to sample<br>**time_fraction** (*float*): Value between 0 and 1. 0 is the beginning and 1 is the end. | TrajectoryPoint at specified fraction | Return a point from a trajectory at a specific fraction of its duration This function will estimate a point at a trajectory at some specific fraction of its total duration. If the supplied fraction d… |
| `radius_of_gyration(trajectory)` | **trajectory** (*Trajectory*): Trajectory whose shape you want to measure | Radius of gyration of the trajectory | Compute the radius of gyration of a trajectory Radius of gyration is an indication of the compactness of a trajectory. Technically the result is in radians from the center of mass of the trajectory. … |
| `recompute_speed(trajectory, target_attribute_name='speed')` | **trajectory** (*Trajectory*): Any Tracktable trajectory Keyword Arguments:<br>**target_attribute_name** (*str*): Speed will be stored in this property at each point. Defaults to 'speed'. (Default: "speed") The trajectory will be modified in place instead of returning a ne… |  | Use points and timestamps to compute speed The speed data in trajectories is often suspect. This method goes through and recomputes it based on the distance between neighboring points and the time el… |
| `sanity_check_distance_less_than(max_distance)` | **max_distance** (*float*): Max allowable distance between points | True/False indicating if distance between two points is less than max distance | Check and verify distance is less than max allowable distance |
| `signed_turn_angle(a, b, c)` | **a** (*BasePoint*): first point<br>**b** (*BasePoint*): second point<br>**c** (*BasePoint*): third point | Signed angle in domain-dependent units | Return signed turn angle between (a, b) and (b, c). The magnitude of the angle tells you how far you turned. The sign of the angle tells you whether you turned right or left. Which one depends on the… |
| `speed_between(point1, point2)` | **point1** (*TrajectoryPoint*): Start point<br>**point2** (*TrajectoryPoint*): End point | Speed measured in domain-specific units as float | Return speed in km/hr between two timestamped points. Domain Information: Terrestrial: Speed is in km/hr Cartesian2D: Speed is in units/sec Cartesian3D: Speed is in units/sec |
| `subset_during_interval(trajectory, start_time, end_time)` | **trajectory** (*Trajectory*): Path to sample<br>**start_time** (*datetime*): Timestamp for beginning of subset<br>**end_time** (*datetime*): Timestamp for end of subset | Trajectory for desired interval | Return a subset of a trajectory between two times This function will extract some (possibly empty) subset of a trajectory between two timestamps. If the time interval is entirely outside the trajecto… |
| `unsigned_turn_angle(a, b, c)` | **a** (*BasePoint*): first point<br>**b** (*BasePoint*): second point<br>**c** (*BasePoint*): third point | Angle in domain-dependent units | Return unsigned turn angle between (a, b) and (b, c). The magnitude of the angle tells you how far you turned. This function will not tell you whether you turned right or left - for that you need sig… |
| `xcoord(thing)` | **thing** (*Tracktable object*): Object with an 'x' property or tuple of numbers | Number corresponding to x coordinate Raises: AttributeError: if attempt at access fails | Return what we think is the X-coordinate for an object. If the supplied thing has a property named 'x' then we return that. Otherwise we try to return its first element. |
| `ycoord(thing)` | **thing** (*Tracktable object*): Object with an 'y' property or tuple of numbers | Number corresponding to y coordinate Raises: AttributeError: if attempt at access fails | Return what we think is the Y-coordinate for an object. If the supplied thing has a property named 'y' then we return that. Otherwise we try to return its second element. |

## Module `tracktable.core.log`

### `tracktable.core.log` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `log_level()` | *(none)* | Current log level as an integer. | Retrieve the global log level This is a convenience function provided for symmetry with `set_log_level`. It retrieves the current log level and returns it as an integer. You could just as easily call… |
| `set_log_level(level)` | **level** (*int*): desired minimum log level. This will usually be one of the constants defined in the `logging` module: `NOTSET`, `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `FATAL`… | No return value. | Set the global log level for both C++ and Python code In Release 1.3, Tracktable uses separate loggers for its C++ and Python code. This function will set the log level on both of them at once. Note:… |
| `warn_deprecated(message)` | **message** (*str*): What to print on the console | No return value. | Warn the caller that a function is deprecated This function prints a message and possibly raises an exception when a deprecated function is called. It must be used in the body of the function itself. |

## Module `tracktable.core.misc`


### `tracktable.core.misc.IterableWrapper`

Wrap up an iterable for later use When assembling a data flow pipeline we would like to separate the actions of hooking up the pipeline and reading data from it.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, inner_iter)` | **inner_iter** (*iterable*): Thing to wrap |  | Wrap another iterable |
| `next(self)` | *(none)* | Whatever the inner iterator returns Raises: StopIteration | Internal method This is how Python objects iterate. You get things from them by calling __next__() over and over until they raise StopIteration to tell you that there's nothing left. Note: This has c… |

## Module `tracktable.core.simple_timezone`


### `tracktable.core.simple_timezone.SimpleTimeZone` (extends `tzinfo`)

Trivial time zone struct for use with datetime. We use this when we don't need the full power of the pytz package. Attributes: offset (datetime.timedelta): Offset from UTC name (str): Human-readable name for timezone

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, hours=0, minutes=0, name='UTC')` | hours, minutes, name |  | Initialize a timezone to UTC. Keyword Args: hours (integer): Hours away from UTC (Default: 0) minutes (integer): Minutes to add to the hours (Default: 0) name (str): Human-readable name for time zone… |
| `dst(self, dt)` | **dt** (*datetime.datetime*): Timestamp to check for DST | Zero time offset | Return daylight savings time offset Since we don't support daylight savings time in SimpleTimeZone this is always zero. |
| `localize(self, timestamp)` | **timestamp** (*datetime.datetime*): Timestamp object to make aware | New datetime.datetime object with this timezone attached | Convert a datetime into an 'aware' datetime object by replacing its time zone |
| `utcoffset(self, dt)` | **dt** (*datetime.timedelta*): Not used |  | Return offset from UTC This method is required by the Python datetime library in order to create 'aware' datetime objects. |

## Module `tracktable.core.test_utilities`

### `tracktable.core.test_utilities` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `compare_html_docs(expected, actual, ignore_uuids=False)` | expected, actual, ignore_uuids |  | Compare two html documents Compares the two documents given and optionally ignores certain uuids (helpful for comparing html output from folium) |
| `compare_html_to_ground_truth(filename, ground_truth_dir, test_dir, ignore_uuids=False)` | filename, ground_truth_dir, test_dir, ignore_uuids |  | Compare an HTML document to a ground truth HTML document Append filename to given paths and compare the HTML documents at those locations. Ignore certain UUIDs if set. |
| `compare_image_to_ground_truth(filename, ground_truth_dir, test_dir, tolerance=1)` | **filename** (*str*): Filename for image<br>**ground_truth_dir** (*str*): Path to ground truth directory<br>**test_dir** (*str*): Path to test directory Keyword Args:<br>**tolerance** (*float*): Number from 0 to 255 describing how much per-pixel difference is acceptable (Default: 1) | Error or No Error depending on result of comparison | Compare test image to ground truth image. |
| `compare_images(expected, actual, tolerance=1, absolute_diff_filename=None, signed_diff_filename=None)` | **expected** (*str*): Filename for expected image<br>**actual** (*str*): Filename for actual image Keyword Args:<br>**tolerance** (*float*): Number from 0 to 255 describing how much per-pixel difference is acceptable (Default: 1) | None if images compare equal, string explaining problem if images are different Note: At present we delegate this to Matplotlib's image comparison routine sinc… | Compare two images pixel-by-pixel. |
| `create_random_point(point_class, add_properties=False)` | point_class, add_properties |  |  |
| `create_random_trajectory(trajectory_class, point_class, min_length=10, max_length=100)` | trajectory_class, point_class, min_length, max_length |  |  |
| `create_random_trajectory_point(point_class)` | point_class |  |  |
| `image_mse(imageA, imageB)` | **imageA** (*Image*): PIL Image A<br>**imageB** (*Image*): PIL Image B | the MSE, the lower the error, the more "similar" the two images are | Compute the 'Mean Squared Error' between two images The 'Mean Squared Error' is the sum of the squared difference between the two images |
| `image_pCorr(imageA, imageB)` | **imageA** (*Pil Image A*)<br>**imageB** (*Pil Image B*) | the maximum Pearson correlation between image A (truth), and all 1-pixel shifts possible of image B. | Compute the Pearson correlation coefficient between two images |
| `image_shifter(imageA, imageB)` | **imageA** (*Image*): PIL image A<br>**imageB** (*Image*): PIL image B | a 9 x rows-2 x cols-2 x channels numpy array | create a resized truth, and shifted, resized results. |
| `pickle_and_unpickle(thing)` | thing |  |  |
| `set_random_coordinates(thing, min_coord=-85, max_coord=85)` | thing, min_coord, max_coord |  |  |
| `set_random_properties(thing)` | thing |  |  |
| `version_appropriate_string_buffer(contents=None)` | contents |  |  |

## Module `tracktable.core.testutils`

### `tracktable.core.testutils` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `compare_text_files(file1, file2)` | **file1** (*str*): Filename for test output file 1<br>**file2** (*str*): Filename for test output file 2 | True or False | Compare two test output text files. |

## Module `tracktable.core.timestamp`

### `tracktable.core.timestamp` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `localize_timestamp(naive_ts, utc_offset=0)` | **naive_ts** (*datetime*): Timestamp to localize Keyword Args:<br>**utc_offset** (*integer*): Number of hours offset from UTC.  You can also specify a fraction of an hour as '0530', meaning 5 hours 30 minutes.  (Default: 0) | A new datetime imbued with the desired time zone | Imbue a naive timestamp with a timezone Python has two kinds of timestamps: naive (just a datetime, no time zone) and aware (time plus time zone).  Mixing the two is awkward.  Thie routine will assig… |

### `tracktable.core.timestamp.Timestamp`

Convenience class that can convert from different formats to an 'aware' datetime

| Method | Input | Output | Description |
|---|---|---|---|
| `beginning_of_time()` | *(none)* | Timestamp equal to January 1, 1400. | Return a timestamp guaranteed to be before any legal data point |
| `from_any(thing)` | **thing** (*Various*): String, datetime, or dict (see above) | Timezone-aware datetime object | Try to construct a timestamp from whatever we're given. The possible inputs can be: - a Python datetime (in which case we just return a copy of the input) - a string in the format '2013-04-05 11:23:4… |
| `from_datetime(mytime)` | **mytime** (*datetime*): Possibly-naive timestamp | New datetime that will definitely have a time zone attached | Convert a datetime to an aware timestamp |
| `from_dict(mydict)` | **mydict** (*dict*): Dict with zero or more of 'hour', 'minute', 'second', 'year', 'month', 'day', and 'utc_offset' entries.  Missing entries will be set to their minimum legal val… | An aware datetime object imbued with tracktable.core.DEFAULT_TIMEZONE unless a 'utc_offset' value is specified, in which case the specified time zone will be u… | Construct a datetime from a dict with named elements. |
| `from_string(timestring, format_string=None)` | **timestring** (*str*): String containing your timestamp Keyword Arguments: format_string (str): Format string for datetime.strptime | An aware datetime object.  By default this will be imbued with tracktable.core.timestamp.DEFAULT_TIMEZONE.  If you used a format string with %z or %Z then you … | Convert from a string to a datetime Populate from a string such as '2012-09-10 12:34:56' or '2012-09-10T12:34:56'.  Note that you *must* have both a date and a time in that format or else the method … |
| `from_struct_time(mytime)` | **mytime** (*time.struct_time*): Source time | An aware datetime object imbued with tracktable.core.timestamp.DEFAULT_TIMEZONE. | Construct a datetime from a time.struct_time object. |
| `sanity_check(timestamp)` | **timestamp** (*datetime*): Timestamp to check | Timestamp argument if sane, None if not | Check to see whether a timestamp might be real We assume that any timestamp after the year 1600 has a non-zero chance of being real and that anything before that is bogus. |
| `to_iso_string(dt, include_tz=True)` | **dt** (*datetime*): Timezone-aware datetime object Keyword Args:<br>**include_tz** (*bool*): Whether or not to append a '+XXXX' timezone offset (Default: True) | String representation of the timestamp | Convert a timestamp to a string in format YYYY-MM-DDTHH:MM:SS |
| `to_string(dt, format_string='%Y-%m-%d %H:%M:%S', include_tz=True)` | **dt** (*datetime*): Timestamp object to stringify Keyword Args:<br>**format_string** (*str*): String to pass to datetime.strftime() that describes format (Default: '%Y-%m-%d %H:%M:%S)<br>**include_tz** (*bool*): Whether or not to append timezone UTC offset  (Default: True) | String version of timestamp | Convert a datetime to a string Format contents as a string, by default formatted as '2013-04-21 14:45:00'.  You may supply an argument 'format_string' if you want it in a different form.  See the doc… |
| `truncate_to_day(orig_dt)` | **orig_dt** (*datetime*): Input datetime | New timestamp with hours=0, minutes=0 and seconds=0 | Zero out the time portion of a timestamp |
| `truncate_to_hour(orig_dt)` | **orig_dt** (*datetime*): Input datetime | New timestamp with minutes=0 and seconds=0 | Zero out the minutes and seconds in a timestamp |
| `truncate_to_minute(orig_dt)` | **orig_dt** (*datetime*): Input datetime | New timestamp with seconds=0 | Zero out the seconds in a timestamp |
| `truncate_to_year(orig_dt)` | **orig_dt** (*datetime*): Input datetime | New timestamp with month=1, day=1, hours=0, minutes=0 and seconds=0 | Zero out all but the year in a timestamp |

## Module `tracktable.data_generators.heatmap_point`

### `tracktable.data_generators.heatmap_point` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `generate_heatmap_points(**kwargs)` | kwargs |  |  |
| `n_largest_cities(howmany)` | howmany |  | n_largest_cities(howmany: int) -> list of CityInfo objects Retrieve a list of the N largest cities in the world (by population) sorted in descending order. |
| `point_radius_for_city(city)` | city |  | point_radius_for_city(city: tracktable.info.cities.CityInfo) -> float(km) Return a radius proportional to a city's population.  Arbitrarily, a city with a population of 1 million will get a radius of… |
| `points_near_city(city, num_points)` | city, num_points |  |  |
| `write_points_to_file(point_source, outfile)` | point_source, outfile |  |  |

## Module `tracktable.data_generators.point`

### `tracktable.data_generators.point` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `random_box_uniform(min_corner, max_corner, num_points=100)` | **min_corner** (*Tracktable point type*): lower left / SW corner of bounding box<br>**max_corner** (*Tracktable point type*): upper right / NE corner of bounding box<br>**num_points** (*int*): How many points you want | Iterable of points | Generate points uniformly within a bounding box This will generate points according to a uniform random distribution within a specified bounding box. Note that the uniformity is with respect to each … |
| `random_circle_linear_falloff(seed_point, num_points=100, max_radius_km=100)` | **seed_point** (*tracktable.domain.terrestrial.BasePoint*): Center of point cloud<br>**num_points** (*integer, default 100*): Number of points to generate<br>**max_radius** (*float, non-negative*): How far the points can be from the center (default 100km) | Iterable of points of same type as seed point Note: Formula from www.movable-type.co.uk/scripts/latlong.html | Generate points within a certain radius of a seed point Point density falls off linearly with distance from the seed point. Note: Right now this function is specialized for terrestrial coordinates. T… |

## Module `tracktable.data_generators.trajectory`

### `tracktable.data_generators.trajectory` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `generate_airport_trajectory(start_airport, end_airport, **kwargs)` | **start_airport** (*Airport*): starting airport<br>**end_airport** (*Airport*): ending airport<br>****kwargs** (*see _trajectory_point_generator for values*) | TerrestrialTrajectory | Create a trajectory object from a starting airport to an ending airport. |
| `generate_bbox_trajectories(start_bbox, end_bbox, num_paths, flight_prefix, **kwargs)` | **start_bbox** (*BoundingBox*): starting airport<br>**end_bbox** (*BoundingBox*): ending airport<br>**num_paths** (*int*): number of trajectories to generate<br>**flight_prefix** (*string*): prefix to use for trajectory ids<br>****kwargs** (*see _trajectory_point_generator for values*) | List of TerrestrialTrajectory Objects | Generate terrestrial trajectories using randomly selected points from within two bounding boxes. Uses parameters from _trajectory_point_generator. |
| `generate_port_trajectory(start_port, end_port, **kwargs)` | **start_port** (*Port*): Starting port of trajectory<br>**end_port** (*Port*): Ending port of trajectory<br>****kwargs** (*see _trajectory_point_generator for values*) | TerrestrialTrajectory | Create a trajectory object from a starting port to an ending port. |
| `generate_random_airport_trajectories(**kwargs)` | ****kwargs** (*see _airport_random_path_point_generators for values*) | List of TerrestrialTrajectory Objects | Create a list of trajectories from a list of iterables. This function is basically a trajectory wrapper for the _airport_random_path_point_generators method. |
| `n_largest_airports(howmany)` | **howmany** (*int*): n | List of Airport Objects | Retrieve a list of the N busiest airports in the world (by passenger traffic) sorted in descending order. |

## Module `tracktable.domain`

### `tracktable.domain` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `domain_class(domain_name, class_name)` | domain_name, class_name | Class object for the specified class. Raises: AttributeError: you specified a domain or a class that doesn't exist | Fetch the class object for a named class in a named domain Given the name of a Tracktable domain (terrestrial, cartesian2d, cartesian3d, feature_vectores) and the name of a class (BasePoint, Trajecto… |
| `domain_class_for_object(thing, desired_class)` | **thing** (*object*): Tracktable domain object<br>**desired_class** (*string*): Name of desired class | Class object for the requested class Raises: AttributeError: you supplied an object that does not have a 'domain' attribute or asked for a domain class that do… | domain_class_for_object(thing: object, class_name: string) -> class object Given a Tracktable object (point, trajectory point, trajectory or bounding box) and the name of a related class, return the … |
| `domain_module_for_object(thing)` | **thing** (*object*): Tracktable domain object | Module object for that point's domain Raises: AttributeError: you supplied an object that does not have a 'domain' attribute | domain_module_for_object(thing: object) -> domain module Given a Tracktable object (point, trajectory point, trajectory or bounding box), return the module for that object's point domain. This helps … |
| `domain_module_from_name(_domain)` | _domain | Module object for specified domain Raises: AttributeError: you've asked for a domain that doesn't exist | domain_module_from_name(name: string) -> domain module Given the name of one of Tracktable's point domains (terrestrial, cartesian2d, cartesian3d), return the module object for that domain. This help… |

## Module `tracktable.domain.cartesian2d`

### `tracktable.domain.cartesian2d` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `identity_projection(*coord_lists)` | **coord_lists** (*tuple*): Tuple of coordinates | coord_lists | Return the input corrdinate tuple to determine indentity projection |

### `tracktable.domain.cartesian2d.TrajectoryWriter`

Simple class to encapsulate the Trajectory Writer capabilities of the Cartesian2D domain Attributes: writer (TrajectoryWriterCartesian2D): Output writer for a Cartesian2D trajectory output (StringIO.StringIO or io.BytesIO buffer): String or Byte buffer to output to

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, output)` | output |  | Initialize self.  See help(type(self)) for accurate signature. |
| `write(self, trajectories)` | **trajectories** (*list*): List of trajectories to be written out | No return value | Write the Cartesian2D trajectories |

## Module `tracktable.domain.cartesian3d`


### `tracktable.domain.cartesian3d.TrajectoryWriter`

Simple class to encapsulate the Trajectory Writer capabilities of the Cartesian3D domain Attributes: writer (TrajectoryWriterCartesian3D): Output writer for a Cartesian3D trajectory output (StringIO.StringIO or io.BytesIO buffer): String or Byte buffer to output to

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, output)` | output |  | Initialize self.  See help(type(self)) for accurate signature. |
| `write(self, trajectories)` | **trajectories** (*list*): List of trajectories to be written out | No return value | Write the Cartesian3D trajectories |

## Module `tracktable.domain.rtree`


### `tracktable.domain.rtree.RTree`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, points=None)` | points |  | Initialize self.  See help(type(self)) for accurate signature. |
| `find_nearest_neighbors(self, seed_point, num_neighbors)` | **seed_point** (*Tracktable point*): Point whose neighbors you want to find<br>**num_neighbors** (*int*): How many neighbors to find<br>**Returns** (*Sequence of points originally supplied*) |  | Find points near a search point Finds the K nearest neighbors to a search point. Note: That if the search point is already present in the R-tree then it will be one of the results returned. |
| `find_points_in_box(self, min_corner, max_corner)` | **min_corner** (*Tracktable point*): Minimum corner to bound the box<br>**max_corner** (*Tracktable point*): Maximum corner to bound the box<br>**Returns** (*Sequence of points originally supplied*) |  | Find points inside a box Finds all of the points in a box between minimum and maximum corner points. |
| `insert_point(self, point)` | **point** (*array-like or FeatureVector*): Point to add.  If this is not the first point added, it must have the same dimension as all previous points. | *No return value.*: Raises: ValueError: The point you have supplied has a different number of components than the points already in the tree. | Add a single point to the R-tree. |
| `insert_points(self, points)` | **points** (*sequence of points*): Points to insert into the R-tree. |  | Add many points to the R-tree |
| `intersects(self, min_corner, max_corner)` | **min_corner** (*Tracktable point*): Minimum corner to bound the box<br>**max_corner** (*Tracktable point*): Maximum corner to bound the box<br>**Returns** (*Sequence of points originally supplied*) |  | Find points/objects that intersect a box Finds all of the points/objects that intersect a box between minimum and maximum corner points. |

## Module `tracktable.domain.terrestrial`


### `tracktable.domain.terrestrial.TrajectoryWriter`

Simple class to encapsulate the Trajectory Writer capabilities of the Terrestrial domain Attributes: writer (TrajectoryWriterTerrestrial): Output writer for Terrestrial trajectories output (StringIO.StringIO or io.BytesIO buffer): String or Byte buffer to output to

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, output)` | output |  | Initialize self.  See help(type(self)) for accurate signature. |
| `write(self, trajectories)` | **trajectories** (*list*): List of trajectories to be written out | No return value | Write the Terrestrial trajectories |

## Module `tracktable.feature.annotations`

### `tracktable.feature.annotations` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `available_annotations()` | *(none)* | All of the possible annotation types | Supply all available annotations |
| `climb_rate(trajectory, max_climb=2000)` | **trajectory** (*Trajectory*): Trajectory to be annotated with climb rate Keyword Args:<br>**max_climb** (*int*): max climb rate (Default: 2000) | Trajectory annotated with climb rate | Annotate points in an AirTrajectory with climb rate usage: climb_rate(t: AirTrajectory) -> None This will add a property 'climb_rate' to each point in the input trajectory. This is measured in units/… |
| `compute_speed_from_positions(trajectory)` | **trajectory** (*Trajectory*): Trajectory to be annotated with speeds | Trajectory annotated with point-to-point speeds | Annotate points in an Trajectory with point-to-point speeds This will add a property "speed" to each point in the input trajectory. This property will be 0 at the first point, 1 at the last point, an… |
| `get_airspeed(trajectory, min_speed=0, max_speed=980)` | **trajectory** (*Trajectory*): Trajectory containing speeds Keyword Args:<br>**min_speed** (*float*): Minimum speed in kilometers per hour. This will be mapped to the bottom of the scalar range and thus the bottom of the color map. Defaults to 0. (Default: 0)<br>**max_speed** (*float*): Maximum speed in kilometers per hour. This will be mapped to the top of the scalar range and thus the top of the color map. Defaults to 980 (0.8 Mach, a common… | A vector of scalars that can be used as input to a colormap. | Return a vector of scalars for point-to-point speeds This is a feature accessor that can be used to color a trajectory. It will map the 'speed' property into a range from 0 to 1. |
| `get_climb_rate(trajectory, max_velocity=2000)` | **trajectory** (*Trajectory*): Trajectory to be annotated with climb rate Keyword Args:<br>**max_velocity** (*int*): max possible velocity to use when calculating climb rate (Default: 2000) | A vector of scalars with point-to-point climb rates | Return a vector of scalars for point-to-point climb rate |
| `get_progress(trajectory)` | **trajectory** (*Trajectory*): Trajectory containing flight progress | A vector of scalars with point-to-point flight progress | Return a vector of scalars for point-to-point flight progress |
| `get_speed(trajectory)` | **trajectory** (*Trajectory*): Trajectory containing speeds | Numpy array containing the speed value for each point | Get the speed for a trajectory without any scaling. |
| `get_speed_over_water(trajectory, min_speed=0, max_speed=60)` | **trajectory** (*Trajectory*): Trajectory containing speeds Keyword Args:<br>**min_speed** (*float*): Minimum speed in kilometers per hour. This will be mapped to the bottom of the scalar range and thus the bottom of the color map. Defaults to 0. (Default: 0)<br>**max_speed** (*float*): Maximum speed in kilometers per hour. This will be mapped to the top of the scalar range and thus the top of the color map. Defaults to 60 km/h (32 knots, very… | A vector of scalars that can be used as input to a colormap. | Return a vector of scalars for point-to-point speeds over water This is a feature accessor that can be used to color a trajectory. It will map the 'speed' property into a range from 0 to 1. |
| `progress(trajectory)` | **trajectory** (*Trajectory*): Trajectory to be annotated with flight progress | Trajectory annotated with flight progress | Annotate points in an AirTrajectory with flight progress usage: progress(t: AirTrajectory) -> None This will add a property "progress" to each point in the input trajectory. This property will be 0 a… |
| `register_annotation(feature_name, compute_feature, retrieve_feature)` | feature_name, compute_feature, retrieve_feature |  |  |
| `retrieve_feature_accessor(name)` | **name** (*str*): Name of feature | Accessor related to the feature | Supply feature accessor |
| `retrieve_feature_function(name)` | **name** (*str*): Name of feature | Function related to the feature | Supply feature function |

## Module `tracktable.feature.interleave_points`

### `tracktable.feature.interleave_points` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `interleave_points_by_timestamp(*point_sources)` | ***point_sources** (*iterables*): One or more iterables of points | TrajectoryPoint instances sorted by increasing timestamp | From a series of point sources, generate a new sequence sorted by timestamp. Given one or more point sources that are themselves sorted by timestamp, generate a new sequence containing all of the poi… |

## Module `tracktable.feature.interpolated_points`


### `tracktable.feature.interpolated_points.TrajectoryPointSource`

Generate points interpolated between start and finish. Attributes: start_point (TrajectoryPoint): Location for first point end_point (TrajectoryPoint): Location for last point num_points (integer): Number of points in the path (at least 2)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize an empty point source. |
| `points(self)` | *(none)* | An iterable of TrajectoryPoint instances Raises: ValueError: impossible / illegal values specified for one or more parameters | Return an iterable containing the generated points in the trajectory. Longitude, latitude, altitude (if present) and time will be interpolated evenly from start_point to end_point and start_time to e… |

## Module `tracktable.filter.trajectory`


### `tracktable.filter.trajectory.ClipToTimeWindow`

Truncate trajectories to fit within a time window Given an iterable of Trajectory objects, return those portions of each trajectory that fit within the specified time window. Interpolate endpoints as necessary. Attributes: input (iterable): Source of Trajectory objects start_time (datetime): Beginn…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize ClipToTimeWindow with no input and no begin/end time. |
| `trajectories(self)` | *(none)* | Trajectories derived from input trajectories. Each trajectory is guaranteed to fall entirely within the window specified by self.start_time and self.end_time. … | Return sub-trajectories within window. Note: Since this is a generator, you can only traverse the sequence once unless you collect it in a list yourself. |

### `tracktable.filter.trajectory.FilterByAltitude`

Filter out trajectories that don't intersect an interval of altitude Given a source that produces Trajectories, return only those trajectories that have at least one point between min_altitude and max_altitude. Like FilterByBoundingBox, no clipping will take place. If a trajectory crosses the speci…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize the filter with a bounding box that covers the whole world. |
| `trajectories(self)` | *(none)* | Trajectory objects that fall within the altitude region | Return just the trajectories that intersect the bounding box |

### `tracktable.filter.trajectory.FilterByBoundingBox`

FilterByBoundingBox: Eliminate trajectories that don't intersect a given box Given a source that produces Trajectories, return only those trajectories that intersect the specified bounding box. No clipping or subsetting is performed: if at least one point is within the desired region you will get t…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize the filter with a bounding box that covers the whole world. |
| `trajectories(self)` | *(none)* | Trajectory objects with at least one point inside the bounding box | Return just those trajectories that intersect the bounding box |

### `tracktable.filter.trajectory.FilterByPolygon`

Filter out trajectories that lie within a shoreline, river or border polygon Given a source that produces Trajectories, return only those trajectories that are outside of a given shoreline, river or border polygon. Trajectories will only be filtered out if the entire trajectory is contained within …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize the filter with no trajectory input or polygon |
| `trajectories(self)` | *(none)* | Trajectory objects that are entirely outside of the given polygon | Return just the trajectories that are entirely outside of the given polygon |

## Module `tracktable.info.airports`

### `tracktable.info.airports` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `airport_information(airport_code)` | **airport_code** (*str*): ICAO or IATA code for an airport | Airport object containing requested information. Raises: KeyError: no such airport | Look up information about an airport |
| `airport_size_rank(airport_code)` | **airport_code** (*str*): IATA or ICAO airport identifier | Integer ranking. 1 is the largest, higher values are smaller. | Return an airport's global rank by size |
| `airport_tier(airport_code)` | **airport_code** (*str*): IATA/ICAO airport identifier | *String*: tier1, tier2, tier3 or tier4 Raises: KeyError: no such airport | Return an estimated tier for an airport We divide airports roughly into 4 tiers (chosen purely by hand) for a classification task. This function lets us retrieve the tier assigned to any given airpor… |
| `all_airports()` | *(none)* | Unsorted list of airport objects. | Return all the airport records we have |
| `all_airports_within_bounding_box(bounding_box)` | **bounding_box** (*str*): Bounding box to return all airports from. | Dictionary of airports from the given bounding box. | Return all the airport records we have from a given bounding box. |
| `build_airport_dict()` | *(none)* | *None*: Side Effects: Airport data will be loaded if not already in memory | Assemble the airport dictionary on first access This function is called whenever the user tries to look up an airport. It checks to make sure the table has been populated and, if not, loads it from d… |
| `retrieve(filename=None, file_ext=None, print_filenames=False, print_extensions=False)` | filename, file_ext, print_filenames, print_extensions | dictionary if no filename or file extension is specified, string containing a file's path if a filename is specified or list of strings if a file extension is … | Retrieve files to load/use within Tracktable. Keyword Arguments: filename (str): File to retrieve from the DATA_FILENAMES dictonary. (Default: None) file_ext (str): File extension to match against th… |

### `tracktable.info.airports.Airport`

Information about a single airport Attributes: iata_code (str): 3-letter IATA airport identifier icao_code (str): 4-leter ICAO airport identifier name (str): Human-readable airport name city (str): City where airport is located country (str): Country where airport is located position (tuple): (long…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize an empty airport |

## Module `tracktable.info.borders`

### `tracktable.info.borders` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `all_borders(resolution='low', level='L1')` | resolution, level | List of river objects. Raises: ValueError: Unknown resolution or level | Return all the river records at the given level and resolution. Keyword Arguments: resolution (string): Resolution of the shapes to pull from the shapefile. (Default: "low") level (string): See the d… |
| `all_borders_within_bounding_box(bounding_box, resolution='low', level='L1')` | **bounding_box** (*Bounding Box*): Bounding box to return all river from. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_river_dict() for more information about levels. (Default: "L1") | Dictionary of rivers from the given bounding box. Raises: ValueError: Unknown resolution or level | Return all the river records that exist in the given given bounding box. |
| `border_information(index, resolution='low', level='L1')` | **index** (*int*): Index of the desired river to retrieve information for. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_river_dict() for more information about levels. (Default: "L1") | River object at the specified index, resolution and level. Raises: KeyError: No such river ValueError: Unknown resolution or level | Retrieve a specific river shape's information. Shapes are sorted from largest to smallest. |
| `buffer(points, buffer=10)` | **points** (*Shapely Points*): Bounding box to return all river from. Keyword Arguments:<br>**buffer** (*int*): Distance to buffer in km. (Default: 10) | Buffered polygon. | Return a buffered polygon for the given set of points. |
| `build_border_dict(resolution='low', level='L1')` | resolution, level | *None*: Side Effects: Shapefile data will be loaded if not already in memory | Assemble the border dictionary on first access This function is called whenever the user tries to look up an border. It checks to make sure the table has been populated and, if not, loads it from dis… |

### `tracktable.info.borders.Border`

Information about a single border Attributes: resolution (str): Fidelity of the given shape level (str): Hierarchical level that contains specific information, see the build_border_dict() docstring for more information polygon (Shapely Polygon): Shapely polygon generated from the points of the give…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, resolution='low', level='L1')` | resolution, level |  | Initialize an empty border |

## Module `tracktable.info.cities`

### `tracktable.info.cities` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `cities_in_bbox(bbox_min=(-180, -90), bbox_max=(180, 90), minimum_population=0)` | bbox_min, bbox_max, minimum_population | List of CityInfo objects. | Return all the cities in a bounding box. Keyword Args: bbox_min (TrajectoryPoint): Southwest corner of bounding box, (Default: (-180, -90)) bbox_max (TrajectoryPoint): Northeast corner of bounding bo… |
| `get_city(name, country=None, location=None)` | **name** (*str*): City name to search for Keyword Arguments:<br>**country** (*str*): two character country code.  (Default: None).<br>**location** (*tuple, TrajectoryPoint, BasePoint*): location to search near (Default: None). | A CityInfo object or None if no records are found. | Returns a city that most closely matches the input data. In the case that multiple cities with the same name are found, the closest to the given location will be used. In the case that multiple citie… |
| `largest_cities_in_bbox(bbox_min=(-180, -90), bbox_max=(180, 90), count=10)` | bbox_min, bbox_max, count | A list of CityInfo objects. | Return the largest N cities in a bounding box. A city's size is measured by its population. Keyword Args: bbox_min (TrajectoryPoint): Southwest corner of bounding box. (Default: to (-180, -90)). bbox… |

### `tracktable.info.cities.CityInfo`

Brief information about a city. Attributes: country_code (str): 2-character abbreviation for country name (str): City name population (int): Estimated population location (TerrestrialBasePoint): location of city

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize an empty city. |

## Module `tracktable.info.ports`

### `tracktable.info.ports` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `all_ports()` | *(none)* | Unsorted list of port objects. | Return all the port records we have. |
| `all_ports_by_country(country)` | **country** (*str*): Country to return all ports from. | Dictionary of ports from the given country. | Return all the port records we have for a given country. |
| `all_ports_by_water_body(water_body)` | **water_body** (*str*): Water body to return all ports from. | Dictionary of ports from the given water body. | Return all the port records we have from a given water body. |
| `all_ports_by_wpi_region(wpi_region)` | **wpi_region** (*str or int*): WPI region and/or accompanying numeric value to return all ports from. For example, wpi_region can be of the format ``Australia -- 53290`` (str) OR ``Australia… | Dictionary of ports from the given wpi region. | Return all the port records we have from a given wpi region. |
| `all_ports_within_bounding_box(bounding_box)` | **bounding_box** (*Bounding Box*): Bounding box to return all ports from. | Dictionary of ports from the given bounding box. | Return all the port records we have from a given bounding box. |
| `build_port_dict()` | *(none)* | *None*: Side Effects: Port data will be loaded if not already in memory | Assemble the port dictionary on first access This function is called whenever the user tries to look up an port. It checks to make sure the table has been populated and, if not, loads it from disk. |
| `port_information(port_info, country=None)` | **port_info** (*str or int*): Name (str), Alternate Name (str) or World Port Index Number (int) of port Keyword Arguments:<br>**country** (*string*): Country containing the desired port. (Default: None) | Port object containing requested information or list of ports if there are multiple matching port names. Raises: KeyError: no such port | Look up information about an port |

### `tracktable.info.ports.Port`

Information about a single port Attributes: world_port_index_number (str): Arbitrary index number of the given port region (str): WPI specified region of port name (str): Human-readable port name alternate_name (str): Alternate human-readable port name, i.e. a different name for given port un_locod…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize an empty port |

## Module `tracktable.info.rivers`

### `tracktable.info.rivers` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `all_rivers(resolution='low', level='L01')` | resolution, level | List of river objects. Raises: ValueError: Unknown resolution or level | Return all the river records at the given level and resolution. Keyword Arguments: resolution (string): Resolution of the shapes to pull from the shapefile. (Default: "low") level (string): See the d… |
| `all_rivers_within_bounding_box(bounding_box, resolution='low', level='L01')` | **bounding_box** (*Bounding Box*): Bounding box to return all river from. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_river_dict() for more information about levels. (Default: "L01") | Dictionary of rivers from the given bounding box. Raises: ValueError: Unknown resolution or level | Return all the river records that exist in the given given bounding box. |
| `buffer(points, buffer=10)` | **points** (*Shapely Points*): Bounding box to return all river from. Keyword Arguments:<br>**buffer** (*int*): Distance to buffer in km. (Default: 10) | Buffered polygon. | Return a buffered polygon for the given set of points. |
| `build_river_dict(resolution='low', level='L01')` | resolution, level | *None*: Side Effects: Shapefile data will be loaded if not already in memory | Assemble the river dictionary on first access This function is called whenever the user tries to look up an river. It checks to make sure the table has been populated and, if not, loads it from disk.… |
| `river_information(index, resolution='low', level='L01')` | **index** (*int*): Index of the desired river to retrieve information for. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_river_dict() for more information about levels. (Default: "L01") | River object at the specified index, resolution and level. Raises: KeyError: No such river ValueError: Unknown resolution or level | Retrieve a specific river shape's information. Shapes are sorted from largest to smallest. |

### `tracktable.info.rivers.River`

Information about a single river Attributes: resolution (str): Fidelity of the given shape level (str): Hierarchical level that contains specific information, see the build_river_dict() docstring for more information polygon (Shapely Polygon): Shapely polygon generated from the points of the given …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, resolution='low', level='L01')` | resolution, level |  | Initialize an empty river |

## Module `tracktable.info.shorelines`

### `tracktable.info.shorelines` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `all_shorelines(resolution='low', level='L1')` | resolution, level | List of shoreline objects. Raises: ValueError: Unknown resolution or level | Return all the shoreline records at the given level and resolution. Keyword Arguments: resolution (string): Resolution of the shapes to pull from the shapefile. (Default: "low") level (string): See t… |
| `all_shorelines_within_bounding_box(bounding_box, resolution='low', level='L1')` | **bounding_box** (*Bounding Box*): Bounding box to return all shoreline from. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_shoreline_dict() for more information about levels. (Default: "L1") | Dictionary of shorelines from the given bounding box. Raises: ValueError: Unknown resolution or level | Return all the shoreline records that exist in the given given bounding box. |
| `buffer(points, buffer=10)` | **points** (*Shapely Points*): Bounding box to return all shoreline from. Keyword Arguments:<br>**buffer** (*int*): Distance to buffer in km. (Default: 10) | Buffered polygon. | Return a buffered shapely polygon for the given set of points. |
| `build_shoreline_dict(resolution='low', level='L1')` | resolution, level | *None*: Side Effects: Shapefile data will be loaded if not already in memory | Assemble the shoreline dictionary on first access This function is called whenever the user tries to look up a shoreline. It checks to make sure the table has been populated and, if not, loads it fro… |
| `shoreline_information(index, resolution='low', level='L1')` | **index** (*int*): Index of the desired shoreline to retrieve information for. Keyword Arguments:<br>**resolution** (*string*): Resolution of the shapes to pull from the shapefile. (Default: "low")<br>**level** (*string*): See the docstring for build_shoreline_dict() for more information about levels. (Default: "L1") | Shoreline object at the specified index, resolution and level. Raises: KeyError: No such shoreline ValueError: Unknown resolution or level | Retrieve a specific shoreline shape's information. Shapes are sorted from largest to smallest. |

### `tracktable.info.shorelines.Shoreline`

Information about a single shoreline Attributes: resolution (str): Fidelity of the given shape level (str): Hierarchical level that contains specific information, see the build_shoreline_dict() docstring for more information polygon (Shapely Polygon): Shapely polygon generated from the points of th…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, resolution='low', level='L1')` | resolution, level |  | Initialize an empty shoreline |

## Module `tracktable.info.timezones`

### `tracktable.info.timezones` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `find_containing_timezone(longitude, latitude)` | **longitude** (*float*): Longitude of location to find timezone<br>**latitude** (*float*): Latitude of location to find timezone | Timezone or None if no timezone is found. | Returns a timezone that contains the given long-lat. |
| `load_timezone_shapefile()` | *(none)* | No return value. | Load in the timezone shapefile and extract the timezone boundaries. |
| `local_time_for_position(position)` | **position** (*Point*): Point containing longitude and latitude values | Positions timezone or timestamp if no timezone is found. | For a given . |
| `print_file()` | *(none)* | No return value. | Print the filename name. |
| `retrieve_file()` | *(none)* | ``__file__``. | Return the given input file. |

## Module `tracktable.lib._cartesian2d`


### `tracktable.lib._cartesian2d.BasePointCartesian2D` (extends `instance`)

2D and 3D Cartiesian base points are N-dimensional points in Cartesian space Terrestrial base points are 2-dimensional points on a sphere. Object can be serialized for a given type/property map. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point v…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.BasePointReaderCartesian2D` (extends `instance`)

Class for reading base points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - Return…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.BasePointWriterCartesian2D` (extends `instance`)

Write points of any type as delimited text This class writes a sequence of points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header (bool): Flag to write a …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.BoundingBoxCartesian2D` (extends `instance`)

Axis-aligned bounding box This class is a thin wrapper around boost::geometry::model::box that holds two points representing opposite corners. Constructors: * __init__ - Create new base point box * __init__ - Create new trajectory point box * __init__ - Create new box from min and max corner object…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryCartesian2D` (extends `instance`)

This class is the heart of most of what Tracktable does.  It implements an ordered sequence of TrajectoryPoint objects, each of which has an ID, coordinates and a timestamp.  Those compose a trajectory. Object can be serialized for given type/property map. Attributes: properties (dict): Property va…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `append(...)` | *(none)* |  |  |
| `clone(...)` | *(none)* |  |  |
| `extend(...)` | *(none)* |  |  |
| `from_position_list(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `insert(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryPointCartesian2D` (extends `instance`)

This class will add trajectory properties (a timestamp, an object ID and storage for named properties) to any point class. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point values * __setitem__: Set the point values * __len__: Get point dimension…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryPointReaderCartesian2D` (extends `instance`)

Class for reading trajectory points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |
| `real_field_column(...)` | *(none)* |  |  |
| `set_real_field_column(...)` | *(none)* |  |  |
| `set_string_field_column(...)` | *(none)* |  |  |
| `set_time_field_column(...)` | *(none)* |  |  |
| `string_field_column(...)` | *(none)* |  |  |
| `time_field_column(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryPointWriterCartesian2D` (extends `instance`)

Write trajectories points of any type as delimited text This class writes a sequence of trajectory points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryReaderCartesian2D` (extends `instance`)

Class for reading trajectories from files. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character ('#' by default) - Tokenize each line using specified delimiters (whitespace by default) - Create a trajectory (user-spe…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian2d.TrajectoryWriterCartesian2D` (extends `instance`)

Write trajectories of any type as delimited text This class writes subclasses of tracktable::Trajectory (including the domain classes) to a stream as delimited text.  It will write one trajectory per line.  The resulting file will contain enough header information to reconstruct the trajectory exac…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

## Module `tracktable.lib._cartesian3d`


### `tracktable.lib._cartesian3d.BasePointCartesian3D` (extends `instance`)

2D and 3D Cartiesian base points are N-dimensional points in Cartesian space Terrestrial base points are 2-dimensional points on a sphere. Object can be serialized for a given type/property map. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point v…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.BasePointReaderCartesian3D` (extends `instance`)

Class for reading base points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - Return…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.BasePointWriterCartesian3D` (extends `instance`)

Write points of any type as delimited text This class writes a sequence of points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header (bool): Flag to write a …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.BoundingBoxCartesian3D` (extends `instance`)

Axis-aligned bounding box This class is a thin wrapper around boost::geometry::model::box that holds two points representing opposite corners. Constructors: * __init__ - Create new base point box * __init__ - Create new trajectory point box * __init__ - Create new box from min and max corner object…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryCartesian3D` (extends `instance`)

This class is the heart of most of what Tracktable does.  It implements an ordered sequence of TrajectoryPoint objects, each of which has an ID, coordinates and a timestamp.  Those compose a trajectory. Object can be serialized for given type/property map. Attributes: properties (dict): Property va…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `append(...)` | *(none)* |  |  |
| `clone(...)` | *(none)* |  |  |
| `extend(...)` | *(none)* |  |  |
| `from_position_list(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `insert(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryPointCartesian3D` (extends `instance`)

This class will add trajectory properties (a timestamp, an object ID and storage for named properties) to any point class. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point values * __setitem__: Set the point values * __len__: Get point dimension…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryPointReaderCartesian3D` (extends `instance`)

Class for reading trajectory points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |
| `real_field_column(...)` | *(none)* |  |  |
| `set_real_field_column(...)` | *(none)* |  |  |
| `set_string_field_column(...)` | *(none)* |  |  |
| `set_time_field_column(...)` | *(none)* |  |  |
| `string_field_column(...)` | *(none)* |  |  |
| `time_field_column(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryPointWriterCartesian3D` (extends `instance`)

Write trajectories points of any type as delimited text This class writes a sequence of trajectory points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryReaderCartesian3D` (extends `instance`)

Class for reading trajectories from files. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character ('#' by default) - Tokenize each line using specified delimiters (whitespace by default) - Create a trajectory (user-spe…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._cartesian3d.TrajectoryWriterCartesian3D` (extends `instance`)

Write trajectories of any type as delimited text This class writes subclasses of tracktable::Trajectory (including the domain classes) to a stream as delimited text.  It will write one trajectory per line.  The resulting file will contain enough header information to reconstruct the trajectory exac…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

## Module `tracktable.lib._feature_vector_points`


### `tracktable.lib._feature_vector_points.FeatureVector1` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector1 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<1ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector10` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector10 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<10ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector11` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector11 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<11ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector12` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector12 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<12ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector13` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector13 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<13ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector14` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector14 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<14ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector15` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector15 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<15ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector16` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector16 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<16ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector17` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector17 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<17ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector18` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector18 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<18ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector19` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector19 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<19ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector2` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector2 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<2ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector20` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector20 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<20ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector21` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector21 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<21ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector22` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector22 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<22ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector23` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector23 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<23ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector24` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector24 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<24ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector25` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector25 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<25ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector26` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector26 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<26ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector27` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector27 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<27ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector28` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector28 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<28ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector29` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector29 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<29ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector3` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector3 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<3ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector30` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector30 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<30ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector4` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector4 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<4ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector5` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector5 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<5ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector6` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector6 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<6ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector7` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector7 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<7ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector8` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector8 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<8ul> zero() |

### `tracktable.lib._feature_vector_points.FeatureVector9` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1, (object)arg2) -> object : C… |
| `zero(...)` | *(none)* |  | zero() -> FeatureVector9 : C++ signature : tracktable::domain::feature_vectors::FeatureVector<9ul> zero() |

## Module `tracktable.lib._rtree`


### `tracktable.lib._rtree.rtree_1` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_1)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_1)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_1)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<1ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_1)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<1ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_10` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_10)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_10)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_10)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<10ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_10)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<10ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_11` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_11)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_11)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_11)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<11ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_11)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<11ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_12` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_12)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_12)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_12)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<12ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_12)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<12ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_13` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_13)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_13)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_13)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<13ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_13)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<13ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_14` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_14)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_14)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_14)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<14ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_14)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<14ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_15` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_15)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_15)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_15)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<15ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_15)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<15ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_16` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_16)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_16)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_16)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<16ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_16)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<16ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_17` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_17)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_17)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_17)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<17ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_17)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<17ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_18` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_18)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_18)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_18)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<18ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_18)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<18ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_19` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_19)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_19)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_19)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<19ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_19)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<19ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_2` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_2)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_2)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_2)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<2ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_2)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<2ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_20` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_20)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_20)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_20)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<20ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_20)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<20ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_21` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_21)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_21)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_21)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<21ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_21)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<21ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_22` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_22)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_22)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_22)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<22ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_22)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<22ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_23` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_23)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_23)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_23)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<23ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_23)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<23ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_24` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_24)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_24)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_24)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<24ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_24)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<24ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_25` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_25)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_25)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_25)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<25ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_25)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<25ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_26` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_26)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_26)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_26)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<26ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_26)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<26ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_27` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_27)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_27)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_27)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<27ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_27)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<27ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_28` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_28)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_28)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_28)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<28ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_28)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<28ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_29` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_29)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_29)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_29)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<29ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_29)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<29ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_3` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_3)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_3)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_3)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<3ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_3)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<3ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_30` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_30)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_30)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featu… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_30)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<30ul> > {lvalue},boost::python::api::obje… |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_30)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<30ul> > {lvalue},boost::python::api::ob… |

### `tracktable.lib._rtree.rtree_4` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_4)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_4)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_4)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<4ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_4)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<4ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_5` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_5)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_5)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_5)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<5ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_5)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<5ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_6` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_6)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_6)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_6)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<6ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_6)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<6ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_7` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_7)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_7)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_7)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<7ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_7)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<7ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_8` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_8)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_8)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_8)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<8ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_8)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<8ul> > {lvalue},boost::python::api::obje… |

### `tracktable.lib._rtree.rtree_9` (extends `instance`)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  | __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) __init__( (object)arg1) -> None : C++ signature : void __init__(_object*) |
| `find_nearest_neighbors(...)` | *(none)* |  | find_nearest_neighbors( (rtree_9)arg1, (object)arg2, (int)arg3) -> object : C++ signature : boost::python::api::object find_nearest_neighbors(RTreePythonWrapper<tracktable::domain::feature_vectors::F… |
| `find_points_in_box(...)` | *(none)* |  | find_points_in_box( (rtree_9)arg1, (object)arg2, (object)arg3) -> object : C++ signature : boost::python::api::object find_points_in_box(RTreePythonWrapper<tracktable::domain::feature_vectors::Featur… |
| `insert_point(...)` | *(none)* |  | insert_point( (rtree_9)arg1, (object)arg2) -> None : C++ signature : void insert_point(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<9ul> > {lvalue},boost::python::api::object) |
| `insert_points(...)` | *(none)* |  | insert_points( (rtree_9)arg1, (object)arg2) -> None : C++ signature : void insert_points(RTreePythonWrapper<tracktable::domain::feature_vectors::FeatureVector<9ul> > {lvalue},boost::python::api::obje… |

## Module `tracktable.lib._terrestrial`


### `tracktable.lib._terrestrial.BasePointReaderTerrestrial` (extends `instance`)

Class for reading base points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - Return…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.BasePointTerrestrial` (extends `instance`)

2D and 3D Cartiesian base points are N-dimensional points in Cartesian space Terrestrial base points are 2-dimensional points on a sphere. Object can be serialized for a given type/property map. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point v…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.BasePointWriterTerrestrial` (extends `instance`)

Write points of any type as delimited text This class writes a sequence of points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header (bool): Flag to write a …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.BoundingBoxTerrestrial` (extends `instance`)

Axis-aligned bounding box This class is a thin wrapper around boost::geometry::model::box that holds two points representing opposite corners. Constructors: * __init__ - Create new base point box * __init__ - Create new trajectory point box * __init__ - Create new box from min and max corner object…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryPointReaderTerrestrial` (extends `instance`)

Class for reading trajectory points from a file. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character - Tokenize each line using specified delimiters - Create a point (user-specified type) from each tokenized line - …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `clear_coordinate_assignments(...)` | *(none)* |  |  |
| `has_coordinate_column(...)` | *(none)* |  |  |
| `real_field_column(...)` | *(none)* |  |  |
| `set_real_field_column(...)` | *(none)* |  |  |
| `set_string_field_column(...)` | *(none)* |  |  |
| `set_time_field_column(...)` | *(none)* |  |  |
| `string_field_column(...)` | *(none)* |  |  |
| `time_field_column(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryPointTerrestrial` (extends `instance`)

This class will add trajectory properties (a timestamp, an object ID and storage for named properties) to any point class. Accesors and operators are wrapped under: * __init__: Create new point * __getitem__: Access the point values * __setitem__: Set the point values * __len__: Get point dimension…

| Method | Input | Output | Description |
|---|---|---|---|
| `ECEF(...)` | *(none)* |  |  |
| `ECEF_from_feet(...)` | *(none)* |  |  |
| `ECEF_from_meters(...)` | *(none)* |  |  |
| `__init__(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |
| `zero(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryPointWriterTerrestrial` (extends `instance`)

Write trajectories points of any type as delimited text This class writes a sequence of trajectory points to a file in delimited text format. You can control the destination, the delimiter, the record separator (usually newline) and whether or not a header line is written. Attributes: write_header …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryReaderTerrestrial` (extends `instance`)

Class for reading trajectories from files. This reader wraps the following pipeline: - Read lines from a text file - Skip any lines that begin with a designated comment character ('#' by default) - Tokenize each line using specified delimiters (whitespace by default) - Create a trajectory (user-spe…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryTerrestrial` (extends `instance`)

This class is the heart of most of what Tracktable does.  It implements an ordered sequence of TrajectoryPoint objects, each of which has an ID, coordinates and a timestamp.  Those compose a trajectory. Object can be serialized for given type/property map. Attributes: properties (dict): Property va…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `append(...)` | *(none)* |  |  |
| `clone(...)` | *(none)* |  |  |
| `extend(...)` | *(none)* |  |  |
| `from_position_list(...)` | *(none)* |  |  |
| `has_property(...)` | *(none)* |  |  |
| `insert(...)` | *(none)* |  |  |
| `property(...)` | *(none)* |  |  |
| `set_property(...)` | *(none)* |  |  |

### `tracktable.lib._terrestrial.TrajectoryWriterTerrestrial` (extends `instance`)

Write trajectories of any type as delimited text This class writes subclasses of tracktable::Trajectory (including the domain classes) to a stream as delimited text.  It will write one trajectory per line.  The resulting file will contain enough header information to reconstruct the trajectory exac…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(...)` | *(none)* |  |  |
| `write(...)` | *(none)* |  |  |

## Module `tracktable.rw.load`

### `tracktable.rw.load` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `load_trajectories(infile, comment_character='#', domain='terrestrial', field_delimiter=',', object_id_column=0, timestamp_column=1, longitude_column=2, latitude_column=3, x_column=2, y_column=3, z_column=4, real_fields={}, string_fields={}, time_fields={}, separation_distance=None, separation_time=30, minimum_length=2, return_trajectory_points=False, return_list=True)` | **infile** (*file-like object*): File path for trajectory data Keyword arguments:<br>**comment_character** (*character*): Any row where this is the first non-whitespace character will be ignored. (default: '#')<br>**delimiter** (*character*): What character separates columns? (default: ',')<br>**domain** (*str*): Which point domain will the points belong to? (default: 'terrestrial')<br>**object_id_column** (*int*): Which column contains the object ID (default: 0)<br>**timestamp_column** (*int*): Which column contains the timestamp (default: 1)<br>**longitude_column** (*int*): Which column contains the longitude for each point? (default: 2, assumes terrestrial domain)<br>**latitude_column** (*int*): Which column contains the latitude for each point? (default: 3, assumes terrestrial domain)<br>**x_column** (*int*): Which column contains the X coordinate for each point? (default: 2, assumes cartesian2d or cartesian3d)<br>**y_column** (*int*): Which column contains the Y coordinate for each point? (default: 3, assumes cartesian2d or cartesian3d)<br>**z_column** (*int*): Which column contains the X coordinate for each point? (default: 4, assumes cartesian3d)<br>**string_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a string. The keys in this dictionary are column numbers. Their corresponding values are the name…<br>**real_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a real number. The keys in this dictionary are column numbers. Their corresponding values are the…<br>**time_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a timestamp. The keys in this dictionary are column numbers. Their corresponding values are the n…<br>**separation_distance** (*int*): Distance in KM between points signifying the need to generate a new trajectory. (default: 10)<br>**separation_time** (*int*): Time in minutes between seperated points signifying the need to generate a new trajectory. (20)<br>**return_trajectory_points** (*boolean*): When loading a .csv or .tsv file return the points in the file and don't generate trajectories. When loading a .traj return a list of lists of the points that …<br>**return_list** (*boolean*): When returning the reader or assembler object have the loader automatically pull all of the yielded trajectories into a list for further processing. (default: … | List of trajectory points or trajectories depending on input file and params. Raises: IOError: Unsupported filetype ValueError: Unsupported domain or comment c… | Load trajectories or trajectory points from .csv, .tsv and .traj files |

## Module `tracktable.rw.point`

### `tracktable.rw.point` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `base_point_reader(infile, comment_character='#', domain='terrestrial', delimiter=',', object_id_column=0, timestamp_column=1, longitude_column=2, latitude_column=3, x_column=2, y_column=3, z_column=4, string_fields={}, real_fields={}, time_fields={})` | **infile** (*file-like object*): Source for trajectory point data Keyword arguments:<br>**comment_character** (*character*): Any row where this is the first non-whitespace character will be ignored. (default '#')<br>**delimiter** (*character*): What character separates columns? (default ',')<br>**domain** (*str*): Which point domain will the points belong to? (default 'terrestrial')<br>**longitude_column** (*int*): Which column contains the longitude for each point? (default 2, assumes terrestrial domain)<br>**latitude_column** (*int*): Which column contains the latitude for each point? (default 3, assumes terrestrial domain)<br>**x_column** (*int*): Which column contains the X coordinate for each point? (default 2, assumes cartesian2d or cartesian3d)<br>**y_column** (*int*): Which column contains the Y coordinate for each point? (default 3, assumes cartesian2d or cartesian3d)<br>**z_column** (*int*): Which column contains the X coordinate for each point? (default 4, assumes cartesian3d) | Base point reader from the appropriate domain with all fields configured according to arguments. Iterate over the reader object to retrieve the points. | Instantiate and configure an undecoated point reader. Tracktable point readers live in the domain modules: `tracktable.domain.<domain_name>.PointReader` where `domain_name` is one of `terrestrial`, `… |
| `trajectory_point_reader(infile, comment_character='#', domain='terrestrial', delimiter=',', object_id_column=0, timestamp_column=1, longitude_column=2, latitude_column=3, x_column=2, y_column=3, z_column=4, string_fields={}, real_fields={}, time_fields={})` | **infile** (*file-like object*): Source for trajectory point data Keyword arguments:<br>**comment_character** (*character*): Any row where this is the first non-whitespace character will be ignored. (default '#')<br>**delimiter** (*character*): What character separates columns? (default ',')<br>**domain** (*str*): Which point domain will the points belong to? (default 'terrestrial')<br>**object_id_column** (*int*): Which column contains the object ID (default 0)<br>**timestamp_column** (*int*): Which column contains the timestamp (default 1)<br>**longitude_column** (*int*): Which column contains the longitude for each point? (default 2, assumes terrestrial domain)<br>**latitude_column** (*int*): Which column contains the latitude for each point? (default 3, assumes terrestrial domain)<br>**x_column** (*int*): Which column contains the X coordinate for each point? (default 2, assumes cartesian2d or cartesian3d)<br>**y_column** (*int*): Which column contains the Y coordinate for each point? (default 3, assumes cartesian2d or cartesian3d)<br>**z_column** (*int*): Which column contains the X coordinate for each point? (default 4, assumes cartesian3d)<br>**string_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a string. The keys in this dictionary are column numbers. Their corresponding values are the name…<br>**real_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a real number. The keys in this dictionary are column numbers. Their corresponding values are the…<br>**time_fields** (*dict, int -> string*): Columns in the input that should be attached to each point as a timestamp. The keys in this dictionary are column numbers. Their corresponding values are the n… | Trajectory point reader from the appropriate domain with all fields configured according to arguments. Iterate over the reader object to retrieve the points. | Instantiate and configure a trajectory point reader. Tracktable point readers live in the domain modules: `tracktable.domain.<domain_name>.TrajectoryPointReader` where `domain_name` is one of `terres… |

## Module `tracktable.rw.read_write_dictionary`

### `tracktable.rw.read_write_dictionary` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `dictionary_from_trajectory(trajectory)` | **trajectory** (*Trajectory*): the trajectory to convert into a dictonary representation | Dictionary constructed from the trajectory | Constructes dictionary from the given trajectory |
| `trajectory_from_dictionary(dictionary)` | **dictionary** (*dict*): the dictionary to convert into a trajectory | Trajectory constructed from the dictionary | Constructes a trajectory from the given dictionary. |

## Module `tracktable.rw.read_write_json`

### `tracktable.rw.read_write_json` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `json_file_from_trajectory(trajectory, json_filename)` | **json_filename** (*File*): the json file to convert into a trajectory representation<br>**trajectory** (*Trajectory*): the trajectory to convert into a json representation | Returns a trajectory constructed from the given json file | Constructes a json file from the given trajectory |
| `json_from_trajectory(trajectory)` | **trajectory** (*Trajectory*): the trajectory to convert into a json representation | Returns a json string constructed from the given trajectory | Constructes a json string from the given trajectory |
| `json_loads_byteified(json_text)` | **json_text** (*json*): the json to convert into a json string | Returns a byteified json string constructed from the given json text | Constructes a byteified json string from the given json text. Leveraged from: https://stackoverflow.com/questions/956867/how-to-get-string-objects-instead-of-unicode-from-json |
| `trajectory_from_json(json_string)` | **json_string** (*json*): the json to convert into a trajectory | Returns a trajectory constructed from the given json string | Constructes a trajectory from the given json string. |
| `trajectory_from_json_file(json_filename)` | **json_filename** (*File*): the json file to convert into a trajectory representation | Returns a trajectory constructed from the given json file | Constructes a trajectory from the given json file |

---
*Coverage: 199 functions, 110 classes, 374 methods documented.*
