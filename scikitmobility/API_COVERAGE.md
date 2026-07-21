# scikit-mobility (skmob): API Coverage

Auto-generated from the installed package (`scikit-mobility==1.3.1`, see `requirements.txt` and the `numpy`/`shapely` pins in `README.md`) via introspection (function signatures + parsed docstrings). Only public, library-defined functions/classes are listed (inherited pandas/GeoDataFrame/etc. methods are excluded unless overridden). All `*.tests` submodules and `skmob.utils.plot` were excluded.

## Conventions

The two core data structures are `skmob.TrajDataFrame` (individual trajectory points: `lat`/`lng`/`datetime`/`uid`, subclass of `pandas.DataFrame`) and `skmob.FlowDataFrame` (origin-destination flows between tessellation tiles). `skmob.measures.individual` and `skmob.measures.collective` are flat functions taking a `TrajDataFrame` and returning a `pandas.DataFrame`/`list` of per-user or per-population statistics (this is the module fastmob's own `jump_lengths`/measures API is modeled after — see `../../fastmob/benchmarks/skmob_public_api_catalog.json` for the exact mapping fastmob benchmarks against). `skmob.models.*` (Gravity, Radiation, EPR family, GeoSim, STS-EPR, MarkovDiaryGenerator) are classes with a `.generate(...)` method that synthesize a new `TrajDataFrame`/`FlowDataFrame`. `skmob.preprocessing.*` and `skmob.privacy.attacks.*` are flat-function/class transforms on a `TrajDataFrame`. `skmob.tessellation.tilers.*Tiler.tile(...)` produces a tessellation `GeoDataFrame` for use with `FlowDataFrame`.

Regenerate with (from this directory):
```bash
.venv/bin/python ../scripts/gen_api_doc.py skmob API_COVERAGE.md "scikit-mobility (skmob)" --skip-modules "skmob.core.tests,skmob.data.tests,skmob.measures.tests,skmob.models.tests,skmob.preprocessing.tests,skmob.privacy.tests,skmob.tessellation.tests,skmob.utils.tests,skmob.utils.plot"
```


## Module `skmob`

### `skmob` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `read(file)` | file |  | Read a TrajDataFrame from a json file. :param file: str path and name of the `json` file to read. :return: object loaded from file. |
| `write(skmob_df, file)` | skmob_df, file |  | Write a TrajDataFrame to a json file. :param skmob_df: TrajDataFrame object that will be saved. :param file: str path and name of the `json` output file. :return: None |

## Module `skmob.core.flowdataframe`


### `skmob.core.flowdataframe.FlowDataFrame` (extends `DataFrame`)

A FlowDataFrame object is a pandas.DataFrame that has three columns origin, destination, and flow. FlowDataFrame accepts the following keyword arguments:

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, data, origin='origin', destination='destination', flow='flow', datetime='datetime', tile_id='tile_ID', timestamp=False, tessellation=None, parameters={})` | data, origin, destination, flow, datetime, tile_id, timestamp, tessellation, parameters |  | Initialize self.  See help(type(self)) for accurate signature. |
| `from_file(cls, filename, encoding=None, origin=None, destination=None, origin_lat=None, origin_lng=None, destination_lat=None, destination_lng=None, flow='flow', datetime='datetime', timestamp=False, sep=',', tessellation=None, tile_id='tile_ID', usecols=None, header='infer', parameters=None, remove_na=False)` | filename, encoding, origin, destination, origin_lat, origin_lng, destination_lat, destination_lng, flow, datetime, timestamp, sep, tessellation, tile_id, usecols, header, parameters, remove_na |  |  |
| `get_flow(self, origin_id, destination_id)` | **origin_id** (*str*): the identifier of the origin tile.<br>**destination_id** (*str*): the identifier of the tessellation tile. | *int*: the flow between the two locations. Examples -------- >>> import skmob >>> import geopandas as gpd >>> # load a spatial tessellation >>> url_tess = skmob.utils… | Get the flow between two locations. If there is no flow between two locations it returns 0. |
| `get_geometry(self, tile_id)` | tile_id |  |  |
| `plot_flows(self, map_f=None, min_flow=0, tiles='Stamen Toner', zoom=6, flow_color='red', opacity=0.5, flow_weight=5, flow_exp=0.5, style_function=<function <lambda> at 0x7ff51d2ecb80>, flow_popup=False, num_od_popup=5, tile_popup=True, radius_origin_point=5, color_origin_point='#3186cc', control_scale=True)` | **map_f** (*folium.Map, optional*): the `folium.Map` object where the flows will be plotted. If `None`, a new map will be created. The default is `None`.<br>**min_flow** (*float, optional*): only flows larger than `min_flow` will be plotted. The default is `0`.<br>**tiles** (*str, optional*): folium's `tiles` parameter. The default is `Stamen Toner`.<br>**zoom** (*int, optional*): initial zoom of the map. The default is `6`.<br>**flow_color** (*str, optional*): the color of the flow edges. The default is `red`.<br>**opacity** (*float, optional*): the opacity (alpha level) of the flow edges. The default is `0.5`.<br>**flow_weight** (*float, optional*): the weight factor used in the function to compute the thickness of the flow edges. The default is `5`.<br>**flow_exp** (*float, optional*): the weight exponent used in the function to compute the thickness of the flow edges. The default is `0.5`.<br>**style_function** (*lambda function, optional*): the GeoJson style function. The default is `plot.flow_style_function`.<br>**flow_popup** (*boolean, optional*): if `True`, when clicking on a flow edge a popup window displaying information on the flow will appear. The default is `False`.<br>**num_od_popup** (*int, optional*): number of origin-destination pairs to show in the popup window of each origin location. The default is `5`.<br>**tile_popup** (*boolean, optional*): if `True`, when clicking on a location marker a popup window displaying information on the flows departing from that location will appear. The default is `True…<br>**radius_origin_point** (*float, optional*): the size of the location markers. The default is `5`.<br>**color_origin_point** (*str, optional*): the color of the location markers. The default is '#3186cc'.<br>**control_scale** (*boolean; optional*): if `True`, add scale information in the bottom left corner of the visualization. The default is `True`. | *folium.Map*: the `folium.Map` object with the plotted flows. Examples -------- >>> import skmob >>> import geopandas as gpd >>> # load a spatial tessellation >>> url_tess =… | Plot the flows of a FlowDataFrame on a Folium map. |
| `plot_tessellation(self, map_f=None, maxitems=-1, style_func_args={}, popup_features=['tile_ID'], tiles='Stamen Toner', zoom=6, geom_col='geometry')` | **map_f** (*folium.Map, optional*): the `folium.Map` object where the GeoDataFrame describing the spatial tessellation will be plotted. If `None`, a new map will be created. The default is `None`.<br>**maxitems** (*int, optional*): maximum number of tiles to plot. If `-1`, all tiles will be plotted. The default is `-1`.<br>**style_func_args** (*dict, optional*): a dictionary to pass the following style parameters (keys) to the GeoJson style function of the polygons: 'weight', 'color', 'opacity', 'fillColor', 'fillOpaci…<br>**popup_features** (*list, optional*): when clicking on a tile polygon, a popup window displaying the information in the columns of `gdf` listed in `popup_features` will appear. The default is `[con…<br>**tiles** (*str, optional*): folium's `tiles` parameter. The default is 'Stamen Toner'.<br>**zoom** (*int, optional*): the initial zoom of the map. The default is `6`.<br>**geom_col** (*str, optional*): the name of the geometry column of the GeoDataFrame representing the spatial tessellation. The default is 'geometry'.<br>**control_scale** (*boolean; optional*): if `True`, add scale information in the bottom left corner of the visualization. The default is `True`. | *folium.Map*: the `folium.Map` object with the plotted GeoDataFrame. Examples -------- >>> import skmob >>> import geopandas as gpd >>> # load a spatial tessellation >>> url… | Plot the spatial tessellation on a Folium map. |
| `settings_from(self, flowdataframe)` | **flowdataframe** (*FlowDataFrame*): the FlowDataFrame from which to copy the attributes. |  | Copy the attributes from another FlowDataFrame. |
| `to_matrix(self)` | *(none)* |  |  |

### `skmob.core.flowdataframe.FlowSeries` (extends `Series`)

