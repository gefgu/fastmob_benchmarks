# HuMobi: API Coverage

Auto-generated from the installed package (`humobi==0.1.17`, see `requirements.txt` — requires the `pandas<2`/`numpy<2` pins noted in `README.md`) via introspection (function signatures + parsed docstrings). Only public, library-defined functions/classes are listed (inherited pandas/GeoDataFrame/etc. methods are excluded unless overridden).

`humobi.models` and `humobi.tests` were excluded — `models` is explicitly marked `__pdoc__ = {'models': False}` by the library itself (per its own README, next-location prediction models are still WIP/not fully functioning).

## Conventions

Almost everything operates on `humobi.structures.trajectory.TrajectoriesFrame`, a pandas-DataFrame subclass with a `(user_id, datetime)` MultiIndex and a `geometry` column (GeoPandas-style), built via `TrajectoriesFrame(data, {...})`. Many measures (e.g. `num_of_distinct_locations`) expect a `labels` column, meaning the frame must already be run through stop-detection/clustering preprocessing first — raw lat/lon points alone aren't enough for those. `jump_lengths` and similar geometry-only measures work directly on raw points. Outputs are typically a `pandas.Series`/`DataFrame` indexed by `user_id` (one row/value per user) or a per-record column added to the frame.

Regenerate with (from this directory):
```bash
.venv/bin/python ../scripts/gen_api_doc.py humobi API_COVERAGE.md "HuMobi" --skip-modules "humobi.tests,humobi.models"
```


## Module `humobi.measures.collective`

