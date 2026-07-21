# MovingPandas: API Coverage

Auto-generated from the installed package (`movingpandas==0.22.4`, see `requirements.txt`) via introspection (function signatures + parsed docstrings). Only public, library-defined functions/classes are listed (inherited pandas/GeoDataFrame/etc. methods are excluded unless overridden). `movingpandas.trajectory_smoother` was excluded — it requires the optional `stonesoup` dependency, not installed here. `movingpandas.tests` was excluded (needs `pytest`, dev-only).

## Conventions

Everything is built around `movingpandas.Trajectory` (one moving object, wraps a `GeoDataFrame`/`DataFrame` with a timestamp index and point geometry — constructed via `x`/`y`/`t` column names or an existing geometry column) and `movingpandas.TrajectoryCollection` (many trajectories, grouped by a trajectory-id column). Most `Trajectory` methods either return a derived value/GeoSeries (`get_length()`, `get_duration()`, `distance()`, ...) or mutate/add a column in place (`add_speed()`, `add_direction()`, ...). The `trajectory_splitter`, `trajectory_generalizer`, and `trajectory_cleaner` submodules provide strategy classes (`TrajectorySplitter.split(traj) -> TrajectoryCollection`, `TrajectoryGeneralizer.generalize(traj) -> Trajectory`, etc.) rather than standalone functions — construct one, call it on a `Trajectory`/`TrajectoryCollection`.

Regenerate with (from this directory):
```bash
.venv/bin/python ../scripts/gen_api_doc.py movingpandas API_COVERAGE.md "MovingPandas"
```


## Module `movingpandas`

### `movingpandas` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `gdf_to_mf_json(gdf: geopandas.geodataframe.GeoDataFrame, traj_id_column: str, datetime_column: str, temporal_columns: list = None, temporal_columns_static_fields: Dict[str, Dict] = None, interpolation: str = None, crs=None, trs=None, datetime_encoder: Callable = None, datetime_to_str: bool = False) -> dict` | **gdf** (*GeoDataFrame*): The input GeoDataFrame to convert.<br>**traj_id_column** (*str*): The name of the column in the GeoDataFrame that represents the trajectory identifier.<br>**datetime_column** (*str*): The name of the column in the GeoDataFrame that represents the datetime information.<br>**temporal_columns** (*list, optional*): A list of column names in the GeoDataFrame that represent additional temporal properties. Defaults to None.<br>**temporal_columns_static_fields** (*Dict[str, Dict], optional*): A dictionary mapping column names to static fields associated with the corresponding temporal property. Defaults to None.<br>**interpolation** (*str, optional*): The interpolation method used for the temporal geometry. Defaults to None.<br>**crs** (*optional*): Coordinate reference system for the MF-JSON. Defaults to None.<br>**trs** (*optional*): Temporal reference system for the MF-JSON. Defaults to None.<br>**datetime_encoder** (*Callable[[any], str|int], optional*): A function that encodes the datetime values in the GeoDataFrame to a string ( IETF RFC 3339 ) or integer ( Timestamp, milliseconds ). Defaults to None. | *dict*: The MF-JSON representation of the GeoDataFrame as a dictionary. | Converts a GeoDataFrame to a dictionary compatible with the Moving Features JSON (MF-JSON) specification. |
| `read_mf_dict(data: dict, traj_id=0, traj_id_property=None)` | data, traj_id, traj_id_property |  | Reads OGC Moving Features Encoding Extension JSON files from a dictionary. MovingFeatures files are turned into Trajectory objects. MovingFeatureCollection files are turned into TrajectoryCollection … |
| `read_mf_json(json_file_path, traj_id_property=None, traj_id=0)` | **json_file_path** (*str*): Path to the JSON file<br>**traj_id_property** (*str*): Name of the MovingFeature JSON property to be used as trajectory ID<br>**traj_id** (*any*): Trajectory ID value to be used if no traj_id_property is supplied | Trajectory or TrajectoryCollection | Reads OGC Moving Features Encoding Extension JSON files. MovingFeatures files are turned into Trajectory objects. MovingFeatureCollection files are turned into TrajectoryCollection objects. More info… |
| `show_versions()` | *(none)* |  | Print system information and installed module versions. |

## Module `movingpandas.geometry_utils`