One-dimensional ndarray with axis labels (including time series). Labels need not be unique but must be a hashable type. The object supports both integer- and label-based indexing and provides a host of methods for performing operations involving the index. Statistical methods from ndarray have bee…


## Module `skmob.core.trajectorydataframe`

### `skmob.core.trajectorydataframe` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `nparray_to_trajdataframe(trajectory_array, columns, parameters={})` | trajectory_array, columns, parameters |  |  |

### `skmob.core.trajectorydataframe.TrajDataFrame` (extends `DataFrame`)

TrajDataFrame. A TrajDataFrame object is a pandas.DataFrame that has three columns latitude, longitude and datetime. TrajDataFrame accepts the following keyword arguments:

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, data, latitude='lat', longitude='lng', datetime='datetime', user_id='uid', trajectory_id='tid', timestamp=False, crs={'init': 'epsg:4326'}, parameters={})` | data, latitude, longitude, datetime, user_id, trajectory_id, timestamp, crs, parameters |  | Initialize self.  See help(type(self)) for accurate signature. |
| `from_file(cls, filename, latitude='lat', longitude='lng', datetime='datetime', user_id='uid', trajectory_id='tid', encoding=None, usecols=None, header='infer', timestamp=False, crs={'init': 'epsg:4326'}, sep=',', parameters=None)` | filename, latitude, longitude, datetime, user_id, trajectory_id, encoding, usecols, header, timestamp, crs, sep, parameters |  |  |
| `mapping(self, tessellation, remove_na=False)` | **tessellation** (*GeoDataFrame*): the spatial tessellation containing a geometry column with points or polygons.<br>**remove_na** (*boolean, optional*): if `True`, remove points that do not have a corresponding tile in the spatial tessellation. The default is `False`. | *TrajDataFrame*: a TrajDataFrame with an additional column `tile_ID` indicating the tile identifiers. Examples -------- >>> import skmob >>> from skmob.tessellation import tile… | Assign each point of the TrajDataFrame to the corresponding tile of a spatial tessellation. |
| `plot_diary(self, user, start_datetime=None, end_datetime=None, ax=None, legend=False)` | **user** (*str or int*): user identifier whose diary should be plotted.<br>**start_datetime** (*datetime.datetime, optional*): only stops made after this date will be plotted. If `None` the datetime of the oldest stop will be selected. The default is `None`.<br>**end_datetime** (*datetime.datetime, optional*): only stops made before this date will be plotted. If `None` the datetime of the newest stop will be selected. The default is `None`.<br>**ax** (*matplotlib.axes, optional*): axes where the diary will be plotted. If `None` a new ax is created. The default is `None`.<br>**legend** (*bool, optional*): If `True`, legend with cluster IDs is shown. The default is `False`. | *matplotlib.axes*: the `matplotlib.axes` object of the plotted diary. Examples -------- >>> import skmob >>> from skmob.preprocessing import detection, clustering >>> import pand… | Plot a mobility diary of an individual in a TrajDataFrame. It requires a TrajDataFrame with clusters, output of `preprocessing.clustering.cluster`. The column `constants.CLUSTER` must be present. |
| `plot_stops(self, map_f=None, max_users=None, tiles='cartodbpositron', zoom=12, hex_color=None, opacity=0.3, radius=12, number_of_sides=4, popup=True, control_scale=True)` | **opacity** (*alpha level*): of the stop makers. :param radius: float size of the markers. :param number_of_sides: int number of sides of the markers. :param popup: bool if `True`, when cl… | `folium.Map` object with the plotted stops. Examples -------- >>> import skmob >>> from skmob.preprocessing import detection >>> import pandas as pd >>> # read… | Plot the stops in the TrajDataFrame on a Folium map. This function requires a TrajDataFrame with stops or clusters, output of `preprocessing.detection.stay_locations` or `preprocessing.clustering.clu… |
| `plot_trajectory(self, map_f=None, max_users=None, max_points=1000, style_function=<function <lambda> at 0x7ff51d4da200>, tiles='cartodbpositron', zoom=12, hex_color=None, weight=2, opacity=0.75, dashArray='0, 0', start_end_markers=True, control_scale=True)` | **opacity** (*alpha level*): of the trajectory line. :param dashArray: str style of the trajectory line: '0, 0' for a solid trajectory line, '5, 5' for a dashed line (where dashArray='size… | `folium.Map` object with the plotted trajectories. Examples -------- >>> import skmob >>> import pandas as pd >>> # read the trajectory data (GeoLife, Beijing,… | Plot the trajectories on a Folium map. |
| `set_parameter(self, key, param)` | key, param |  |  |
| `settings_from(self, trajdataframe)` | **trajdataframe** (*TrajDataFrame*): the TrajDataFrame from which to copy the attributes. Examples -------- >>> import skmob >>> import pandas as pd >>> # read the trajectory data (GeoLife, Beijin… |  | Copy the attributes from another TrajDataFrame. |
| `sort_by_uid_and_datetime(self)` | *(none)* |  |  |
| `timezone_conversion(self, from_timezone, to_timezone)` | **from_timezone** (*str*): the current timezone of the TrajDataFrame (e.g., 'GMT').<br>**to_timezone** (*str*): the new timezone of the TrajDataFrame (e.g., 'Asia/Shanghai'). Examples -------- >>> import skmob >>> import pandas as pd >>> # read the trajectory data (GeoLi… |  | Convert the timezone of the datetime in the TrajDataFrame. |
| `to_flowdataframe(self, tessellation, self_loops=True)` | **tessellation** (*GeoDataFrame*): the spatial tessellation to use to aggregate the points.<br>**self_loops** (*boolean*): if True, it counts movements that start and end in the same tile. The default is `True`. | *FlowDataFrame*: the FlowDataFrame obtained as an aggregation of the TrajDataFrame Examples -------- >>> import skmob >>> from skmob.tessellation import tilers >>> import panda… | Aggregate a TrajDataFrame into a FlowDataFrame. The points that do not have a corresponding tile in the spatial tessellation are removed. |
| `to_geodataframe(self)` | *(none)* |  |  |

### `skmob.core.trajectorydataframe.TrajSeries` (extends `Series`)

One-dimensional ndarray with axis labels (including time series). Labels need not be unique but must be a hashable type. The object supports both integer- and label-based indexing and provides a host of methods for performing operations involving the index. Statistical methods from ndarray have bee…


## Module `skmob.data.datasets.example_dps`


### `skmob.data.datasets.example_dps.dataset_name` (extends `DatasetBuilder`)

`prepare(self, f_names)`. Assume that the paths of the files downloaded at the URL specified in the JSON file are described by the argument `f_names` (represented as a list of strings) then: 1. load the dataset 2. pre-process it if necessary (e.g., adjust the timezone or delete/add something) 3. co…

| Method | Input | Output | Description |
|---|---|---|---|
| `prepare(self, f_names)` | f_names |  |  |

## Module `skmob.data.load`

### `skmob.data.load` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `get_dataset_info(name)` | **name** (*str*): the name of the dataset of which to return the information | *dict*: the information stored in the JSON file associated with the dataset Examples -------- >>> import skmob >>> from skmob.data.load import get_dataset_info >>> >>>… | Get dataset info It returns the dataset information stored in the JSON file associated with the dataset. |
| `list_datasets(details=False, data_types=None)` | **details** (*boolean*): whether to return the full details of the dataset instead of the name only. The default is False.<br>**data_types** (*list of string, optional*): specify which dataset types to show. The default is None. | an object listing the available datasets Examples -------- >>> import skmob >>> from skmob.data.load import list_datasets >>> >>> list_datasets() ['flow_foursq… | List datasets List all the names of the datasets available in the data module of scikit-mobility. |
| `load_dataset(name, drop_columns=False, auth=None, show_progress=False)` | **name** (*str*): the name of the dataset to load (e.g., foursquare_nyc)<br>**drop_columns** (*boolean, optional*): whether to keep additional columns when returning TrajDataFrame or FlowDataFrame object. The default is False.<br>**auth** (*(str, str), optional*): pair of strings (user, psw) used when the dataset loading requires an authentication. The default is None.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame/FlowDataFrame/GeoDataFrame/DataFrame*: an object containing the downloaded dataset Examples -------- >>> import skmob >>> from skmob.data.load import load_dataset, list_datasets >>> >>> tdf_nyc = lo… | Load dataset Load one of the datasets that are present in the repository of scikit-mobility. |

### `skmob.data.load.DatasetBuilder` (extends `ABC`)

Helper class that provides a standard way to create an ABC using inheritance.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize self.  See help(type(self)) for accurate signature. |
| `prepare(self, full_path_files)` | full_path_files |  |  |

## Module `skmob.io.file`

### `skmob.io.file` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `load_geolife_trajectories(path_to_geolife_data_dir, user_ids=[], filter_kwargs={'max_speed_kmh': 400}, compress_kwargs={'spatial_radius_km': 0.2})` | path_to_geolife_data_dir, user_ids, filter_kwargs, compress_kwargs |  | Load the Geolife trajectories in a TrajDataFrame :param path_to_geolife_data_dir: str local path of the directory 'Geolife Trajectories 1.3/' :param user_ids: list list of user IDs to load. If empty … |
| `load_google_timeline(file, user_id=None, min_accuracy_meters=None)` | file, user_id, min_accuracy_meters |  | Load a Google Timeline trajectory in a TrajDataFrame. :param file: path to the file "Location History.json" inside the Google Takeout archive :type file: str :param user_id: ``str`` or ``int`` name o… |
| `load_gpx(file, user_id=None)` | file, user_id |  | :param str file: str path to the gpx file :param user_id: str or int name or ID of the user :return: a TrajDataFrame containing the trajectory :rtype: TrajDataFrame |

## Module `skmob.measures.collective`

### `skmob.measures.collective` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `getDistanceByHaversine(loc1, loc2)` | loc1, loc2 |  | Haversine formula - give coordinates as (lat_decimal,lon_decimal) tuples |
| `home_location(traj, start_night='22:00', end_night='07:00', show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**start_night** (*str, optional*): the starting time of the night (format HH:MM). The default is '22:00'.<br>**end_night** (*str, optional*): the ending time for the night (format HH:MM). The default is '07:00'.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the home location, as a :math:`(latitude, longitude)` pair, of the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import ho… | Home location. Compute the home location of a set of individuals in a TrajDataFrame. The home location :math:`h(u)` of an individual :math:`u` is defined as the location :math:`u` visits the most dur… |
| `homes_per_location(traj, start_night='22:00', end_night='07:00')` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**start_night** (*str, optional*): the starting time of the night (format HH:MM). The default is '22:00'.<br>**end_night** (*str, optional*): the ending time for the night (format HH:MM). The default is '07:00'. | *pandas DataFrame*: the number of homes per location. Examples -------- >>> import skmob >>> from skmob.measures.collective import homes_per_location >>> url = "https://snap.stanf… | Homes per location. Compute the number of home locations in each location. The number of home locations in a location :math:`j` is computed as [PRS2016]_: .. math:: N_{homes}(j) = \|\{h_u \| h_u = j, u… |
| `mean_square_displacement(traj, days=0, hours=1, minutes=0, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**days** (*int, optional*): the days since the starting time. The default is 0.<br>**hours** (*int, optional*): the hours since the days since the starting time. The default is 1.<br>**minutes** (*int, optional*): the minutes since the hours since the days since the starting time. The default is 0.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *float*: the mean square displacement. Warning ------- The input TrajDataFrame must be sorted in ascending order by `datetime`. Examples -------- >>> import skmob >>> u… | Mean Square Displacement. Compute the mean square displacement across the individuals in a TrajDataFrame. The mean squared displacement is a measure of the deviation of the position of an object with… |
| `random_location_entropy(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the random location entropy of the locations. Example ------- >>> import skmob >>> from skmob.measures.collective import random_location_entropy >>> url = "htt… | Random location entropy. Compute the random location entropy of the locations in a TrajDataFrame. The random location entropy of a location :math:`j` captures the degree of predictability of :math:`j… |
| `uncorrelated_location_entropy(traj, normalize=False, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**normalize** (*boolean, optional*): if True, normalize the location entropy by dividing by :math:`log2(N_j)`, where :math:`N_j` is the number of distinct individuals that visited location :math:`…<br>**show_progress** (*boolean*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the temporal-uncorrelated location entropies of the locations. Examples -------- >>> import skmob >>> from skmob.measures.collective import uncorrelated_locati… | Temporal-uncorrelated entropy. Compute the temporal-uncorrelated location entropy of the locations in a TrajDataFrame. The temporal-uncorrelated location entropy :math:`LE_{unc}(j)` of a location :ma… |
| `visits_per_location(traj)` | **traj** (*TrajDataFrame*): the trajectories of the individuals. | *pandas DataFrame*: the number of visits per location. Examples -------- >>> import skmob >>> url = "https://snap.stanford.edu/data/loc-brightkite_totalCheckins.txt.gz" >>> df = p… | Visits per location. Compute the number of visits to each location in a TrajDataFrame [PF2018]_. |
| `visits_per_time_unit(traj, time_unit='1h')` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**time_unit** (*str, optional*): the time unit to use for grouping the time slots. The default '1h', which creates slots of 1 hour. For full specification of available time units, see http://p… | *pandas Series*: the number of visits per time unit. Examples -------- >>> import skmob >>> from skmob.measures.collective import visits_per_time_unit >>> url = "https://snap.s… | Visits per time unit. Compute the number of data points per time unit in the TrajDataFrame [PRS2016]_. |

## Module `skmob.measures.evaluation`

### `skmob.measures.evaluation` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `common_part_of_commuters(values1, values2)` | values1, values2 |  | Compute the common part of commuters for two pairs of fluxes. :param values1: the values for the first array :type values1: numpy array :param values2: the values for the second array :type values1: … |
| `common_part_of_commuters_distance(values1, values2)` | values1, values2 |  | Compute the common part of commuters according to the distance. :param values1: the values for the first array :type values1: numpy array :param values2: the values for the second array :type values2… |
| `common_part_of_links(values1, values2)` | values1, values2 |  | Compute the common part of commuters for two pairs of fluxes. :param values1: the values for the first array :type values1: numpy array :param values2: the values for the second array :type values2: … |
| `information_gain(true, pred)` | true, pred |  | The information gain :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples, n_outputs) :param pred: Estimated target values. :type… |
| `kullback_leibler_divergence(true, pred)` | true, pred |  | Compute the Kullback-Leibler divergence S = sum(pk * log(pk / qk), axis=0). :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples,… |
| `max_error(true, pred)` | true, pred |  | The maximum error between the two arrays :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples, n_outputs) :param pred: Estimated … |
| `mse(true, pred)` | true, pred |  | Mean squared error regression loss :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples, n_outputs) :param pred: Estimated target… |
| `nrmse(true, pred)` | true, pred |  | Normalized mean squared error regression loss :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples, n_outputs) :param pred: Estim… |
| `pearson_correlation(true, pred)` | true, pred |  | Calculates a Pearson correlation coefficient and the p-value for testing non-correlation. The Pearson correlation coefficient measures the linear relationship between two datasets. Strictly speaking,… |
| `r_squared(true, pred)` | true, pred |  | R^2 (coefficient of determination) regression score function. Best possible score is 1.0 and it can be negative (because the model can be arbitrarily worse). A constant model that always predicts the… |
| `rmse(true, pred)` | true, pred |  | Root mean squared error regression loss :param true: Ground truth (correct) target values. :type true: numpy array array-like of shape = (n_samples) or (n_samples, n_outputs) :param pred: Estimated t… |
| `spearman_correlation(true, pred)` | true, pred |  | Calculates a Spearman rank-order correlation coefficient and the p-value to test for non-correlation. The Spearman correlation is a nonparametric measure of the monotonicity of the relationship betwe… |