### `humobi.measures.collective` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `convert_to_distribution(gs, bin_size=None, num_of_classes=None)` | **gs** (*GeoSeries with a statistic*)<br>**bin_size** (*size of a bin for histogram (if used, num_of_classes cannot be determined)*)<br>**num_of_classes** (*number of groups in histogram (if used, bin_size cannot be determined)*) | A Series with distribution of desired parameters. Bins are indicated as index. | Converts statistics from Series into a distribution |
| `dist_travelling_distance(trajectories_frame, bin_size=None, n_bins=20)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**bin_size** (*default = None*): size of a bin for histogram (if used, num_of_classes cannot be determined)<br>**n_bins** (*default = 20*): number of groups in histogram (if used, bin_size cannot be determined) | Traveling distances for each user | Calculates the distribution of travelling distances for each user |
| `flows(trajectories_frame, flows_type='all')` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**flows_type** (*Type of flows to be counted (possible values: 'all', 'incoming', 'outgoing') (default = 'all')*) | a DataFrame with flows grouped by cells of aggregation grid | Calculates the number of flows for each aggregation cell. All flows, only incoming or only outgoing flows can be counted. |
| `jump_lengths(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with jump lengths between consecutive records | Calculates jump lengths between each step in the trajectory |
| `next_location_sequence(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | converted TrajectoriesFrame | Converts TrajectoriesFrame to the next location sequence |

## Module `humobi.measures.individual`

### `humobi.measures.individual` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `center_of_mass(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a GeoSeries with centers of mass of each user's trajectory | Calculates a center of mass for each user's trajectory |
| `distinct_locations_over_time(trajectories_frame, resolution='1H', reaggregate=False)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**resolution** (*determines the time unit for the metric*)<br>**reaggregate** (*if true, data are first reagregated to given time unit*) | a Series with the number of unique locations visited up to each time step in the movement trajectory | Calculates the number of distinct location visited in the movement trajectory over time. |
| `fano_inequality(distinct_locations, entropy)` | distinct_locations, entropy |  | Implementation of the Fano's inequality. Algorithm solves it and returns the solution. :param distinct_locations: :param entropy: :return: |
| `get_diags(a)` | **a** (*numpy array to process*) | a list of diagonals | Extracts all the diagonals from the matrix. |
| `global_alignment(train_frame, test_frame)` | **train_frame** (*TrajectoriesFrame class object with the training data*)<br>**test_frame** (*TrajectoriesFrame class object with the test data*) | a Series with global alginment metric values for each user | Calculates the global alignment metric proposed in the paper Smolak et al. (2022) through the application of the Needleman-Wunsch algorithm on sequences for pairwise matching. Returns normalised valu… |
| `groupwise_expansion(gs)` | **gs** (*GeoSeries*) | averaged GeoSeries | Calculates expanding mean for each group of GeoSeries |
| `groupwise_normalise(gs)` | **gs** (*GeoSeries*) | normalised GeoSeries | Normalises each group of GeoSeries |
| `iterative_global_alignment(train_frame, test_frame)` | **train_frame** (*TrajectoriesFrame class object with the training data*)<br>**test_frame** (*TrajectoriesFrame class object with the test data*) | a Series with global alignment metric values for each user | Calculates the iterative global alignment metric proposed in the paper Smolak et al. (2022) through the application of the Needleman-Wunsch algorithm on sequences for pairwise matching with the itera… |
| `matchfinder(gs, gpu=True)` | gs, gpu |  | Finds the shortest not repeating sequences according to the Lempel-Ziv algorithm :param gs: symbol series :return: the length of the shortest non-repeating subsequences at each step of sequence |
| `mean_square_displacement(trajectories_frame, from_center=False, time_evolution=True, reference_locs=None)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**from_center** (*If true, displacement is calculated from the trajectory ceneter, if false - from the first point*)<br>**time_evolution** (*If true, mean square displacements are calculated over time*)<br>**reference_locs** (*allows to give reference locations for each trajectory explicitly*) | a Series with mean square displacements for each user | Calculates mean square displacements for each user. Optionally uses time steps to express their growth. |
| `moving_average(a, n=2)` | a, n |  | Implements fast moving average :param a: input data array :param n: window size :return: processed data array |
| `nonzero_trips(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with a count of nonzero trips for each user | Counts all trips that had distance larger than 0. |
| `normalize_chain(dicto)` | **dicto** (*dictionary to ..*) | ..d dictionary | Normalizes dictionary values. Used for the Markov Chain normalization. |
| `num_of_distinct_locations(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with the number of unique locations for each user | Returns a number of distinct location in the trajectory. First looks for 'labels' column. |
| `radius_of_gyration(trajectories_frame, time_evolution=True)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**time_evolution** (*If true, radii of gyration are calculated over time*) | a Series with radii of gyration for each user | Calculates radii of gyration for each user. Optionally uses time steps to express their growth. |
| `random_entropy(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with random entropies for each user | Calculates random entropy for each user in TrajectoriesFrame |
| `random_predictability(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with random entropy and predictability for each user | Calculates random entropy and predictability. |
| `real_entropy(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with actual entropies for each user | Calculates an actual entropy for each user in TrajectoriesFrame |
| `real_predictability(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with actual entropy and predictability for each user | Calculates actual entropy and predictability. |
| `regularity(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with regularity values for each user | Calculates the regularity according to Teixeira et al. (2019) as the ratio of sequence lenght and the number of unique symbols |
| `repeatability_dense(train_frame, test_frame)` | **train_frame** (*TrajectoriesFrame class object with the training data*)<br>**test_frame** (*TrajectoriesFrame class object with the test data*) | a Series with dense repeatability values for each user | Calculates the dense repeatability metric proposed in the paper Smolak et al. (2022) as the number of transitions repeating in two sequences in the same order. Matched transitions cannot be separated… |
| `repeatability_equally_sparse(train_frame, test_frame)` | **train_frame** (*TrajectoriesFrame class object with the training data*)<br>**test_frame** (*TrajectoriesFrame class object with the test data*) | a Series with equally sparse repeatability values for each user | Calculates the equally sparse repeatability metric proposed in the paper Smolak et al. (2022) as the number of transitions repeating in two sequences in the same order. Matched transitions can be sep… |
| `repeatability_sparse(train_frame, test_frame)` | **train_frame** (*TrajectoriesFrame class object with the training data*)<br>**test_frame** (*TrajectoriesFrame class object with the test data*) | a Series with sparse repeatability values for each user | Calculates the sparse repeatability metric proposed in the paper Smolak et al. (2022) as the number of transitions repeating in two sequences in the same order. Matched transitions can be separated b… |
| `resolution_to_points(r, c_max, c_min)` | r, c_max, c_min |  | Calculates how many points are needed to divide range for given resolution :param r: resolution :param c_max: maximum value :param c_min: minimum value :return: the number of points |
| `return_time(trajectories_frame, time_unit='h', by_place=False)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**time_unit** (*time unit in which return times will be expressed*)<br>**by_place** (*If true, return times are expressed for each place globally*) | a Series with return times | Calculates return times for each unique location in each user's trajectory. |
| `self_transitions(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*): Retruns a Series with the number of self transitions for each user |  | Calculates the number of self transitions for each user |
| `stationarity(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with stationarity values for each user | Calculates the stationarity according to Teixeira et al. (2019) as the average stay length in the location. |
| `to_labels(trajectories_frame)` | trajectories_frame |  | Adds labels column based on repeating geometries or coordinates :param trajectories_frame: TrajectoriesFrame object class :return: TrajectoriesFrame with labels column |
| `unc_entropy(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with uncorrelated entropies for each user | Calculates uncorrelated entropy for each user in TrajectoriesFrame |
| `unc_predictability(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with uncorrelated entropy and predictability for each user | Calculates uncorrelated entropy and predictability. |
| `visitation_frequency(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | a Series with the visitation frequency for each user and for each location. Sorted descendingly. | Calculates visitiation frequency for each user in the TrajectoriesFrame. |
| `waiting_times(trajectories_frame, time_unit='h')` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**time_unit** (*time unit in which waiting times will be expressed*) | A series with waiting times for each transition for each user | Calculates waiting times for each transition in TrajectoriesFrame |

## Module `humobi.misc.create_grid`

### `humobi.misc.create_grid` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `create_grid(trajectories_frame, resolution)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**resolution** (*grid resolution*) | A GeoDataFrame with the grid | Creates grid fitting given trajectories in TrajectoriesFrame class object. |

## Module `humobi.misc.generators`

### `humobi.misc.generators` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `deterministic_sequences_generator(users, places, repeats)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Can be a range or list to randomly choose from.*)<br>**repeats** (*The number of repeats determining the lenght of sequences. Can be a range or list to randomly choose*): from. | A DataFrame with synthetic deterministic sequences. | Generates synthetic frame wtih deterministic sequences. |
| `exploratory_sequences_generator(users, places)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Also determine the legnth of the sequence.*): Can be a range or list to randomly choose from. | A DataFrame with synthetic exploratory sequences. | Generates synthetic frame wtih exploratory sequences, where each next symbol is previously unseen. |
| `markovian_sequences_generator(users, places, length, prob)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Can be a range or list to randomly choose from.*)<br>**length** (*The length of sequences. Can be a range or list to randomly choose from.*)<br>**prob** (*The $p$ value determining the probability of generator following the deterministic sequence.*): Can be a range or list to randomly choose from. | A DataFrame with synthetic Markovian sequences. | Generates synthetic frame wtih Markovian sequences. |
| `non_stationary_sequences_generator(users, places, states, length)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Can be a range or list to randomly choose from.*)<br>**states** (*The number of states with different generation routine. Can be a range or list to randomly choose*): from.<br>**length** (*The length of sequences. Can be a range or list to randomly choose from.*) | A DataFrame with synthetic non-stationary sequences. | Generates synthetic frame wtih non-stationary sequences. The algorithms chooses between states, each with different generation routine. |
| `random_sequences_generator(users, places, length)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Can be a range or list to randomly choose from.*)<br>**length** (*The length of sequences. Can be a range or list to randomly choose from.*) | A DataFrame with synthetic random sequences. | Generates synthetic frame wtih random sequences. |
| `self_transitions_sequences_generator(users, places, length)` | **users** (*The number of users (sequences) to generate.*)<br>**places** (*The number of unique places (symbols) to choose from. Can be a range or list to randomly choose from.*)<br>**length** (*The length of sequences. Can be a range or list to randomly choose from.*) | A DataFrame with synthetic self-transitions sequences. | Generates synthetic frame wtih self-transitions sequences. The number of self-transtions repeating after each other is determined by the number of symbols and the legnth of the sequence. |

## Module `humobi.predictors.deep`

### `humobi.predictors.deep` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `gen(x_data, n_splits)` | **x_data** (*DataFrame of data for learning*)<br>**n_splits** (*the number of splits*) | training and testing datasets | Generates data for learning. |
| `loss(labels, logits)` | **labels** (*ground truth values*)<br>**logits** (*predictions encoded as probability distribution*) | loss values | The loss function - categorical crossentropy. |
| `split_input_target(chunk)` | **chunk** (*chunk to split*) | split data | Splits data into chunks of inputs and target values. |

### `humobi.predictors.deep.DeepPred`

Deep-learning based sequence prediction model

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, model, data, test_size=0.2, folds=5, window_size=2, batch_size=1, embedding_dim=1024, rnn_units=1024)` | model, data, test_size, folds, window_size, batch_size, embedding_dim, rnn_units |  | Class initialisation. Runs data preparation - slicing into training and test sets. |
| `learn_predict(self)` | *(none)* |  | Trains the network and makes prediction on the test set. The prediction is given a fixed temperature = 0.1, you can change it here. The higher the more random are predictions. However, small temperat… |

### `humobi.predictors.deep.GRUModel` (extends `Model`)

GRU Model (1 GRU layer + embedding + dropout layer)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, vocab_size, embedding_dim, rnn_units, dropout, batch_size)` | vocab_size, embedding_dim, rnn_units, dropout, batch_size |  | Initialize self.  See help(type(self)) for accurate signature. |
| `call(self, inputs, states=None, return_state=False, training=False)` | **inputs** (*Input vectors*)<br>**states** (*Initial states. If none, no initial state is set.*)<br>**return_state** (*default = False*): Boolean. Whether to return the last state in addition to the output.<br>**training** (*default = False*): Boolean. Indicating whether the layer should behave in training mode or in inference mode | The GRU network | Constructs the network for training. |

### `humobi.predictors.deep.GRUModel2` (extends `Model`)

GRU Model (2 GRU layers + embedding + dropout layer)

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, vocab_size, embedding_dim, rnn_units, dropout, batch_size, window_size)` | vocab_size, embedding_dim, rnn_units, dropout, batch_size, window_size |  | Layer structure. |
| `call(self, inputs, states=None, return_state=False, training=False)` | **inputs** (*Input vectors*)<br>**states** (*Initial states. If none, no initial state is set.*)<br>**return_state** (*default = False*): Boolean. Whether to return the last state in addition to the output.<br>**training** (*default = False*): Boolean. Indicating whether the layer should behave in training mode or in inference mode | The GRU network | Constructs the network for training. |

## Module `humobi.predictors.markov`

### `humobi.predictors.markov` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `build_single(sequence, state_size, state)` | sequence, state_size, state |  | A small temporary model for lower order Markov Chains called during prediction when previously unseen state is encountered. :param sequence: Sequence to learn :param state_size: Order of the Markov C… |
| `normalize_chain(dicto)` | dicto |  | Normalizes dictionary values. Used for the Markov Chain normalization. :param dicto: dictionary to normalize :return: normalized dictionary |

### `humobi.predictors.markov.MarkovChain`

Markov Chain class. :param sequence: Sequence which is used for chain building :param state_size: The order of the Markov Chain

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, sequence, state_size)` | sequence, state_size |  | Class initialization. Calls chain building (learning). |
| `build(self)` | *(none)* |  | Builds the Markov Chain. Returned model is not normalized as it is normalized during prediction. :return: Markov Model |
| `move(self, state)` | state |  | Predict the next symbol based on the given state. :param state: The state from which the Markov Chain will make prediction :return: Predicted symbol |
| `move_from_build(self, horizon, update=False)` | horizon, update |  | Predict the next symbols based on the last seen state during training :param horizon: How many symbols to predict :param update: Whether the model should be updated by the new predictions (not recomm… |

## Module `humobi.predictors.sparse`


### `humobi.predictors.sparse.Sparse`

Sparse predictor

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, sequence)` | sequence |  | Initialize self.  See help(type(self)) for accurate signature. |
| `build(self)` | *(none)* |  |  |
| `predict(self, context)` | context |  |  |

## Module `humobi.predictors.wrapper`

### `humobi.predictors.wrapper` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `iterate_random_values(S, n_check)` | **S** (*The dictionary of items*)<br>**n_check** (*Size of combination*) | A random combination | Takes a random combination of items of a given size. |
| `markov_wrapper(trajectories_frame, test_size=0.2, state_size=2, update=False, online=True)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**test_size** (*The training set size.*)<br>**state_size** (*The order of the Markov Chain*)<br>**update** (*Whether the model should update its beliefs based on own predictions*)<br>**averaged** (*Whether an averaged accuracy should be returned*)<br>**online** (*Whether the algorithm should make an online prediction (sees the last n symbols when predicting)*) | Prediction scores | The wrapper, one stop shop algorithm for the Markov Chain. Splits the data, learns the model and makes predictions on the test set. |
| `sparse_wrapper(trajectories_frame, test_size=0.2, state_size=0, update=False, averaged=True, online=False)` | trajectories_frame, test_size, state_size, update, averaged, online |  |  |
| `split(trajectories_frame, train_size, state_size)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**train_size** (*The split ratio for training set*)<br>**state_size** (*The size of a window (for a Markov Chain algorithm)*) | Split data | Simple train-test data split for a Markov Chain. |

### `humobi.predictors.wrapper.Baseline`

The baseline algorithm which assumes the next symbol be identical to the next one. Be aware that it uses information from the test set and thus, has advantage over other methods. Only test dataset is needed.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, test_data)` | test_data |  | Class initialisation. |
| `predict(self)` | *(none)* | accuracy score | Baseline prediction algorithm. This method only evaluates the accuracy of the method and do not return the predictions. Predictions are stored within the class attributes. |

### `humobi.predictors.wrapper.SKLearnPred`

This is a wrapper for classification function from sklearn library which can be used for prediction here.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, algorithm, training_data, test_data, param_dist, search_size, cv_size=3, parallel=False)` | algorithm, training_data, test_data, param_dist, search_size, cv_size, parallel |  | Class initialisation. |
| `learn(self)` | *(none)* |  | Learns the sklearn algorithm using cross-validation and passed input data. |
| `test(self)` | *(none)* |  | Implements one and final algorithm test and saves the score. |

### `humobi.predictors.wrapper.Splitter`

This is a Splitter class responsible for data preparation for shallow machine learning-based models from sklearn library.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, trajectories_frame, split_ratio, horizon=1, n_splits=1)` | trajectories_frame, split_ratio, horizon, n_splits |  | Class initialisation. Calls data splitting routine, hence after initialisation data is already prepared. |

### `humobi.predictors.wrapper.TopLoc`

This is a naive algorithm which assumes every symbol in the test dataset being the most frequently occurring symbol in the training data.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, train_data, test_data)` | train_data, test_data |  | Class initialisation. |
| `predict(self)` | *(none)* | Accuracy score | Makes the prediction and returns the score. Predictions are stored within the class. |

## Module `humobi.preprocessing.filters`

### `humobi.preprocessing.filters` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `fill_gaps(trajectories_frame, fill_method)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**fill_method** (*how to fill the data, 'ffill' - forward fill, 'bfill" - backward fill*) | Filled TrajectoriesFrame object | Filling empty TrajectoriesFrame records |
| `stop_detection(trajectories_frame, distance_condition=300, time_condition='10 min')` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**distance_condition** (*distance threshold for stop detection*)<br>**time_condition** (*time threshold for stop detection*) | TrajectoriesFrame with records indicated as stops in 'is_stop' column | Detects all stops in the TrajectoriesFrame. Uses multithreading. |

## Module `humobi.preprocessing.spatial_aggregation`


### `humobi.preprocessing.spatial_aggregation.ClusteringAggregator`

A class for spatial aggregation of movement trajectories. This one uses clustering algorithms from sklearn library.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, algorithm, **kwargs)` | **algorithm** (*Clustering algorithm from sklearn library.*)<br>****kwargs** (*Any accepted kwargs.*) |  | Class initialisation. Accepts sklearn clustering algorithms' classes and their keyword arguments. |
| `aggregate(self, trajectories_frame, drop_noise=False, centres_as_geometry=True)` | **trajectories_frame** (*TrajectoriesFrame object class*)<br>**drop_noise** (*Datermines if noise (-1 labels) should be drop*)<br>**centres_as_geometry** (*If true, centres of clusters are assigned as geometry*)<br>**Raturns**: A spatially aggregated TrajectoriesFrame |  | General function for spatial data aggregation. It assigns labels to clusters and has additional options of centers recalculation and data overwriting. |

### `humobi.preprocessing.spatial_aggregation.GridAggregation`

A class for spatial aggregation of movement trajectories. This one uses a regular grid.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, resolution=300, origin=True, x_min=None, x_max=None, y_min=None, y_max=None)` | **resolution** (*default = 300*): grid resolution<br>**origin** (*Determines if the grid should be centered to the centroid of the data*)<br>**x_min** (*minimum x value of the grid*)<br>**x_max** (*maximum x value of the grid*)<br>**y_min** (*minimum y value of the grid*)<br>**y_max** (*maximum y value of the grid*) |  | Class initialisation. Depending on what is defined, the grid fits to the given data spatial extent of in the middle of data. |
| `aggregate(self, trajectories_frame, inplace=True, parallel=False)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**inplace** (*determines if coordinates should be overwritten. If false, a new column is added.*)<br>**parallel** (*determines if should uses multithreading (default = False, because it is slower for small data)*) | A TrajectoriesFrame with aggregated geometry. | Aggregates TrajectoriesFrame object spatially. |

### `humobi.preprocessing.spatial_aggregation.LayerAggregator`

A class for movement trajectories spatial aggregation. This one uses external data (spatial layer) to aggregate data.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, layer, kwargs={})` | **layer** (*An external, spatial layer which will be used for aggregation*) |  | Class initalisation. |
| `aggregate(self, trajectories_frame, dropoverwirte=True)` | **trajectories_frame** (*TrajectoriesFrame object class*)<br>**dropoverwirte** (*If true, points that were not assigned to any locationare removed.*) | An aggregated TrajectoriesFrame instance | Aggregates data to given spatial layer. Overwrites geometry. |

## Module `humobi.preprocessing.temporal_aggregation`


### `humobi.preprocessing.temporal_aggregation.TemporalAggregator`

A class for temporal aggregation of TrajectoriesFrame. It aggregates each users' trajectory separately and returns single TrajectoriesFrame.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, resolution)` | **resolution** (*resolution to which data will be aggregated*) |  | Class initialisation |
| `aggregate(self, trajectories_frame, fill_method=None, drop_empty=False, parallel=True)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**fill_method** (*Empty records filling method, if 'None' then data is not filled in. Any other value causes use of forward fill.*)<br>**drop_empty** (*default = False*): Determines if empty records should be removed.<br>**parallel** (*default = True*): Determines if parallel computing should be used. | A temporally aggregated TrajectoriesFrame object | Aggregates TrajectoriesFrame temporally to given temporal resolution. For each time frame the longest visited location is selected. |

## Module `humobi.structures.trajectory`

### `humobi.structures.trajectory` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `infer_datetime(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame*): TrajectoriesFrame class object | date column index and time column index or datetime column index | This function infers the timestamp column index. |
| `infer_geometry(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame*): TrajectoriesFrame class object | geometry column index | This function infers the index of column with geometry |
| `infer_id(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame*): TrajectoriesFrame class object | identifier column index | This function infers the index of column with user identifier |

### `humobi.structures.trajectory.TrajectoriesFrame` (extends `GeoDataFrame`)

This is a basic class of TrajectoriesFrame. It stores user traces with MultiIndex - sorted by ID, and by timestamp. This class inherits from GeoPandas DataFrame, therefore has geographical properties.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, data=None, params={})` | **data** (*DataFrame or file path*)<br>**params** (*dictionary of parameters accepted by DataFrame class*) |  | Creates TrajectoriesFrame from input - can be DataFrame or file path |
| `from_geofeather(self, path)` | **path** (*file path*) | TrajectoriesFrame object | Reads from geofeather file |
| `get_users(self)` | *(none)* | Array of all users' identifiers | Returns all the users' IDs |
| `to_crs(self, dest_crs, cur_crs=None)` | **dest_crs** (*CRS to which TrajectoriesFrame will be converted*)<br>**cur_crs** (*default=None*): Current CRS of a TrajectoryFrame. If not determined, CRS will be read from the metadata. | Converted TrajectoryFrame. This also alters the instance itself. | Transforms geometry of TrajectoryFrame into different Coordinate Reference System. |
| `to_geofeather(self, path)` | **path** (*write path*) | file path | Writes TarjectoriesFrame to geofeather file |
| `to_shapefile(self, path)` | **path** (*write path*) | file path | Writes TrajectoriesFrame to shapefile |
| `uloc(self, uid)` | **uid** (*user id*) | TrajectoriesFrame of selected users | Returns a part of TrajectoriesFrame for user ID |

## Module `humobi.tools.processing`

### `humobi.tools.processing` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `groupwise_average(gs)` | **gs** (*GeoSeries*) | averaged GeoSeries | Calculates an average from each group of GeoSeries |
| `mode_geoseries(ind, gs)` | **ind** (*identifier*)<br>**gs** (*GeoSeries*) | identifier and a mode for GeoSeries | Calculates mode for GeoSeries |
| `normalize(gs, name)` | **gs** (*GeoSeries*)<br>**name** (*Column to normalise*)<br>**Retruns**: GeoSeries with given column normalised |  | Normalises a column of geoseries. |
| `rowwise_average(gs, row_count=None)` | **gs** (*GeoSeries*)<br>**row_count** (*defines how much rows should be considered*) | averaged GeoSeries rowwise | Calculates an average for each row in each group - rowwise. |
| `start_end(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame object class*) | compressed TrajectoriesFrame | Compresses stops in TrajectoriesFrame by adding start and end of visits in locations |
| `top_time(ind=None, gs=None)` | **ind** (*user id*)<br>**gs** (*GeoDataFrame from groupby execution containing all the data in the given time interval*) | user id (if given) and the data for the longest visited location | Selects the location (by coordinates) which was visited for the longest period during given time interval |
| `total_normalise(gs)` | **gs** (*GeoSeries*) | normalised GeoSeries | Performs complete normalisation of GeoSeries |

## Module `humobi.tools.user_statistics`

### `humobi.tools.user_statistics` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `consecutive_record(trajectories_frame, resolution)` | **trajectories_frame** (*TrajectoriesFrame object class*)<br>**resolution** (*time unit at which the consecutive records will be counted*) | a pandas Series with the maximum length of consecutive records for each user | Calculates the maximum length of consecutive records for each user |
| `count_records(trajectories_frame)` | **trajectories_frame** (*TrajectoriesFrame class object*) | A pandas Series with a count of records for each user | Returns total number of records for each user |
| `count_records_per_time_frame(trajectories_frame, resolution)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**resolution** (*a time frame per which the count will be calculated*) | A pandas Series with a count of records for each user | Returns total number of records for each user per time frame |
| `fraction_of_empty_records(trajectories_frame, resolution)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**resolution** (*time unit at which the fraction of empty records will be determined*) | A pandas Series with fractions of empty record for each user | Calculates the fraction q of empty records per user in a TrajectoriesFrame at given temporal resolution |
| `get_max(statistical_series)` | **statistical_series** (*Multiindex series*) | A series with maximum value for each group | Get maximum value for each group |
| `get_mean(statistical_series)` | **statistical_series** (*Multiindex series*) | A series with mean value for each group | Get mean value for each group |
| `get_min(statistical_series)` | **statistical_series** (*Multiindex series*) | A series with minimum value for each group | Get minimum value for each group |
| `user_trajectories_duration(trajectories_frame, resolution, count_empty=True)` | **trajectories_frame** (*TrajectoriesFrame class object*)<br>**resolution** (*time unit in which duration will be expressed*)<br>**count_empty** (*if empty records should be included*) | a pandas Series with the duration of each user's trajectory | Returns the total duration of users' trajectories |

---
*Coverage: 73 functions, 14 classes, 36 methods documented.*