### `movingpandas.geometry_utils` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `angular_difference(degrees1, degrees2)` | degrees1, degrees2 |  | Calculates the smaller angle between the provided bearings / headings. |
| `azimuth(point1, point2)` | point1, point2 |  | Calculates euclidean bearing of line between two points. |
| `calculate_initial_compass_bearing(point1, point2)` | point1, point2 |  | Calculate the bearing between two points. The formulae used is the following: θ = atan2(sin(Δlong).cos(lat2), cos(lat1).sin(lat2) − sin(lat1).cos(lat2).cos(Δlong)) :Parameters: - `point1: shapely Poi… |
| `deprecated(func)` | func |  | This is a decorator which can be used to mark functions as deprecated. It will result in a warning being emitted when the function is used. |
| `measure_distance(point1, point2, geodesic=False, conversion=None)` | point1, point2, geodesic, conversion |  | Convenience function that returns either euclidean or geodesic distance between two points |
| `measure_distance_euclidean(point1, point2)` | point1, point2 |  | Return euclidean distance between two shapely Points as float. |
| `measure_distance_geodesic(point1, point2)` | **point1** (*shapely.geometry.Point*): point object containing latitude / longitude defining a starting location<br>**point2** (*shapely.geometry.Point*): object containing latitude / longitude defining a termination location | *dist*: float geodesic distance (on a WGS84 ellipsoid) in meters | This function calculates the geodesic distance between two points as a float of (SI) unit meters. |
| `measure_distance_line(linestring, other, conversion)` | linestring, other, conversion |  | Returns the euclidean distance between a linestring and other geometry |
| `measure_distance_spherical(point1, point2)` | point1, point2 |  | Return spherical distance between two shapely Points as a float. |
| `measure_length(geoseries, spherical=False, conversion=None)` | geoseries, spherical, conversion |  | Returns the total distance between the points of the geoseries |
| `mrr_diagonal(geom, spherical=False)` | geom, spherical |  | Calculate the length of the diagonal of the minimum rotated rectangle of the input geometry. |
| `point_gdf_to_linestring(df, geom_col_name)` | df, geom_col_name |  | Convert GeoDataFrame of Points to shapely LineString |

## Module `movingpandas.overlay`

### `movingpandas.overlay` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `clip(traj, polygon, pointbased=False)` | traj, polygon, pointbased |  | Returns a list of trajectory segments clipped by the given feature. |
| `create_entry_and_exit_points(traj, range)` | traj, range |  | Returns a dataframe with inserted entry and exit points according to the provided SpatioTemporalRange. |
| `intersection(traj, feature, pointbased=False)` | traj, feature, pointbased |  | Returns a list of trajectory segments that intersect the given feature. Resulting trajectories include the intersecting feature's attributes. |
| `intersects(traj, polygon)` | traj, polygon |  |  |
| `is_equal(t1, t2)` | t1, t2 |  | Similar timestamps are considered equal to avoid numerical issues. |

## Module `movingpandas.point_clusterer`


### `movingpandas.point_clusterer.PointClusterer`

Clusters points using a grid-based approach. Cluster seeds are a regular point grid. References ---------- * Andrienko, N., & Andrienko, G. (2011). Spatial generalization and aggregation of massive movement data. IEEE Transactions on visualization and computer graphics, 17(2), 205-219.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, points, max_distance, is_latlon)` | points, max_distance, is_latlon |  | Initialize self.  See help(type(self)) for accurate signature. |
| `get_clusters(self)` | *(none)* |  |  |

## Module `movingpandas.spatiotemporal_utils`

### `movingpandas.spatiotemporal_utils` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `get_speed(tpt0, tpt1, is_latlon, conversion)` | tpt0, tpt1, is_latlon, conversion |  |  |
| `get_speed2(pt0, pt1, delta_t, is_latlon, conversion)` | pt0, pt1, delta_t, is_latlon, conversion |  |  |

### `movingpandas.spatiotemporal_utils.STRange`

Spatiotemporal range

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, pt_0, pt_n, t_0, t_n)` | pt_0, pt_n, t_0, t_n |  | Initialize self.  See help(type(self)) for accurate signature. |

### `movingpandas.spatiotemporal_utils.TPoint`

Temporal point

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, t, pt) -> None` | t, pt |  | Initialize self.  See help(type(self)) for accurate signature. |

### `movingpandas.spatiotemporal_utils.TRange`

Temporal range

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, t_0, t_n)` | t_0, t_n |  | Initialize self.  See help(type(self)) for accurate signature. |

### `movingpandas.spatiotemporal_utils.TRangeWithTrajId`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, t_0, t_n, traj_id)` | t_0, t_n, traj_id |  | Initialize self.  See help(type(self)) for accurate signature. |

## Module `movingpandas.trajectory`

### `movingpandas.trajectory` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `get_conversion(units, crs_units)` | units, crs_units |  | Looks up unit conversions in the unit dictionaries If distance specified, lookup distance and crs conversions and check time If time specified, lookup time conversion and check if time2 specified If … |
| `to_unixtime(t)` | t |  | Return float of total seconds since Unix time. |

### `movingpandas.trajectory.TimeZoneWarning` (extends `UserWarning, ValueError`)

Base class for warnings generated by user code.