## Module `skmob.measures.individual`

### `skmob.measures.individual` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `distance_straight_line(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the straight line distance traveled by the individuals. Note that :math:`NaN` indicates that an individual visited just one location and hence distance is not … | Distance straight line. Compute the distance (in kilometers) travelled straight line by a set of individuals in a TrajDataFrame. The distance straight line :math:`d_{SL}` travelled by an individual :… |
| `frequency_rank(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the frequency rank for each location of the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import frequency_rank >>> url = … | Frequency rank. Compute the frequency rank of the locations of a set of individuals in a TrajDataFrame. The frequency rank :math:`K_f(r_i)` of a location :math:`r_i` of an individual :math:`u` is :ma… |
| `individual_mobility_network(traj, self_loops=False, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**self_loops** (*boolean, optional*): if True, adds self loops also. The default is False.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the individual mobility network of each individual. Warning ------- The input TrajDataFrame must be sorted in ascending order by `datetime`. Examples -------- … | Individual Mobility Network. Compute the individual mobility network of a set of individuals in a TrajDataFrame. An Individual Mobility Network (aka IMN) of an individual :math:`u` is a directed grap… |
| `jump_lengths(traj, show_progress=True, merge=False)` | **traj** (*TrajDataFrame*): the trajectories of the individuals<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True.<br>**merge** (*boolean, optional*): if True, merge the individuals' lists into one list. The default is False. | pandas DataFrame or list the jump lengths for each individual, where :math:`NaN` indicates that an individual visited just one location and hence distance is n… | Jump lengths. Compute the jump lengths (in kilometers) of a set of individuals in a TrajDataFrame. A jump length (or trip distance) :math:`\Delta r`made by an individual :math:`u` is defined as the g… |
| `k_radius_of_gyration(traj, k=2, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individual.<br>**k** (*int, optional*): the number of most frequent locations to consider. The default is 2. The possible range of values is :math:`[2, +inf]`.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the k-radii of gyration of the individuals Examples -------- >>> import skmob >>> from skmob.measures.individual import k_radius_of_gyration >>> url = "https:/… | k-radius of gyration. Compute the k-radii of gyration (in kilometers) of a set of individuals in a TrajDataFrame. The k-radius of gyration of an individual :math:`u` is defined as [PSRPGB2015]_: .. m… |
| `location_frequency(traj, normalize=True, as_ranks=False, show_progress=True, location_columns=['lat', 'lng'])` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**normalize** (*boolean, optional*): if True, the number of visits to a location by an individual is computed as probability, i.e., divided by the individual's total number of visits. The default …<br>**as_ranks** (*boolean, optional*): if True, return a list where element :math:`i` indicates the average visitation frequency of the :math:`i`-th most frequent location. The default is False.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True.<br>**location_columns** (*list, optional*): the name of the column(s) indicating the location. The default is [constants.LATITUDE, constants.LONGITUDE]. | pandas DataFrame or list the location frequency for each location for each individual, or the ranks list for each individual. Examples -------- >>> import skmo… | Location frequency. Compute the visitation frequency of each location, for a set of individuals in a TrajDataFrame. Given an individual :math:`u`, the visitation frequency of a location :math:`r_i` i… |
| `max_distance_from_home(traj, start_night='22:00', end_night='07:00', show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**start_night** (*str, optional*): the starting time of the night (format HH:MM). The default is '22:00'.<br>**end_night** (*str, optional*): the ending time for the night (format HH:MM). The default is '07:00'.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the maximum distance from home of the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import max_distance_from_home >>> url … | Maximum distance from home. Compute the maximum distance (in kilometers) traveled from their home location by a set of individuals in a TrajDataFrame. The maximum distance from home :math:`dh_{max}(u… |
| `maximum_distance(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the maximum traveled distance for each individual. Note that :math:`NaN` indicates that an individual visited just one location and so the maximum distance is … | Maximum distance. Compute the maximum distance (in kilometers) traveled by a set of individuals in a TrajDataFrame. The maximum distance :math:`d_{max}` travelled by an individual :math:`u` is define… |
| `number_of_locations(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the number of distinct locations visited by the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import number_of_locations >… | Number of distinct locations. Compute the number of distinct locations visited by a set of individuals in a TrajDataFrame [GHB2008]_. |
| `number_of_visits(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the number of visits or points per each individual. Examples -------- >>> import skmob >>> from skmob.measures.individual import number_of_visits >>> url = "ht… | Number of visits. Compute the number of visits (i.e., data points) for each individual in a TrajDataFrame. |
| `radius_of_gyration(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the radius of gyration of each individual. Examples -------- >>> import skmob >>> from skmob.measures.individual import radius_of_gyration >>> url = "https://s… | Radius of gyration. Compute the radii of gyration (in kilometers) of a set of individuals in a TrajDataFrame. The radius of gyration of an individual :math:`u` is defined as [GHB2008]_ [PRQPG2013]_: … |
| `random_entropy(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the random entropy of the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import random_entropy >>> url = "https://snap.stan… | Random entropy. Compute the random entropy of a set of individuals in a TrajDataFrame. The random entropy of an individual :math:`u` is defined as [EP2009]_ [SQBB2010]_: .. math:: E_{rand}(u) = log_2… |
| `real_entropy(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the real entropy of the individuals Warning ------- The input TrajDataFrame must be sorted in ascending order by `datetime`. Note that the computation of this … | Real entropy. Compute the real entropy of a set of individuals in a TrajDataFrame. The real entropy of an individual :math:`u` is defined as [SQBB2010]_: .. math:: E(u) = - \sum_{T'_u}P(T'_u)log_2[P(… |
| `recency_rank(traj, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the recency rank for each location of the individuals. Warning ------- The input TrajDataFrame must be sorted in ascending order by `datetime`. Examples ------… | Recency rank. Compute the recency rank of the locations of a set of individuals in a TrajDataFrame. The recency rank :math:`K_s(r_i)` of a location :math:`r_i` of an individual :math:`u` is :math:`K_… |
| `uncorrelated_entropy(traj, normalize=False, show_progress=True)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**normalize** (*boolean, optional*): if True, normalize the entropy in the range :math:`[0, 1]` by dividing by :math:`log_2(N_u)`, where :math:`N` is the number of distinct locations visited by in…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True. | *pandas DataFrame*: the temporal-uncorrelated entropy of the individuals. Examples -------- >>> import skmob >>> from skmob.measures.individual import uncorrelated_entropy >>> url… | Uncorrelated entropy. Compute the temporal-uncorrelated entropy of a set of individuals in a TrajDataFrame. The temporal-uncorrelated entropy of an individual :math:`u` is defined as [EP2009]_ [SQBB2… |
| `waiting_times(traj, show_progress=True, merge=False)` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is True.<br>**merge** (*boolean, optional*): if True, merge the individuals' lists into one list. The default is False. | pandas DataFrame or list the list of waiting times for each individual, where :math:`NaN` indicates that an individual visited just one location and hence wait… | Waiting times. Compute the waiting times (in seconds) between the movements of each individual in a TrajDataFrame. A waiting time (or inter-time) by an individual :math:`u` is defined as the time bet… |

## Module `skmob.models.epr`

### `skmob.models.epr` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `compute_od_matrix(gravity_singly, spatial_tessellation, tile_id_column='tile_ID', relevance_column='relevance')` | **gravity_singly** (*object*): instance of class `collective.Gravity` with argument `gravity_type='singly constrained'`.<br>**spatial_tessellation** (*GeoDataFrame*): the spatial tessellation describing the division of the territory in locations.<br>**tile_id_column** (*str or int, optional*): column of in `spatial_tessellation` containing the identifier of the location/tile. The default value is constants.TILE_ID.<br>**relevance_column** (*str or int, optional*): column in `spatial_tessellation` containing the relevance of the location/tile. | *od_matrix*: numpy array two-dimensional numpy array with the trip probabilities for each origin-destination pair. | Compute a matrix :math:`M` where element :math:`M_{ij}` is the probability p_{ij} of moving between locations :math:`i` and location :math:`j`, where each location refers to a row in `spatial_tessell… |
| `earth_distance_km(loc1, loc2)` | loc1, loc2 |  | aliased default algorithm; args are (lat_decimal,lon_decimal) tuples |
| `populate_od_matrix(location, lats_lngs, relevances, gravity_singly)` | **location** (*int*): the identifier of a location.<br>**lats_lngs** (*list or numpy array*): list of coordinates of the centroids of the tiles in a spatial tessellation.<br>**relevances** (*list or numpy array*): list of relevances of the tiles in a spatial tessellation.<br>**gravity_singly** (*object*): instance of class `collective.Gravity` with argument `gravity_type='singly constrained'`. | a numpy array of trip probabilities between the origin location and each destination. | Populate the origin-destination matrix with the probability to move from the location in input to all other locations in the spatial tessellation. |

### `skmob.models.epr.DensityEPR` (extends `EPR`)

Density-EPR model. The d-EPR model of individual human mobility consists of the following mechanisms [PSRPGB2015]_ [PSR2016]_: **Waiting time choice**. The waiting time :math:`\Delta t` between two movements of the agent is chosen randomly from the distribution :math:`P(\Delta t) \sim \Delta t^{−1 …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='Density EPR model', rho=0.6, gamma=0.21, beta=0.8, tau=17, min_wait_time_minutes=20)` | name, rho, gamma, beta, tau, min_wait_time_minutes |  | Initialize self.  See help(type(self)) for accurate signature. |
| `generate(self, start_date, end_date, spatial_tessellation, gravity_singly={}, n_agents=1, starting_locations=None, od_matrix=None, relevance_column='relevance', random_state=None, log_file=None, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**gravity_singly** (*{} or Gravity, optional*): the gravity model (singly constrained) to use when generating the probability to move between two locations (note, used by DensityEPR). The default is "{}".<br>**n_agents** (*int, optional*): the number of agents to generate. The default is 1.<br>**relevance_column** (*str, optional*): the name of the column in `spatial_tessellation` to use as relevance variable. The default is "relevance".<br>**starting_locations** (*list or None, optional*): a list of integers, each identifying the location from which to start the simulation of each agent. Note that, if `starting_locations` is not None, its length …<br>**od_matrix** (*numpy array or None, optional*): the origin destination matrix to use for deciding the movements of the agent (element [i,j] is the probability of one trip from location with tessellation inde…<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions (returns or explorations) made by the model. Th…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |

### `skmob.models.epr.Ditras` (extends `EPR`)

Ditras modelling framework. The DITRAS (DIary-based TRAjectory Simulator) modelling framework to simulate the spatio-temporal patterns of human mobility [PS2018]_. DITRAS consists of two phases: **Mobility Diary Generation**. In the first phase, DITRAS generates a *mobility diary* which captures th…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, diary_generator, name='Ditras model', rho=0.3, gamma=0.21)` | diary_generator, name, rho, gamma |  | Initialize self.  See help(type(self)) for accurate signature. |
| `generate(self, start_date, end_date, spatial_tessellation, gravity_singly={}, n_agents=1, starting_locations=None, od_matrix=None, relevance_column='relevance', random_state=None, log_file=None, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**gravity_singly** (*{} or Gravity, optional*): the (singly constrained) gravity model to use when generating the probability to move between two locations. The default is "{}".<br>**n_agents** (*int, optional*): the number of agents to generate. The default is 1.<br>**starting_locations** (*list or None, optional*): a list of integers, each identifying the location from which to start the simulation of each agent. Note that, if `starting_locations` is not None, its length …<br>**od_matrix** (*numpy array or None, optional*): the origin destination matrix to use for deciding the movements of the agent (element [i,j] is the probability of one trip from location with tessellation inde…<br>**relevance_column** (*str, optional*): the name of the column in `spatial_tessellation` to use as relevance variable. The default is "relevance".<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions (returns or explorations) made by the model. Th…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |

### `skmob.models.epr.EPR`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='EPR model', rho=0.6, gamma=0.21, beta=0.8, tau=17, min_wait_time_minutes=20)` | name, rho, gamma, beta, tau, min_wait_time_minutes |  | Initialize self.  See help(type(self)) for accurate signature. |
| `generate(self, start_date, end_date, spatial_tessellation, gravity_singly={}, n_agents=1, starting_locations=None, od_matrix=None, relevance_column='relevance', random_state=None, log_file=None, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**gravity_singly** (*{} or Gravity, optional*): the (singly constrained) gravity model to use when generating the probability to move between two locations. The default is "{}".<br>**n_agents** (*int, optional*): the number of agents to generate. The default is 1.<br>**starting_locations** (*list or None, optional*): a list of integers, each identifying the location from which to start the simulation of each agent. Note that, if `starting_locations` is not None, its length …<br>**od_matrix** (*numpy array or None, optional*): the origin destination matrix to use for deciding the movements of the agent (element [i,j] is the probability of one trip from location with tessellation inde…<br>**relevance_column** (*str, optional*): the name of the column in `spatial_tessellation` to use as relevance variable. The default is "relevance".<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions (returns or explorations) made by the model. Th…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |

### `skmob.models.epr.SpatialEPR` (extends `EPR`)

Spatial-EPR model. The s-EPR model of individual human mobility consists of the following mechanisms [PSRPGB2015]_ [PSR2016]_ [SKWB2010]_: **Waiting time choice**. The waiting time :math:`\Delta t` between two movements of the agent is chosen randomly from the distribution :math:`P(\Delta t) \sim \…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='Spatial EPR model', rho=0.6, gamma=0.21, beta=0.8, tau=17, min_wait_time_minutes=20)` | name, rho, gamma, beta, tau, min_wait_time_minutes |  | Initialize self.  See help(type(self)) for accurate signature. |
| `generate(self, start_date, end_date, spatial_tessellation, gravity_singly={}, n_agents=1, starting_locations=None, od_matrix=None, random_state=None, log_file=None, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**gravity_singly** (*{} or Gravity, optional*): the gravity model (singly constrained) to use when generating the probability to move between two locations (note, used by DensityEPR). The default is "{}".<br>**n_agents** (*int, optional*): the number of agents to generate. The default is 1.<br>**starting_locations** (*list or None, optional*): a list of integers, each identifying the location from which to start the simulation of each agent. Note that, if `starting_locations` is not None, its length …<br>**od_matrix** (*numpy array or None, optional*): the origin destination matrix to use for deciding the movements of the agent (element [i,j] is the probability of one trip from location with tessellation inde…<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions (returns or explorations) made by the model. Th…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |

## Module `skmob.models.geosim`


### `skmob.models.geosim.GeoSim`

GeoSim model. The GeoSim model of individual human mobility consists of the following mechanisms [THSG2015]_: **Waiting time choice**. The waiting time :math:`\Delta t` between two movements of the agent is chosen randomly from the distribution :math:`P(\Delta t) \sim \Delta t^{−1 −\beta} \exp(−\De…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='GeoSim', rho=0.6, gamma=0.21, alpha=0.2, beta=0.8, tau=17, min_wait_time_hours=1)` | name, rho, gamma, alpha, beta, tau, min_wait_time_hours |  | Initialize self.  See help(type(self)) for accurate signature. |
| `action_correction(self, agent, choice)` | agent, choice |  | The implementation of the action-correction phase, executed by an agent if the location selection phase does not allow movements in any location |
| `assign_starting_location(self, mode='uniform')` | mode |  |  |
| `compute_mobility_similarity(self)` | *(none)* |  |  |
| `confirm_action(self, agent, location_id)` | agent, location_id |  |  |
| `cosine_similarity(self, x, y)` | x, y |  | Cosine Similarity (x,y) = <x,y>/(\|\|x\|\|*\|\|y\|\|) |
| `generate(self, start_date, end_date, spatial_tessellation, social_graph='random', n_agents=500, dt_update_mobSim=168, indipendency_window=0.5, random_state=None, log_file=None, verbose=0, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*pandas DataFrame or geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**social_graph** (*"random" or an edge list*): the social graph describing the sociality of the agents. The default is "random".<br>**n_agents** (*int, optional*): the number of agents to generate. If `social_graph` is "random", `n_agents` are initialized and connected, otherwise the number of agents is inferred from the …<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**dt_update_mobSim** (*float, optional*): the time interval (in hours) that specifies how often to update the weights of the social graph. The default is 24*7=168 (one week).<br>**indipendency_window** (*float, optional*): the time window (in hours) that must elapse before an agent's movements can affect the movements of other agents in the simulation. The default is 0.5.<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions made by the model. The default is None.<br>**verbose** (*int, optional*): the verbosity level of the model relative to the standard output. If `verbose` is equal to 2 the initialization info and the decisions made by the model are pr…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |
| `get_waiting_time(self)` | *(none)* |  |  |
| `gid_2_uid(self, gid)` | gid |  |  |
| `init_agents(self)` | *(none)* |  |  |
| `init_agents_and_graph(self, social_graph)` | social_graph |  |  |
| `init_social_graph(self, mode='random')` | mode |  |  |
| `init_spatial_tessellation(self, spatial_tessellation)` | spatial_tessellation |  |  |
| `make_individual_exploration_action(self, agent)` | agent |  | The agent A selects uniformly at random an UNVISITED location (i.e., in exp(A)) |
| `make_individual_return_action(self, agent)` | agent |  | The agent A makes a preferential choice selecting a VISITED location (i.e., in ret(A)) with probability proportional to the number of visits to that location. |
| `make_social_action(self, agent, mode)` | agent, mode |  | The agent A makes a social choice in the following way: 1. The agent A selects a social contact C with probability proportional to the mobility similarity between them 2. The candidate location to vi… |
| `random_weighted_choice(self, weights)` | weights |  |  |
| `store_tmp_movement(self, t, agent, loc, dT)` | t, agent, loc, dT |  |  |
| `uid_2_gid(self, uid)` | uid |  |  |
| `update_agent_movement_window(self, to)` | to |  |  |

## Module `skmob.models.gravity`

### `skmob.models.gravity` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `ci(i, number_locs)` | i, number_locs |  | The multinomial fit is a poisson fit with `number_locs` more parameters needed to implement the normalization constraints: i.e. the poisson variables in each of the `number_locs` origin location must… |
| `compute_distance_matrix(spatial_tessellation, origins)` | **spatial_tessellation** (*GeoDataFrame*): the spatial tessellation.<br>**origins** (*list*): indexes of the locations of origin. | *distance_matrix*: numpy array with distances between locations in `origins` and all locations in `spatial_tessellation` | Compute the matrix of distances between origin locations and all other locations. |
| `exponential_deterrence_func(x, R)` | x, R |  | Exponential deterrence function |
| `powerlaw_deterrence_func(x, exponent)` | x, exponent |  | Power law deterrence function |

### `skmob.models.gravity.Gravity`

Gravity model. The Gravity model of human migration. In its original formulation, the probability :math:`T_{ij}` of moving from a location :math:`i` to location :math:`j` is defined as [Z1946]_: .. math:: T_{ij} \propto \frac{P_i P_j}{r_{ij}} where :math:`P_i` and :math:`P_j` are the population of …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, deterrence_func_type='power_law', deterrence_func_args=[-2.0], origin_exp=1.0, destination_exp=1.0, gravity_type='singly constrained', name='Gravity model')` | deterrence_func_type, deterrence_func_args, origin_exp, destination_exp, gravity_type, name |  | Initialize self.  See help(type(self)) for accurate signature. |
| `fit(self, flow_df, relevance_column='relevance')` | **flow_df** (*FlowDataFrame*): the real flows on the spatial tessellation.<br>**relevance_column** (*str, optional*): the column in the spatial tessellation with the relevance of the location. The default is constants.RELEVANCE. References ---------- .. [FM1982] Flowerdew, R. … |  | Fit the parameters of the Gravity model to the flows provided in input, using a Generalized Linear Model (GLM) with a Poisson regression [FM1982]_. |
| `generate(self, spatial_tessellation, tile_id_column='tile_ID', tot_outflows_column='tot_outflow', relevance_column='relevance', out_format='flows')` | **spatial_tessellation** (*GeoDataFrame*): the spatial tessellation on which to run the simulation.<br>**tile_id_column** (*str, optional*): the column in `spatial_tessellation` of the location identifier. The default is `constants.TILE_ID`.<br>**tot_outflows_column** (*str, optional*): the column in `spatial_tessellation` with the outflow of the location. The default is `constants.TOT_OUTFLOW`.<br>**relevance_column** (*str, optional*): the column in `spatial_tessellation` with the relevance of the location. The default is `constants.RELEVANCE`.<br>**out_format** (*str, optional*): the format of the generated flows. Possible values are "flows" (average flow between two locations), "flows_sample" (random sample of flows), and "probabilitie… | *FlowDataFrame*: the flows generated by the Gravity model. | Start the simulation of the Gravity model. |

## Module `skmob.models.markov_diary_generator`


### `skmob.models.markov_diary_generator.MarkovDiaryGenerator`

Markov Diary Learner and Generator. A diary generator :math:`G` produces a mobility diary, :math:`D(t)`, containing the sequence of trips made by an agent during a time period divided in time slots of :math:`t` seconds. For example, :math:`G(3600)` and :math:`G(60)` produce mobility diaries with te…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='Markov diary')` | name |  | Initialize self.  See help(type(self)) for accurate signature. |
| `fit(self, traj, n_individuals, lid='location')` | **traj** (*TrajDataFrame*): the trajectories of the individuals.<br>**n_individuals** (*int*): the number of individuals in the TrajDataFrame to consider.<br>**lid** (*string, optional*): the name of the column containing the identifier of the location. The default is "location". |  | Train the markov mobility diary from real trajectories. |
| `generate(self, diary_length, start_date, random_state=None)` | **diary_length** (*int*): the length of the diary in hours.<br>**start_date** (*datetime*): the starting date of the generation. | *pandas DataFrame*: the generated mobility diary. | Start the generation of the mobility diary. |

## Module `skmob.models.radiation`


### `skmob.models.radiation.Radiation`

Radiation model. The radiation model for human migration. The radiation model assumes that the choice of a traveler's destination consists of two steps. First, each opportunity in every location is assigned a fitness represented by a number :math:`z`, chosen from some distribution :math:`P(z)` whos…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='Radiation model')` | name |  | Initialize self.  See help(type(self)) for accurate signature. |
| `generate(self, spatial_tessellation, tile_id_column='tile_ID', tot_outflows_column='tot_outflow', relevance_column='relevance', out_format='flows')` | **spatial_tessellation** (*GeoDataFrame*): the spatial tessellation on which to perform the simulation.<br>**tile_id_column** (*str, optional*): the column in `spatial_tessellation` of the location identifier. The default is `constants.TILE_ID`.<br>**tot_outflows_column** (*str, optional*): the column in `spatial_tessellation` with the outflow of the location. The default is `constants.TOT_OUTFLOW`.<br>**relevance_column** (*str, optional*): the column in `spatial_tessellation` with the relevance of the location. The default is `constants.RELEVANCE`.<br>**out_format** (*str, optional*): the format of the generated flows. Possible values are: "flows" (average flow between two locations), "flows_sample" (random sample of flows), and "probabiliti… | *FlowDataFrame*: the fluxes generated by the Radiation model. | Start the simulation of the Radiation model. |

## Module `skmob.models.sts_epr`


### `skmob.models.sts_epr.STS_epr`

STS-EPR model. The STS-EPR (Spatial, Temporal and Social EPR model) model of individual human mobility consists of the following mechanisms [CRP2020]_: **Action selection**. With probability :math:`P_{exp}=\rho S^{-\gamma}`, where :math:`S` is the number of distinct locations previously visited by …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, name='STS-EPR', rho=0.6, gamma=0.21, alpha=0.2)` | name, rho, gamma, alpha |  | Initialize self.  See help(type(self)) for accurate signature. |
| `action_correction_diary(self, agent, choice)` | agent, choice |  | The implementation of the action-correction phase, executed by an agent if the location selection phase does not allow movements in any location |
| `assign_starting_location(self, mode='uniform')` | mode |  |  |
| `compute_distance_matrix(self)` | *(none)* |  |  |
| `compute_mobility_similarity(self)` | *(none)* |  |  |
| `compute_od_row(self, row)` | row |  |  |
| `confirm_action(self, agent, location_id)` | agent, location_id |  |  |
| `cosine_similarity(self, x, y)` | x, y |  | Cosine Similarity (x,y) = <x,y>/(\|\|x\|\|*\|\|y\|\|) |
| `distance_earth_km(self, src, dest)` | src, dest |  |  |
| `generate(self, start_date, end_date, spatial_tessellation, diary_generator, social_graph='random', n_agents=500, rsl=False, distance_matrix=None, relevance_column=None, min_relevance=0.1, dt_update_mobSim=168, indipendency_window=0.5, random_state=None, log_file=None, verbose=0, show_progress=False)` | **start_date** (*datetime*): the starting date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**end_date** (*datetime*): the ending date of the simulation, in "YYY/mm/dd HH:MM:SS" format.<br>**spatial_tessellation** (*pandas DataFrame or geopandas GeoDataFrame*): the spatial tessellation, i.e., a division of the territory in locations.<br>**diary_generator** (*MarkovDiaryGenerator*): the diary generator to use for generating the mobility diary [PS2018]_.<br>**social_graph** (*"random" or an edge list*): the social graph describing the sociality of the agents. The default is "random".<br>**n_agents** (*int, optional*): the number of agents to generate. If `social_graph` is "random", `n_agents` are initialized and connected, otherwise the number of agents is inferred from the …<br>**rsl** (*bool, optional*): if Truen the probability :math:`p(i)` for an agent of being assigned to a starting physical location :math:`i` is proportional to the relevance of location :ma…<br>**distance_matrix** (*numpy array or None, optional*): the origin destination matrix to use for deciding the movements of the agent. If None, it is computed “on the fly” during the simulation. The default is None.<br>**relevance_column** (*str, optional*): the name of the column in spatial_tessellation to use as relevance variable. The default is “relevance”.<br>**min_relevance** (*float, optional*): the value in which to map the null relevance. The default is 0.1.<br>**random_state** (*int or None, optional*): if int, it is the seed used by the random number generator; if None, the random number generator is the RandomState instance used by np.random and random.rando…<br>**dt_update_mobSim** (*float, optional*): the time interval (in hours) that specifies how often to update the weights of the social graph. The default is 24*7=168 (one week).<br>**indipendency_window** (*float, optional*): the time window (in hours) that must elapse before an agent's movements can affect the movements of other agents in the simulation. The default is 0.5.<br>**log_file** (*str or None, optional*): the name of the file where to write a log of the execution of the model. The logfile will contain all decisions made by the model. The default is None.<br>**verbose** (*int, optional*): the verbosity level of the model relative to the standard output. If `verbose` is equal to 2 the initialization info and the decisions made by the model are pr…<br>**show_progress** (*boolean, optional*): if True, show a progress bar. The default is False. | *TrajDataFrame*: the synthetic trajectories generated by the model | Start the simulation of a set of agents at time `start_date` till time `end_date`. |
| `get_current_abstract_location_from_diary(self, agent)` | agent |  |  |
| `gid_2_uid(self, gid)` | gid |  |  |
| `init_agents(self)` | *(none)* |  |  |
| `init_agents_and_graph(self, social_graph)` | social_graph |  |  |
| `init_mobility_diaries(self, hours, start_date)` | hours, start_date |  |  |
| `init_social_graph(self, mode='random')` | mode |  |  |
| `init_spatial_tessellation(self, spatial_tessellation, relevance_column, min_relevance)` | spatial_tessellation, relevance_column, min_relevance |  |  |
| `make_individual_exploration_action(self, agent)` | agent |  | The agent A, current at location i selects an UNVISITED location (i.e., in exp(A)) j with probability proportional to (r_i * r_j)/ d_ij^2 |
| `make_individual_return_action(self, agent)` | agent |  | The agent A makes a preferential choice selecting a VISITED location (i.e., in ret(A)) with probability proportional to the number of visits to that location. |
| `make_social_action(self, agent, mode)` | agent, mode |  | The agent A makes a social choice in the following way: 1. The agent A selects a social contact C with probability proportional to the mobility similarity between them 2. The candidate location to vi… |
| `random_weighted_choice(self, weights)` | weights |  |  |
| `store_tmp_movement(self, t, agent, loc, dT)` | t, agent, loc, dT |  |  |
| `uid_2_gid(self, uid)` | uid |  |  |
| `update_agent_movement_window(self, to)` | to |  |  |

## Module `skmob.preprocessing.clustering`

### `skmob.preprocessing.clustering` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `cluster(tdf, cluster_radius_km=0.1, min_samples=1)` | **tdf** (*TrajDataFrame*): the input TrajDataFrame that should contain the stops, i.e., the output of a `preprocessing.detection` function.<br>**cluster_radius_km** (*float, optional*): the parameter `eps` of the function sklearn.cluster.DBSCAN, in kilometers. The default is `0.1`.<br>**min_samples** (*int, optional*): the parameter `min_samples` of the function sklearn.cluster.DBSCAN indicating the minimum number of stops to form a cluster. The default is `1`. | *TrajDataFrame*: a TrajDataFrame with the additional column 'cluster' containing the cluster labels. The stops that belong to the same cluster have the same label. The labels a… | Clustering of locations. Cluster the stops of each individual in a TrajDataFrame. The stops correspond to visits to the same location at different times, based on spatial proximity [RT2004]_. The clu… |
| `group_by_label(X, labels)` | X, labels |  | return a dictionary 'l2x' in which the elements 'x' of list 'X' are grouped according to 'labels' |

## Module `skmob.preprocessing.compression`

### `skmob.preprocessing.compression` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `compress(tdf, spatial_radius_km=0.2)` | **tdf** (*TrajDataFrame*): the input trajectories of the individuals.<br>**spatial_radius_km** (*float, optional*): the minimum distance (in km) between consecutive points of the compressed trajectory. The default is `0.2`. | *TrajDataFrame*: the compressed TrajDataFrame. Examples -------- >>> import skmob >>> import pandas as pd >>> from skmob.preprocessing import compression >>> # read the traject… | Trajectory compression. Reduce the number of points in a trajectory for each individual in a TrajDataFrame. All points within a radius of `spatial_radius_km` kilometers from a given initial point are… |

## Module `skmob.preprocessing.detection`

### `skmob.preprocessing.detection` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `stay_locations(tdf, stop_radius_factor=0.5, minutes_for_a_stop=20.0, spatial_radius_km=0.2, leaving_time=True, no_data_for_minutes=1000000000000.0, min_speed_kmh=None)` | **tdf** (*TrajDataFrame*): the input trajectories of the individuals.<br>**stop_radius_factor** (*float, optional*): if argument `spatial_radius_km` is `None`, the spatial_radius used is the value specified in the TrajDataFrame properties ("spatial_radius_km" assigned by a `p…<br>**minutes_for_a_stop** (*float, optional*): the minimum stop duration, in minutes. The default is `20.0`.<br>**spatial_radius_km** (*float or None, optional*): the radius of the ball enclosing all trajectory points within the stop location. The default is `0.2`.<br>**leaving_time** (*boolean, optional*): if `True`, a new column 'leaving_datetime' is added with the departure time from the stop location. The default is `True`.<br>**no_data_for_minutes** (*float, optional*): if the number of minutes between two consecutive points is larger than `no_data_for_minutes`, then this is interpreted as missing data and does not count as a …<br>**min_speed_kmh** (*float or None, optional*): if not `None`, remove the points at the end of a stop if their speed is larger than `min_speed_kmh` km/h. The default is `None`. | *TrajDataFrame*: a TrajDataFrame with the coordinates (latitude, longitude) of the stop locations. Examples -------- >>> import skmob >>> import pandas as pd >>> from skmob.pre… | Stops detection. Detect the stay locations (or stops) for each individual in a TrajDataFrame. A stop is detected when the individual spends at least `minutes_for_a_stop` minutes within a distance `st… |

## Module `skmob.preprocessing.filtering`

### `skmob.preprocessing.filtering` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `filter(tdf, max_speed_kmh=500.0, include_loops=False, speed_kmh=5.0, max_loop=6, ratio_max=0.25)` | **tdf** (*TrajDataFrame*): the trajectories of the individuals.<br>**max_speed_kmh** (*float, optional*): delete a trajectory point if the speed (in km/h) from the previous point is higher than `max_speed_kmh`. The default is `500.0`.<br>**include_loops** (*boolean, optional*): If `True`, trajectory points belonging to short and fast "loops" are removed. Specifically, points are removed if within the next `max_loop` points the individ…<br>**speed** (*float, optional*): the default is 5km/h (walking speed).<br>**max_loop** (*int, optional*): the default is `6`.<br>**ratio_max** (*float, optional*): the default is `0.25`. | *TrajDataFrame*: the TrajDataFrame without the trajectory points that have been filtered out. Warnings -------- if `include_loops` is `True`, the filter is very slow. Use only … | Trajectory filtering. For each individual in a TrajDataFrame, filter out the trajectory points that are considered noise or outliers [Z2015]_. |

## Module `skmob.privacy.attacks`

### `skmob.privacy.attacks` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `date_time_precision(dt, precision)` | dt, precision |  |  |
| `frequency_vector(trajectory)` | trajectory |  |  |
| `probability_vector(trajectory)` | trajectory |  |  |

### `skmob.privacy.attacks.Attack`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length)` | knowledge_length |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | traj, targets, force_instances, show_progress |  |  |

### `skmob.privacy.attacks.HomeWorkAttack` (extends `Attack`)

Home And Work Attack In a home and work attack the adversary knows the coordinates of the two locations most frequently visited by an individual, and matches them against frequency vectors. A frequency vector is an aggregation on trajectory data showing the unique locations visited by an individual…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length=1)` | knowledge_length |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationAttack` (extends `Attack`)

Location Attack In a location attack the adversary knows the coordinates of the locations visited by an individual and matches them against trajectories.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length)` | knowledge_length |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationFrequencyAttack` (extends `Attack`)

Location Frequency Attack In a location frequency attack the adversary knows the coordinates of the unique locations visited by an individual and the frequency with which he visited them, and matches them against frequency vectors. A frequency vector, is an aggregation on trajectory data showing th…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length, tolerance=0.0)` | knowledge_length, tolerance |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationProbabilityAttack` (extends `Attack`)

Location Probability Attack In a location probability attack the adversary knows the coordinates of the unique locations visited by an individual and the probability with which he visited them, and matches them against probability vectors. A probability vector, is an aggregation on trajectory data …

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length, tolerance=0.0)` | knowledge_length, tolerance |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationProportionAttack` (extends `Attack`)

Location Proportion Attack In a location proportion attack the adversary knows the coordinates of the unique locations visited by an individual and the relative proportions between their frequencies of visit, and matches them against frequency vectors. A frequency vector is an aggregation on trajec…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length, tolerance=0.0)` | knowledge_length, tolerance |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationSequenceAttack` (extends `Attack`)

Location Sequence Attack In a location sequence attack the adversary knows the coordinates of locations visited by an individual and the order in which they were visited and matches them against trajectories.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length)` | knowledge_length |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.LocationTimeAttack` (extends `Attack`)