### `movingpandas.trajectory.Trajectory`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, df, traj_id, traj_id_col=None, obj_id=None, t=None, x=None, y=None, crs='epsg:4326', parent=None)` | **df** (*GeoDataFrame or DataFrame*): GeoDataFrame with point geometry column and timestamp index<br>**traj_id** (*any*): Trajectory ID<br>**obj_id** (*any*): Moving object ID<br>**t** (*string*): Name of the DataFrame column containing the timestamp<br>**x** (*string*): Name of the DataFrame column containing the x coordinate<br>**y** (*string*): Name of the DataFrame column containing the y coordinate<br>**crs** (*string*): CRS of the x/y coordinates<br>**parent** (*Trajectory*): Parent trajectory Examples -------- Creating a trajectory from scratch: >>> import pandas as pd >>> import geopandas as gpd >>> import movingpandas as mpd >>> … |  | Create Trajectory from GeoDataFrame or DataFrame. |
| `add_acceleration(self, overwrite=False, name='acceleration', units=UNITS(distance=None, time=None, time2=None, crs=None))` | **overwrite** (*bool*): Whether to overwrite existing speed values (default: False)<br>**name** (*str*): Name of the acceleration column (default: "acceleration")<br>**units** (*tuple(str)*): Units in which to calculate acceleration distance : str Abbreviation for the distance unit (default: CRS units, or metres if geographic) time : str Abbreviatio… |  | Add acceleration column and values to the trajectory's DataFrame. Acceleration values are computed between the current point and the previous: If no units have been declared: - For geographic project… |
| `add_angular_difference(self, overwrite=False, name='angular_difference')` | overwrite, name |  | Add angular difference to the trajectory's DataFrame. Angular difference is calculated as the absolute smaller angle between direction for points along the trajectory. Values are [0, 180.0] |
| `add_direction(self, overwrite=False, name='direction')` | **overwrite** (*bool*): Whether to overwrite existing direction values (default: False)<br>**name** (*str*): Name of the direction column (default: "direction") |  | Add direction column and values to the trajectory's DataFrame. The direction is calculated between consecutive locations. Direction values are in degrees, starting North turning clockwise. Values are… |
| `add_distance(self, overwrite=False, name='distance', units=None)` | **overwrite** (*bool*): Whether to overwrite existing distance values (default: False)<br>**name** (*str*): Name of the distance column (default: "distance")<br>**units** (*str*): Units in which to calculate distance values (default: CRS units) For more info, check the list of supported units at https://movingpandas.org/units Examples --… |  | Add distance column and values to the trajectory's DataFrame. Distance values are computed between the current point and the previous: If no units have been declared: - For geographic projections (e.… |
| `add_speed(self, overwrite=False, name='speed', units=UNITS(distance=None, time=None, time2=None, crs=None))` | **overwrite** (*bool*): Whether to overwrite existing speed values (default: False)<br>**name** (*str*): Name of the speed column (default: "speed")<br>**units** (*tuple(str)*): Units in which to calculate speed distance : str Abbreviation for the distance unit (default: CRS units, or metres if geographic) time : str Abbreviation for t… |  | Add speed column and values to the trajectory's DataFrame. Speed values are computed between the current point and the previous: If no units have been declared: - For geographic projections, in meter… |
| `add_timedelta(self, overwrite=False, name='timedelta')` | **overwrite** (*bool*): Whether to overwrite existing timedelta values (default: False)<br>**name** (*str*): Name of the timedelta column (default: "timedelta") |  | Add timedelta column and values to the trajectory's DataFrame. Timedelta is calculated as the time difference between the current and the previous row. Values are instances of datetime.timedelta. |
| `add_traj_id(self, overwrite=False)` | **overwrite** (*bool*): Whether to overwrite existing trajectory id values (default: False) |  | Add trajectory id column and values to the trajectory's DataFrame. |
| `apply_offset_minutes(self, column, offset)` | **column** (*str*): Name of the column to shift<br>**offset** (*int*): Number of minutes to shift by, can be positive or negative |  | Shift column by the specified offset in minutes. |
| `apply_offset_seconds(self, column, offset)` | **column** (*str*): Name of the column to shift<br>**offset** (*int*): Number of seconds to shift by, can be positive or negative |  | Shift column by the specified offset in seconds. |
| `clip(self, polygon, point_based=False)` | **polygon** (*shapely Polygon*): Polygon to clip with<br>**point_based** (*bool*): Clipping method | *TrajectoryCollection*: Clipped trajectory segments | Return trajectory segments clipped by the given polygon. By default, the trajectory's line representation is clipped by the polygon. If pointbased=True, the trajectory's point representation is used … |
| `copy(self)` | *(none)* | Trajectory | Return a copy of the trajectory. |
| `distance(self, other, units=UNITS(distance=None, time=None, time2=None, crs=None))` | **other** (*shapely.geometry or Trajectory*): Other geometric object or trajectory<br>**units** (*str*): Units in which to calculate distance values (default: CRS units) For more info, check the list of supported units at https://movingpandas.org/units | *float*: Distance | Return the minimum distance to the other geometric object (based on shapely https://shapely.readthedocs.io/en/stable/manual.html#object.distance). If units have been declared: - For geographic projec… |
| `drop(self, **kwargs)` | kwargs |  | Drop columns or rows from the trajectory DataFrame Examples -------- >>> trajectory.drop(columns=['abc','def']) |
| `explore(self, *args, **kwargs)` | **args**: These parameters will be passed to GeoPandas explore<br>**kwargs**: These parameters will be passed to GeoPandas explore | *m*: folium.folium.Map folium Map instance Examples -------- Plot speed along trajectory (with legend and specified figure size): >>> trajectory.explore(column='spe… | Generate a plot using GeoPandas explore (folium/leaflet.js) https://geopandas.org/en/stable/docs/reference/api/geopandas.GeoDataFrame.explore.html |
| `get_angular_difference_col(self)` | *(none)* | string | Return name of the angular difference column |
| `get_bbox(self)` | *(none)* | *tuple*: Bounding box values (minx, miny, maxx, maxy) | Return the trajectory's bounding box. |
| `get_column_names(self)` | *(none)* | list | Return the list of column names |
| `get_crs(self)` | *(none)* |  | Return the CRS of the trajectory |
| `get_direction(self)` | *(none)* | *float*: Direction of the trajectory in degrees | Return the direction of the trajectory. The direction is calculated between the trajectory's start and end location. Direction values are in degrees, starting North turning clockwise. |
| `get_direction_col(self)` | *(none)* | string | Return name of the direction column |
| `get_distance_col(self)` | *(none)* | string | Return name of the distance column |
| `get_duration(self)` | *(none)* | *datetime.timedelta*: Trajectory duration | Return the trajectory's duration from start to end. |
| `get_end_location(self)` | *(none)* | *shapely Point*: Trajectory end location | Return the trajectory's end location. |
| `get_end_time(self)` | *(none)* | *datetime.datetime*: Trajectory end time | Return the trajectory's end time. |
| `get_geom_col(self)` | *(none)* | string | Return name of the geometry column |
| `get_length(self, units=UNITS(distance=None, time=None, time2=None, crs=None))` | **units** (*tuple(str)*): Units in which to calculate length values (default: CRS units) For more info, check the list of supported units at https://movingpandas.org/units | *float*: Length of the trajectory | Return the length of the trajectory. Length is calculated using CRS units, except if the CRS is geographic (e.g. EPSG:4326 WGS84) then length is calculated in meters. If units have been declared: - F… |
| `get_linestring_between(self, t1, t2, method='interpolated')` | **t1** (*datetime.datetime*): Start time for the segment<br>**t2** (*datetime.datetime*): End time for the segment<br>**method** (*str*): Extraction method | *shapely LineString*: Extracted trajectory segment | Return LineString of segment between times t1 and t2. |
| `get_max(self, column)` | **column** (*string*): Name of the DataFrame column | *Sortable*: Maximum value | Return maximum value in the provided DataFrame column |
| `get_mcp(self)` | *(none)* | *mcp*: Shapely object The polygon or line (in case of only two points) of the Minimum Convex Polygon | Return the Minimum Convex Polygon of the trajectory data |
| `get_min(self, column)` | **column** (*string*): Name of the DataFrame column | *Sortable*: Minimum value | Return minimum value in the provided DataFrame column |
| `get_position_at(self, t, method='interpolated')` | **t** (*datetime.datetime*): Timestamp to extract a row for<br>**method** (*str*): Interpolation method | *shapely Point*: Position at time t Examples -------- If the trajectory contains a position at the given timestamp, it is returned: >>> traj.get_position_at(datetime(2018, 1, 1… | Compute and return position at time t. |
| `get_row_at(self, t, method='nearest')` | **t** (*datetime.datetime*): Timestamp to extract a row for<br>**method** (*str*): Interpolation method (Pandas get_loc method) | *Pandas series*: Row of the DataFrame at time t | Return row of the trajectory's DataFrame at time t. |
| `get_sampling_interval(self)` | *(none)* | *datetime.timedelta*: Sampling interval | Return the sampling interval of the trajectory. The sampling interval is computed as the median time difference between consecutive rows in the trajectory's DataFrame. |
| `get_segment_between(self, t1, t2)` | **t1** (*datetime.datetime*): Start time for the segment<br>**t2** (*datetime.datetime*): End time for the segment | *Trajectory*: Extracted trajectory segment | Return Trajectory segment between times t1 and t2. |
| `get_speed_col(self)` | *(none)* | string | Return name of the speed column |
| `get_start_location(self)` | *(none)* | *shapely Point*: Trajectory start location | Return the trajectory's start location. |
| `get_start_time(self)` | *(none)* | *datetime.datetime*: Trajectory start time | Return the trajectory's start time. |
| `get_timedelta_col(self)` | *(none)* | string | Return name of the timedelta column |
| `get_traj_id_col(self)` | *(none)* | string | Return name of the trajectory ID column |
| `hausdorff_distance(self, other, units=UNITS(distance=None, time=None, time2=None, crs=None))` | **other** (*shapely.geometry or Trajectory*): Other geometric object or trajectory<br>**units** (*str*): Units in which to calculate distance values (default: CRS units) For more info, check the list of supported units at https://movingpandas.org/units | *float*: Hausdorff distance | Return the Hausdorff distance to the other geometric object (based on shapely https://shapely.readthedocs.io/en/stable/manual.html#object.hausdorff_distance). The Hausdorff distance between two geome… |
| `hvplot(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter | *Holoviews plot*: Examples -------- Plot speed along trajectory (with legend and specified figure size): >>> trajectory.hvplot(c='speed', line_width=7.0, width=700, height=400, … | Generate an interactive plot using HoloViews. The following parameters are set by default: geo=True, tiles='OSM', marker_size=200, line_width=2.0 |
| `hvplot_pts(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter To customize the plots, check the list of supported colormaps: https://holoviews.org/user_guide/Colorm… |  | Generate an interactive plot of trajectory points. |
| `interpolate_position_at(self, t)` | **t** (*datetime.datetime*): Timestamp to interpolate at | *shapely Point*: Interpolated position along the trajectory at time t | Compute and return interpolated position at time t. |
| `intersection(self, feature, point_based=False)` | **feature** (*shapely Feature*): Feature to intersect with<br>**point_based** (*bool*): Clipping method | *TrajectoryCollection*: Segments intersecting with the feature | Return the trajectory segments that intersects the given polygon feature. Feature attributes are appended to the trajectory's DataFrame. By default, the trajectory's line representation is clipped by… |
| `intersects(self, polygon)` | **polygon** (*shapely.geometry.Polygon*): Polygon to test for intersections | bool | Return whether the trajectory intersects the given polygon. |
| `is_latlon(self)` | *(none)* |  | Return True if the trajectory CRS is geographic (e.g. EPSG:4326 WGS84) |
| `is_long_enough(self, min_length, units=UNITS(distance=None, time=None, time2=None, crs=None))` | **min_length** (*float*): The minimum length to check against<br>**units** (*tuple(str)*): Units to convert to if needed | bool | Return True as soon as the accumulated length exceeds min_length. Returns False if it doesn't exceed it after checking all segments. |
| `is_valid(self)` | *(none)* | bool | Return whether the trajectory meets minimum requirements. |
| `plot(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter | *Matplotlib plot*: Examples -------- Plot speed along trajectory (with legend and specified figure size): >>> trajectory.plot(column='speed', legend=True, figsize=(9,5)) | Generate a plot using GeoPandas default plotting (Matplotlib). |
| `populate_geometry_column(self)` | *(none)* |  |  |
| `requires_geometry(func)` | func |  |  |
| `size(self)` | *(none)* | *size*: int Number of rows | Returns number of rows in Trajectory.df |
| `to_crs(self, crs)` | **crs** (*pyproj.CRS*): Target coordinate reference system | *Trajectory*: Examples -------- Reproject a trajectory to EPSG:4088 >>> from pyproj import CRS >>> reprojected = trajectory.to_crs(CRS(4088)) | Return the trajectory reprojected to the target CRS |
| `to_line_gdf(self, columns=None)` | columns | GeoDataFrame | Return the trajectory's line segments as GeoDataFrame. |
| `to_linestring(self)` | *(none)* | shapely LineString | Return trajectory geometry as LineString. |
| `to_linestringm_wkt(self)` | *(none)* | *string*: WKT of trajectory as LineStringM | Return the WKT string of the trajectory LineStringM representation. |
| `to_mf_json(self, datetime_to_str=True, temporal_columns=None)` | datetime_to_str, temporal_columns | *dict*: The MF-JSON representation of the GeoDataFrame as a dictionary. | Converts a Trajectory to a dictionary compatible with the Moving Features JSON (MF-JSON) specification. Examples -------- >>> traj.to_mf_json() |
| `to_point_gdf(self, return_orig_tz=False)` | **return_orig_tz** (*bool*): If True, adds timezone info back to df | GeoDataFrame | Return the trajectory's points as GeoDataFrame. |
| `to_traj_gdf(self, wkt=False, agg=False)` | **wkt** (*bool*): If True, adds WKT column representing the trajectory geometry<br>**agg** (*dict*): Adds columns with aggregate values computed from trajectory dataframe columns according to specified aggregation mode, using pandas.DataFrame.agg(), and shortc… | GeoDataFrame | Return a GeoDataFrame with one row containing the trajectory as a single LineString. |

## Module `movingpandas.trajectory_aggregator`


### `movingpandas.trajectory_aggregator.PtsExtractor`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj, max_distance, min_distance, min_stop_duration, min_angle=45)` | traj, max_distance, min_distance, min_stop_duration, min_angle |  | Initialize self.  See help(type(self)) for accurate signature. |
| `add_point(self, j)` | j |  |  |
| `append_point(self, pt)` | pt |  |  |
| `compute_angle_between_vectors(self, i, j, k)` | i, j, k |  |  |
| `distance_greater_than(self, loc1, loc2, dist)` | loc1, loc2, dist |  |  |
| `find_significant_points(self)` | *(none)* |  |  |
| `get_pt(self, the_loc)` | the_loc |  |  |
| `is_significant_distance(self, i, j)` | i, j |  |  |
| `is_significant_stop(self, j, k)` | j, k |  |  |
| `is_significant_turn(self, i, j, k)` | i, j, k |  |  |
| `locate_points_beyond_min_distance(self, j)` | j |  |  |

### `movingpandas.trajectory_aggregator.TrajectoryCollectionAggregator`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj_collection, max_distance, min_distance, min_stop_duration, min_angle=45)` | **traj_collection** (*TrajectoryCollection*): TrajectoryCollection to be aggregated<br>**max_distance** (*float*): Maximum distance between significant points (distance is calculated in CRS units, except if the CRS is geographic, e.g. EPSG:4326 WGS84, then distance is calcu…<br>**min_distance** (*float*): Minimum distance between significant points<br>**min_stop_duration** (*datetime.timedelta*): Minimum duration required for stop detection<br>**min_angle** (*float*): Minimum angle for significant point extraction References ---------- * Andrienko, N., & Andrienko, G. (2011). Spatial generalization and aggregation of massive… |  | Aggregates trajectories by extracting significant points, clustering those points, and extracting flows between clusters. |
| `get_clusters_gdf(self)` | *(none)* | *GeoDataFrame*: Cluster centroids, incl. the number of clustered significant points (n). | Return the extracted cluster centroids |
| `get_flows_gdf(self)` | *(none)* | *GeoDataFrame*: Flow lines, incl. the number of trajectories summarized in the flow (weight) and the number of unique trajectory objects summarized in the flow (obj_weight). | Return the extracted flows |
| `get_significant_points_gdf(self)` | *(none)* | *GeoDataFrame*: Significant points | Return the extracted significant points |

## Module `movingpandas.trajectory_cleaner`


### `movingpandas.trajectory_cleaner.IqrCleaner` (extends `TrajectoryCleaner`)

Interquantile range (IQR) based outlier cleaner.


### `movingpandas.trajectory_cleaner.OutlierCleaner` (extends `TrajectoryCleaner`)

Speed-based outlier cleaner that cuts away spikes in the trajectory when the speed exceeds the provided speed threshold value


### `movingpandas.trajectory_cleaner.TrajectoryCleaner`

Cleaner base class

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj)` | **traj** (*Trajectory or TrajectoryCollection*) |  | Create TrajectoryCleaner |
| `clean(self, **kwargs)` | kwargs | *Trajectory/TrajectoryCollection*: Cleaned Trajectory or TrajectoryCollection | Clean the input Trajectory/TrajectoryCollection. |

## Module `movingpandas.trajectory_collection`


### `movingpandas.trajectory_collection.TrajectoryCollection`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, data, traj_id_col=None, obj_id_col=None, t=None, x=None, y=None, crs='epsg:4326', min_length=0, min_duration=None)` | **data** (*list[Trajectory] or GeoDataFrame or DataFrame*): List of Trajectory objects or a GeoDataFrame with trajectory IDs, point geometry column and timestamp index<br>**traj_id_col** (*string*): Name of the GeoDataFrame column containing trajectory IDs<br>**obj_id_col** (*string*): Name of the GeoDataFrame column containing moving object IDs<br>**t** (*string*): Name of the DataFrame column containing the timestamp<br>**x** (*string*): Name of the DataFrame column containing the x coordinate<br>**y** (*string*): Name of the DataFrame column containing the y coordinate<br>**crs** (*string*): CRS of the x/y coordinates<br>**min_length** (*numeric*): Desired minimum length of trajectories. Length is calculated using CRS units, except if the CRS is geographic (e.g. EPSG:4326 WGS84) then length is calculated …<br>**min_duration** (*timedelta*): Desired minimum duration of trajectories. (Shorter trajectories are discarded.) Examples -------- >>> import geopandas as read_file >>> import movingpandas as … |  | Create TrajectoryCollection from list of trajectories or GeoDataFrame |
| `add_acceleration(self, overwrite=False, name='acceleration', units=UNITS(distance=None, time=None, time2=None, crs=None), n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing acceleration values (default: False)<br>**name** (*str*): Name of the acceleration column (default: "acceleration")<br>**units** (*tuple(str)*): Units in which to calculate acceleration distance : str Abbreviation for the distance unit (default: CRS units, or metres if geographic) time : str Abbreviatio…<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. |  | Add acceleration column and values to the trajectories. Acceleration is calculated as CRS units per second squared, except if the CRS is geographic (e.g. EPSG:4326 WGS84) then acceleration is calcula… |
| `add_angular_difference(self, overwrite=False, name='angular_difference', n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing angular difference values (default: False)<br>**name** (*str*): Name of the angular_difference column (default: "angular_difference")<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. |  | Add angular difference to the trajectory's DataFrame. Angular difference is calculated as the absolute smaller angle between direction for points along the trajectory. Values are [0, 180.0] |
| `add_direction(self, overwrite=False, name='direction', n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing direction values (default: False)<br>**name** (*str*): Name of the direction column (default: "direction")<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. |  | Add direction column and values to the trajectories. The direction is calculated between consecutive locations. Direction values are in degrees, starting North turning clockwise. |
| `add_distance(self, overwrite=False, name='distance', units=None, n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing distance values (default: False)<br>**name** (*str*): Name of the distance column (default: "distance")<br>**units** (*str*): Units in which to calculate distance values (default: CRS units) For more info, check the list of supported units at https://movingpandas.org/units<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. |  | Add distance column and values to the trajectories. |
| `add_speed(self, overwrite=False, name='speed', units=UNITS(distance=None, time=None, time2=None, crs=None), n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing speed values (default: False)<br>**name** (*str*): Name of the speed column (default: speed)<br>**units** (*tuple(str)*): Units in which to calculate speed distance : str Abbreviation for the distance unit (default: CRS units, or metres if geographic) time : str Abbreviation for t…<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. Raises ------ ValueError If both `n_processes` and the deprecated `n… |  | Add speed column and values to the trajectories. Speed is calculated as CRS units per second, except if the CRS is geographic (e.g. EPSG:4326 WGS84) then speed is calculated in meters per second. |
| `add_timedelta(self, overwrite=False, name='timedelta', n_processes=1, **kwargs)` | **overwrite** (*bool*): Whether to overwrite existing timedelta values (default: False)<br>**name** (*str*): Name of the timedelta column (default: "timedelta")<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. |  | Add timedelta column and values to the trajectories. Timedelta is calculated as the time difference between the current and the previous row. Values are instances of datetime.timedelta. |
| `add_traj_id(self, overwrite=False)` | **overwrite** (*bool*): Whether to overwrite existing trajectory id values (default: False) |  | Add trajectory id column and values to the trajectories. |
| `clip(self, polygon, point_based=False)` | **polygon** (*shapely.geometry.Polygon*): Polygon to clip with<br>**point_based** (*bool*): Clipping method | *TrajectoryCollection*: Resulting clipped trajectory segments | Clip trajectories by the given polygon. |
| `copy(self)` | *(none)* | TrajectoryCollection | Return a copy of the trajectory collection. |
| `drop(self, **kwargs)` | kwargs |  | Drop columns or rows from the trajectories' DataFrames Examples -------- >>> tc.drop(columns=['abc','def']) |
| `explore(self, *args, **kwargs)` | **args**: These parameters will be passed to GeoPandas explore<br>**kwargs**: These parameters will be passed to GeoPandas explore | *m*: folium.folium.Map folium Map instance Examples -------- Plot speed along trajectory (with legend and specified figure size): >>> trajectory_collection.explore(… | Generate a plot using GeoPandas explore (folium/leaflet.js) https://geopandas.org/en/stable/docs/reference/api/geopandas.GeoDataFrame.explore.html |
| `filter(self, property_name, property_values)` | **property_name** (*string*): Name of the DataFrame column containing the property<br>**property_values** (*list(any)*): Desired property values | *TrajectoryCollection*: Trajectories that fulfill the filter criteria Examples -------- >>> filtered = trajectory_collection.filter('object_type', ['TypeA', 'TypeB']) | Filter trajectories by property A property is a value in the df that is constant for the whole trajectory. The filter only checks if the value on the first row equals the requested property value. |
| `get_column_names(self)` | *(none)* | list | Return the list of column names |
| `get_crs(self)` | *(none)* |  | Return the CRS of the trajectories |
| `get_direction_col(self)` | *(none)* | string | Return name of the direction column |
| `get_end_locations(self, with_direction=False)` | with_direction | *GeoDataFrame*: Trajectory end locations | Returns GeoDataFrame with trajectory end locations |
| `get_geom_col(self)` | *(none)* | string | Return name of the geometry column |
| `get_intersecting(self, polygon)` | **polygon** (*shapely.geometry.Polygon*): Polygon to intersect with | *TrajectoryCollection*: Resulting intersecting trajectories | Return trajectories that intersect the given polygon. |
| `get_locations_at(self, t, with_direction=False)` | **t** (*datetime.datetime*): Timestamp to extract trajectory locations for | *GeoDataFrame*: Trajectory locations at timestamp t | Returns GeoDataFrame with trajectory locations at the specified timestamp |
| `get_max(self, column)` | **column** (*string*): Name of the DataFrame column | *Sortable*: Maximum value | Return maximum value in the provided DataFrame column over all trajectories |
| `get_min(self, column)` | **column** (*string*): Name of the DataFrame column | *Sortable*: Minimum value | Return minimum value in the provided DataFrame column over all trajectories |
| `get_segments_between(self, t1, t2)` | **t1** (*datetime.datetime*): Start time for the segments<br>**t2** (*datetime.datetime*): End time for the segments | *TrajectoryCollection*: Extracted trajectory segments | Return Trajectory segments between times t1 and t2. |
| `get_speed_col(self)` | *(none)* | string | Return name of the speed column |
| `get_start_locations(self, with_direction=False)` | with_direction | *GeoDataFrame*: Trajectory start locations | Returns GeoDataFrame with trajectory start locations |
| `get_traj_id_col(self)` | *(none)* | string | Return name of the trajectory ID column |
| `get_trajectories(self, obj_id)` | **obj_id** (*any*): Moving object ID | TrajectoryCollection | Return the trajectories of the requested moving object |
| `get_trajectory(self, traj_id)` | **traj_id** (*any*): Trajectory ID | Trajectory | Return the Trajectory with the requested ID |
| `hvplot(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter To customize the plots, check the list of supported colormaps: https://holoviews.org/user_guide/Colorm… |  | Generate an interactive trajectory plot. |
| `hvplot_pts(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter To customize the plots, check the list of supported colormaps: https://holoviews.org/user_guide/Colorm… |  | Generate an interactive plot of trajectory points. |
| `intersection(self, feature, point_based=False)` | **feature** (*shapely Feature*): Feature to intersect with<br>**point_based** (*bool*): Clipping method | *TrajectoryCollection*: Intersecting trajectory segments | Intersect trajectories with the given polygon feature. Feature attributes are appended to the trajectory's DataFrame. By default, the trajectory's line representation is clipped by the polygon. If po… |
| `is_latlon(self)` | *(none)* |  | Return True if the trajectory CRS is geographic (e.g. EPSG:4326 WGS84) |
| `plot(self, *args, **kwargs)` | **args**: These parameters will be passed to the TrajectoryPlotter<br>**kwargs**: These parameters will be passed to the TrajectoryPlotter Examples -------- Plot speed along trajectories (with legend and specified figure size): >>> trajector… |  | Generate a plot. |
| `to_line_gdf(self, columns=None)` | columns | GeoDataFrame | Return the trajectories' line segments as GeoDataFrame. |
| `to_mf_json(self, datetime_to_str=True, temporal_columns=None)` | datetime_to_str, temporal_columns | *dict*: The MF-JSON representation of the GeoDataFrame as a dictionary. | Converts a TrajectoryCollection to a dictionary compatible with the Moving Features JSON (MF-JSON) specification. Examples -------- >>> tc.to_mf_json() |
| `to_point_gdf(self)` | *(none)* | GeoDataFrame | Return the trajectories' points as GeoDataFrame. |
| `to_traj_gdf(self, wkt=False, agg=False)` | wkt, agg | GeoDataFrame | Return a GeoDataFrame with one row per Trajectory within the TrajectoryCollection |

## Module `movingpandas.trajectory_generalizer`


### `movingpandas.trajectory_generalizer.DouglasPeuckerGeneralizer` (extends `TrajectoryGeneralizer`)

Generalizes using Douglas-Peucker algorithm (as implemented in shapely/Geos). tolerance : float Distance tolerance in trajectory CRS units References ---------- * Douglas, D., & Peucker, T. (1973). Algorithms for the reduction of the number of points required to represent a digitized line or its ca…


### `movingpandas.trajectory_generalizer.MaxDistanceGeneralizer` (extends `TrajectoryGeneralizer`)

Generalizes based on distance. Similar to Douglas-Peuker. Single-pass implementation that checks whether the provided distance threshold is exceed. tolerance : float Distance tolerance in trajectory CRS units Examples -------- >>> mpd.MaxDistanceGeneralizer(traj).generalize(tolerance=1.0)


### `movingpandas.trajectory_generalizer.MinDistanceGeneralizer` (extends `TrajectoryGeneralizer`)

Generalizes based on distance. This generalization ensures that consecutive locations are at least a certain distance apart. Distance is calculated using CRS units, except if the CRS is geographic (e.g. EPSG:4326 WGS84) then distance is calculated in metres. tolerance : float Desired minimum distan…


### `movingpandas.trajectory_generalizer.MinTimeDeltaGeneralizer` (extends `TrajectoryGeneralizer`)

Generalizes based on time. This generalization ensures that consecutive rows are at least a certain timedelta apart. tolerance : datetime.timedelta Desired minimum time difference between consecutive rows Examples -------- >>> mpd.MinTimeDeltaGeneralizer(traj).generalize(tolerance=timedelta(minutes…


### `movingpandas.trajectory_generalizer.TopDownTimeRatioGeneralizer` (extends `TrajectoryGeneralizer`)

Generalizes using Top-Down Time Ratio algorithm proposed by Meratnia & de By (2004). This is a spatiotemporal trajectory generalization algorithm. Where Douglas-Peucker simply measures the spatial distance between points and original line geometry, Top-Down Time Ratio (TDTR) measures the distance b…

| Method | Input | Output | Description |
|---|---|---|---|
| `td_tr(self, df, tolerance)` | df, tolerance |  |  |

### `movingpandas.trajectory_generalizer.TrajectoryGeneralizer`

Generalizer base class

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj)` | **traj** (*Trajectory or TrajectoryCollection*) |  | Create TrajectoryGeneralizer |
| `generalize(self, tolerance)` | **tolerance** (*any type*): Tolerance threshold, differs by generalizer | *Trajectory/TrajectoryCollection*: Generalized Trajectory or TrajectoryCollection | Generalize the input Trajectory/TrajectoryCollection. |

## Module `movingpandas.trajectory_splitter`

### `movingpandas.trajectory_splitter` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `convert_time_ranges_to_segments(traj, time_ranges)` | **traj** (*Trajectory/TrajectoryCollection*): Trajectory or TrajectoryCollection from which to extract the time_ranges<br>**time_ranges** (*list*): List of TimeRangeWithTrajId objects | *list*: Extracted trajectory segements | Extracts trajectory segments for the specified time ranges. |

### `movingpandas.trajectory_splitter.AngleChangeSplitter` (extends `TrajectorySplitter`)

Split trajectories into subtrajectories whenever there is a specified change in the heading angle.


### `movingpandas.trajectory_splitter.ObservationGapSplitter` (extends `TrajectorySplitter`)

Split trajectories into subtrajectories whenever there is a gap in the observations.


### `movingpandas.trajectory_splitter.SpeedSplitter` (extends `TrajectorySplitter`)

Split trajectories if there are no speed measurements above the speed limit for the specified duration.


### `movingpandas.trajectory_splitter.StopSplitter` (extends `TrajectorySplitter`)

Split trajectories at detected stops. A stop is detected if the movement stays within an area of specified size for at least the specified duration.

| Method | Input | Output | Description |
|---|---|---|---|
| `get_time_ranges_between_stops(traj, stop_ranges)` | traj, stop_ranges |  |  |

### `movingpandas.trajectory_splitter.TemporalSplitter` (extends `TrajectorySplitter`)

Split trajectories into subtrajectories using regular time intervals.


### `movingpandas.trajectory_splitter.TrajectorySplitter`

Splitter base class

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj)` | **traj** (*Trajectory or TrajectoryCollection*) |  | Create TrajectoryGeneralizer |
| `split(self, n_processes=1, **kwargs)` | **n_processes** (*int or None, optional*): Number of processes to use for computation when splitting on a `TrajectoryCollection` (default: 1). If set to `None`, the number of processes will be set to `o…<br>**kwargs** (*any type*): Split parameters, differs by splitter | *TrajectoryCollection*: Split trajectories | Split the input Trajectory/TrajectoryCollection. |

### `movingpandas.trajectory_splitter.ValueChangeSplitter` (extends `TrajectorySplitter`)

Split trajectories into subtrajectories whenever there is a change in the specified column values.


## Module `movingpandas.trajectory_stop_detector`


### `movingpandas.trajectory_stop_detector.TrajectoryStopDetector`

Detects stops in a trajectory. A stop is detected if the movement stays within an area of specified size for at least the specified duration.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, traj, n_processes=1, **kwargs)` | **traj** (*Trajectory or TrajectoryCollection*): The trajectory or collection of trajectories to analyze.<br>**n_processes** (*int or None, optional*): Number of processes to use for computation (default: 1). If set to `None`, the number of processes will be set to `os.cpu_count()` (or `os.process_cpu_count()`…<br>**n_threads** (*int, optional*): DEPRECATED. Use `n_processes` instead. This parameter will be removed in a future version. Raises ------ ValueError If both `n_processes` and the deprecated `n… |  | Create a StopDetector. |
| `get_stop_points(self, max_diameter, min_duration)` | **max_diameter** (*float*): Maximum diameter for stop detection. (Distances will be calculated in meters using geodesic distance calculations for geographic projections (e.g. EPSG:4326 WG…<br>**min_duration** (*datetime.timedelta*): Minimum stop duration | *geopandas.GeoDataFrame*: Stop locations as points with start and end time and stop duration in seconds Examples -------- >>> detector = mpd.TrajectoryStopDetector(traj) >>> stops = det… | Returns detected stop location points. |
| `get_stop_segments(self, max_diameter, min_duration)` | **max_diameter** (*float*): Maximum diameter for stop detection. (Distances will be calculated in meters using geodesic distance calculations for geographic projections (e.g. EPSG:4326 WG…<br>**min_duration** (*datetime.timedelta*): Minimum stop duration | *TrajectoryCollection*: Trajectory segments Examples -------- >>> detector = mpd.TrajectoryStopDetector(traj) >>> stops = detector.get_stop_segments(min_duration=timedelta(seconds=60)… | Returns detected stop trajectory segments. |
| `get_stop_time_ranges(self, max_diameter, min_duration)` | **max_diameter** (*float*): Maximum diameter for stop detection. (Distances will be calculated in meters using geodesic distance calculations for geographic projections (e.g. EPSG:4326 WG…<br>**min_duration** (*datetime.timedelta*): Minimum stop duration | *list*: TemporalRanges of detected stops | Returns detected stop start and end times. |

## Module `movingpandas.unit_utils`


### `movingpandas.unit_utils.MissingCRSWarning` (extends `UserWarning, ValueError`)

Base class for warnings generated by user code.


### `movingpandas.unit_utils.UNITS` (extends `tuple`)

UNITS(distance, time, time2, crs)


---
*Coverage: 26 functions, 29 classes, 130 methods documented.*