Location Time Attack In a location time attack the adversary knows the coordinates of locations visited by an individual and the time in which they were visited and matches them against trajectories. The precision at which to consider the temporal information can also be specified.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length, time_precision='Hour')` | knowledge_length, time_precision |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

### `skmob.privacy.attacks.UniqueLocationAttack` (extends `Attack`)

Unique Location Attack In a unique location attack the adversary knows the coordinates of unique locations visited by an individual, and matches them against frequency vectors. A frequency vector, is an aggregation on trajectory data showing the unique locations visited by an individual and the fre…

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, knowledge_length)` | knowledge_length |  | Initialize self.  See help(type(self)) for accurate signature. |
| `assess_risk(self, traj, targets=None, force_instances=False, show_progress=False)` | **traj** (*TrajectoryDataFrame*): the dataframe on which to assess privacy risk.<br>**targets** (*TrajectoryDataFrame or list, optional*): the users_id target of the attack.  They must be compatible with the trajectory data. Default values is None in which case risk is computed on all users in tra…<br>**force_instances** (*boolean, optional*): if True, returns all possible instances of background knowledge with their respective probability of reidentification. The defaul is `False`.<br>**show_progress** (*boolean, optional*): if True, shows the progress of the computation. The defaul is `False`. | *DataFrame*: a DataFrame with the privacy risk for each user, in the form (user_id, risk). | Assess privacy risk for a TrajectoryDataFrame. An attack must implement an assessing strategy. This could involve some preprocessing, for example transforming the original data, and calls to the risk… |

## Module `skmob.tessellation.tilers`


### `skmob.tessellation.tilers.H3TessellationTiler` (extends `TessellationTiler`)

Helper class that provides a standard way to create an ABC using inheritance.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize self.  See help(type(self)) for accurate signature. |

### `skmob.tessellation.tilers.SquaredTessellationTiler` (extends `TessellationTiler`)

Helper class that provides a standard way to create an ABC using inheritance.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize self.  See help(type(self)) for accurate signature. |

### `skmob.tessellation.tilers.TessellationTiler` (extends `ABC`)

Helper class that provides a standard way to create an ABC using inheritance.


### `skmob.tessellation.tilers.TessellationTilers`

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize self.  See help(type(self)) for accurate signature. |
| `create(self, key, **kwargs)` | key, kwargs |  |  |
| `get(self, service_id, **kwargs)` | service_id, kwargs |  |  |
| `register_tiler(self, key, tiler)` | key, tiler |  |  |

### `skmob.tessellation.tilers.VoronoiTessellationTiler` (extends `TessellationTiler`)

Helper class that provides a standard way to create an ABC using inheritance.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self)` | *(none)* |  | Initialize self.  See help(type(self)) for accurate signature. |

## Module `skmob.utils.gislib`

### `skmob.utils.gislib` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `DMSToDecimal(degrees, minutes, seconds)` | degrees, minutes, seconds |  | Convert a value from decimal (float) to degree,minute,second tuple |
| `getCoordinatesForDistance(originlat, originlon, distance, units='km')` | originlat, originlon, distance, units |  | return longitude & latitude values that, when added to & subtraced from origin longitude & latitude, form a cross / 'plus sign' whose ends are a given distance from the origin |

## Module `skmob.utils.utils`

### `skmob.utils.utils` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `assign_crs(shape, crs)` | shape, crs |  |  |
| `bbox_from_area(area, bbox_side_len=500, crs=None)` | area, bbox_side_len, crs |  |  |
| `bbox_from_name(query, which_osm_result=0, crs=None)` | **query** (*string or dict*): query string or structured query dict to geocode/download<br>**which_osm_result** (*int*): number of result to return (`which_osm_result=-1` to return all results) | *GeoDataFrame*: Example ------- gdf = gdf_from_string("Florence, Italy") | Create a GeoDataFrame from a single place name query. (adapted from https://github.com/gboeing/osmnx) |
| `bbox_from_points(points, crs=None)` | points, crs |  |  |
| `diff_seconds(t_0, t_1)` | t_0, t_1 |  |  |
| `get_columns(data)` | data |  |  |
| `get_geom_centroid(geom, return_lat_lng=False)` | geom, return_lat_lng |  | Compute the centroid of a Polygon or Multipolygon. :param geom: shapely Polygon or Multipolygon geometry, Polygon or Multipolygon, whose centroid will be computed. :param return_lat_lng: bool if `Tru… |
| `group_df_by_time(tdf, freq_str='1D', offset_value=0, offset_unit='hours', add_starting_location=False, dtformat='%Y-%m-%d %H:%M:%S')` | tdf, freq_str, offset_value, offset_unit, add_starting_location, dtformat |  | Split a `TrajDataFrame` into subtrajectories of fixed temporal length (`freq_str`). :param tdf: TrajDataFrame `TrajDataFrame` to split. :param freq_str: str `freq` parameter of `pd.date_range`. defau… |
| `is_multi_trajectory(data)` | data |  |  |
| `is_multi_user(data)` | data |  |  |
| `nearest(origin, tessellation, col)` | origin, tessellation, col |  | Brute force approach to find, for each point in a geodataframe, the nearest point into another geodataframe. It returns a Pandas Series containing the value in col for each matching row. :param origi… |
| `setattrpandas(df, name, value)` | df, name, value |  |  |
| `silentremove(filename)` | filename |  |  |
| `to_dataframe(data, columns)` | data, columns |  |  |
| `to_geodataframe(df, keep=False, latitude='lat', longitude='lng', crs=<Geographic 2D CRS: EPSG:4326>
Name: WGS 84
Axis Info [ellipsoidal]:
- Lat[north]: Geodetic latitude (degree)
- Lon[east]: Geodetic longitude (degree)
Area of Use:
- name: World.
- bounds: (-180.0, -90.0, 180.0, 90.0)
Datum: World Geodetic System 1984 ensemble
- Ellipsoid: WGS 84
- Prime Meridian: Greenwich
)` | df, keep, latitude, longitude, crs |  |  |
| `to_matrix(data, columns=None)` | data, columns |  |  |

---
*Coverage: 78 functions, 29 classes, 108 methods documented.*
