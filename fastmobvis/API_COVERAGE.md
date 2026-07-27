# fastmob_vis: API Coverage

Auto-generated from the installed package via introspection (function signatures + parsed docstrings). Only public, library-defined functions/classes are listed (inherited pandas/GeoDataFrame/etc. methods are excluded unless overridden). Structurally identical duplicates -- the same method name+signature repeated across sibling classes (boilerplate overrides, or a compiled template instantiated once per dimensionality/domain), or the same helper function copy-pasted into multiple modules -- are shown once, with the other locations named in a note, rather than repeated in full.


## Module `fastmob_vis`

### `fastmob_vis` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `get_resource_bundle(*, echarts: 'bool' = True, leaflet: 'bool' = False) -> 'str'` | echarts, leaflet |  | Return inline HTML (script/style tags) to inject once in a parent document's <head>. Use with bundle_libs=False on all plot functions to share heavy libraries across multiple charts in a single HTML … |
| `plot_activity_transition_difference(first: 'Any', second: 'Any', *, labels: 'Sequence[str]' = ('first', 'second'), title: 'str' = 'Activity Transition Difference', palette: 'str | dict' = 'warm', width: 'int | str' = 600, height: 'str' = '520px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | first, second, labels, title, palette, width, height, bundle_libs, display |  | Build a signed heatmap of second-minus-first transition percentages. |
| `plot_activity_transition_matrix(matrix_or_visits: 'Any', *, title: 'str' = 'Activity Transition Matrix', palette: 'str | dict' = 'warm', width: 'int | str' = 600, height: 'str' = '520px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | matrix_or_visits, title, palette, width, height, bundle_libs, display |  | Build a heatmap of activity transitions. |
| `plot_daily_activity_difference(first: 'Any', second: 'Any', *, categories: 'Sequence[str] | None' = None, n_bins: 'int | None' = None, labels: 'Sequence[str]' = ('first', 'second'), title: 'str' = 'Daily Activity Difference', palette: 'str | dict' = 'warm', width: 'int | str' = 900, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | first, second, categories, n_bins, labels, title, palette, width, height, bundle_libs, display |  | Build a signed heatmap of second-minus-first daily activity percentages. |
| `plot_daily_activity_distribution(data: 'Any', *, categories: 'Sequence[str] | None' = None, n_bins: 'int | None' = None, title: 'str' = 'Daily Activity Distribution', palette: 'str | dict' = 'warm', width: 'int | str' = 900, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | data, categories, n_bins, title, palette, width, height, bundle_libs, display |  | Build a DARD heatmap of activity percentages by time of day. |
| `plot_distance_frequency_law(*datasets: 'tuple[Any, Any, float, float, str]', title: 'str' = 'Distance-frequency visitation law', x_label: 'str' = 'r · f · km', y_label: 'str' = 'ρᵢ(r,f) · visitors km⁻²', palette: 'str | dict' = 'warm', show_reference: 'bool' = True, reference_alpha: 'float' = -2.0, reference_label: 'str' = 'Schläpfer reference', n_points: 'int' = 200, width: 'int | str' = 600, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | datasets, title, x_label, y_label, palette, show_reference, reference_alpha, reference_label, n_points, width, height, bundle_libs, display |  | Plot empirical distance-frequency points and fitted visitation laws. |
| `plot_dwell_time_ecdf(left: 'Any', right: 'Any', labels: 'Sequence[str]' = ('A', 'B'), title: 'str' = 'Dwell time ECDF', palette: 'str | dict' = 'warm', cdf_cutoff: 'float' = 0.98, x_label: 'str' = 'dwell time', x_unit: 'str' = 'min', width: 'int | str' = 600, *, bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | left, right, labels, title, palette, cdf_cutoff, x_label, x_unit, width, bundle_libs, display |  | Build a Jupyter-renderable ECDF comparison for two dwell-time arrays. |
| `plot_jump_lengths_ecdf(left: 'Any', right: 'Any', labels: 'Sequence[str]' = ('A', 'B'), title: 'str' = 'Jump length ECDF', palette: 'str | dict' = 'warm', cdf_cutoff: 'float' = 0.98, x_label: 'str' = 'jump length', x_unit: 'str' = 'km', width: 'int | str' = 600, *, bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | left, right, labels, title, palette, cdf_cutoff, x_label, x_unit, width, bundle_libs, display |  | Build a Jupyter-renderable ECDF comparison for two jump-length arrays. |
| `plot_lognormal_fits(*datasets: 'tuple[Any, Any, float, float, str]', title: 'str' = 'Daily visited locations', x_label: 'str' = 'number of visited locations (N)', y_label: 'str' = 'distribution f(N)', palette: 'str | dict' = 'warm', show_reference: 'bool' = True, reference_parameters: 'tuple[float, float]' = (1.0, 0.5), reference_label: 'str' = 'Log-normal reference', n_points: 'int' = 200, width: 'int | str' = 600, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | datasets, title, x_label, y_label, palette, show_reference, reference_parameters, reference_label, n_points, width, height, bundle_libs, display |  | Plot empirical points and precomputed log-normal fits. |
| `plot_mobility_profiles(profiles: 'Any', *, profile_col: 'str' = 'agent_type', profile_colors: 'dict | None' = None, title: 'str' = 'Mobility profiles', palette: 'str | dict' = 'warm', width: 'int | str' = 520, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | profiles, profile_col, profile_colors, title, palette, width, height, bundle_libs, display |  | Scatter of intermittency vs degree of return, colored by mobility profile. ``profiles`` is a dataframe-like or dict with ``degree_of_return``, ``intermittency`` and a profile-label column (``profile_… |
| `plot_motif_literature_comparison(*, literature_df: 'Any | None' = None, reference_distribution: 'Any | None' = None, comparison_distribution: 'Any | None' = None, labels: 'Sequence[str]' = ('Reference', 'Simulation'), title: 'str' = 'Motif Literature Comparison', palette: 'str | dict' = 'warm', width: 'int | str' = 900, height: 'str' = '560px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | literature_df, reference_distribution, comparison_distribution, labels, title, palette, width, height, bundle_libs, display |  | Build a grouped bar chart comparing motif distributions to literature. |
| `plot_profile_metrics(datasets: 'Mapping[str, Any]', *, metrics: 'Sequence[str]' = ('regularity', 'diversity', 'stationarity', 'entropy'), profile_col: 'str' = 'agent_type', profile_order: 'Sequence[str]' = ('Scouter', 'Regular', 'Routiner'), title: 'str' = 'Mobility profile metrics', palette: 'str | dict' = 'warm', width: 'int | str' = 900, height: 'str' = '640px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | datasets, metrics, profile_col, profile_order, title, palette, width, height, bundle_libs, display |  | Grouped box plots of mobility metrics, one sub-plot per metric. ``datasets`` maps a dataset name to a dataframe-like / dict carrying a profile column and the metric columns. Each sub-plot shows the p… |
| `plot_radius_of_gyration_ecdf(left: 'Any', right: 'Any', labels: 'Sequence[str]' = ('A', 'B'), title: 'str' = 'Radius of gyration ECDF', palette: 'str | dict' = 'warm', cdf_cutoff: 'float' = 0.98, x_label: 'str' = 'radius of gyration', x_unit: 'str' = 'km', width: 'int | str' = 600, *, bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | left, right, labels, title, palette, cdf_cutoff, x_label, x_unit, width, bundle_libs, display |  | Build a Jupyter-renderable ECDF comparison for two radius-of-gyration arrays. |
| `plot_stvd_comparison(layers: 'Mapping[int, dict[str, Any]]', *, area_property: 'str' = 'area', volume_diff_property: 'str' = 'volume_diff_pct', peak_shift_property: 'str' = 'peak_shift_hours', volume_threshold: 'float' = 3.0, zoom_to_resolution: 'Mapping[int, int] | None' = None, center: 'Sequence[float] | None' = None, zoom: 'int' = 10, tile_url: 'str' = 'https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png', attribution: 'str' = '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>', title: 'str' = 'STVD comparison', width: 'int | str' = '100%', height: 'int | str' = '600px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | layers, area_property, volume_diff_property, peak_shift_property, volume_threshold, zoom_to_resolution, center, zoom, tile_url, attribution, title, width, height, bundle_libs, display |  | Plot a zoom-adaptive bivariate STVD comparison over a Leaflet basemap. |
| `plot_trip_duration_ecdf(left: 'Any', right: 'Any', labels: 'Sequence[str]' = ('A', 'B'), title: 'str' = 'Trip duration ECDF', palette: 'str | dict' = 'warm', cdf_cutoff: 'float' = 0.98, x_label: 'str' = 'trip duration', x_unit: 'str' = 'min', width: 'int | str' = 600, *, bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | left, right, labels, title, palette, cdf_cutoff, x_label, x_unit, width, bundle_libs, display |  | Build a Jupyter-renderable ECDF comparison for two trip-duration arrays. |
| `plot_truncated_powerlaw_fits(*datasets: 'tuple[Any, Any, Any, str]', title: 'str' = 'Truncated power-law fits', x_label: 'str' = 'travel distance · km', y_label: 'str' = 'P(Δr)', palette: 'str | dict' = 'warm', show_reference: 'bool' = True, reference_parameters: 'tuple[float, float, float]' = (1.5, 1.75, 400.0), reference_label: 'str' = 'González reference', n_points: 'int' = 200, width: 'int | str' = 600, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | datasets, title, x_label, y_label, palette, show_reference, reference_parameters, reference_label, n_points, width, height, bundle_libs, display |  | Plot empirical points and precomputed truncated power-law fits. |
| `plot_visit_purpose_comparison(datasets: 'Mapping[str, Any]', *, title: 'str' = 'Visit Purpose Comparison', palette: 'str | dict' = 'warm', width: 'int | str' = 800, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | datasets, title, palette, width, height, bundle_libs, display |  | Build a grouped bar chart comparing visit-purpose distributions. |
| `plot_visit_purpose_distribution(data: 'Any', *, labels: 'Sequence[str] | None' = None, title: 'str' = 'Visit Purpose Distribution', palette: 'str | dict' = 'warm', width: 'int | str' = 600, height: 'str' = '420px', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | data, labels, title, palette, width, height, bundle_libs, display |  | Build a bar chart of visit-purpose percentages. |
| `plot_visits_frequency_ecdf(left: 'Any', right: 'Any', labels: 'Sequence[str]' = ('A', 'B'), title: 'str' = 'Visits frequency ECDF', palette: 'str | dict' = 'warm', cdf_cutoff: 'float' = 0.98, x_label: 'str' = 'number of visits', x_unit: 'str' = '', width: 'int | str' = 600, *, bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'EChartsFigure'` | left, right, labels, title, palette, cdf_cutoff, x_label, x_unit, width, bundle_libs, display |  | Build a Jupyter-renderable ECDF comparison for two visit-frequency arrays. |

## Module `fastmob_vis.activity`

### `fastmob_vis.activity` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `activity_color(p: 'dict', index: 'int') -> 'str'` | p, index |  |  |
| `base_option(title: 'str', p: 'dict', chart_type: 'str') -> 'dict[str, Any]'` | title, p, chart_type |  |  |
| `columns(data: 'Any') -> 'list[str]'` | data |  |  |
| `daily_from_raw(data: 'Any', unknown_label: 'str' = 'UNKNOWN') -> 'tuple[list[list[float]], list[str], int]'` | data, unknown_label |  |  |
| `dataframe_like(data: 'Any') -> 'bool'` | data |  |  |
| `distribution_from_precomputed(data: 'Any') -> 'tuple[list[str], list[float], list[int]]'` | data |  |  |
| `distribution_from_raw(data: 'Any', unknown_label: 'str' = 'UNKNOWN') -> 'tuple[list[str], list[float], list[int]]'` | data, unknown_label |  |  |
| `heatmap_option(*, title: 'str', p: 'dict', chart_type: 'str', x_labels: 'Sequence[str]', y_labels: 'Sequence[str]', data: 'list[list[float]]', vmax: 'float', x_name: 'str', y_name: 'str', tooltip_value_suffix: 'str', grid: 'dict[str, Any]') -> 'dict[str, Any]'` | title, p, chart_type, x_labels, y_labels, data, vmax, x_name, y_name, tooltip_value_suffix, grid |  |  |
| `matrix_from_precomputed(data: 'Any') -> 'tuple[list[str], list[list[float]]]'` | data |  |  |
| `norm_width(width: 'int | str') -> 'str'` | width |  |  |
| `resolve_palette(palette: 'str | dict') -> 'dict'` | palette |  |  |
| `transition_from_raw(data: 'Any', unknown_label: 'str' = 'UNKNOWN') -> 'tuple[list[str], list[list[float]]]'` | data, unknown_label |  |  |

## Module `fastmob_vis.data`

### `fastmob_vis.data` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `column(data: 'Any', name: 'str') -> 'list'` | data, name |  |  |
| `data_len(data: 'Any') -> 'int'` | data |  |  |
| `pick_column(data: 'Any', candidates: 'Sequence[str]') -> 'str | None'` | data, candidates |  |  |
| `series_to_list(values: 'Any') -> 'list'` | values |  |  |

## Module `fastmob_vis.motifs`

### `fastmob_vis.motifs` — functions

| Function | Input | Output | Description |
|---|---|---|---|
| `format_motif_hex_id(motif_id: 'int | str | None') -> 'str'` | motif_id |  | Return a compact hex label for a packed fastmob motif ID. |
| `map_motif_distribution_to_literature_basis(distribution_df: 'Any') -> 'list[dict[str, Any]]'` | distribution_df |  | Map a motif distribution to the 17 literature packed IDs plus Other. |

## Module `fastmob_vis.figure`


### `fastmob_vis.figure.EChartsFigure`

Notebook-renderable ECharts option wrapper.

| Method | Input | Output | Description |
|---|---|---|---|
| `__init__(self, option: 'dict[str, Any]', width: 'str' = '600px', height: 'str' = '420px', background: 'str' = 'white', bundle_libs: 'bool' = True, display: 'str' = 'html') -> 'None'` | option, width, height, background, bundle_libs, display |  | Initialize self.  See help(type(self)) for accurate signature. |
| `to_dict(self) -> 'dict[str, Any]'` | *(none)* |  |  |
| `to_html(self, filepath: 'str | Path') -> 'Path'` | filepath |  | Write a standalone HTML document that renders the chart. |
| `to_json(self, filepath: 'str | Path') -> 'Path'` | filepath |  |  |
| `to_svg(self, filepath: 'str | Path | None' = None) -> 'str | Path'` | filepath |  | Return or write a static SVG rendering of the chart. |

---
*Coverage: 37 functions, 1 classes, 5 methods documented (0 duplicate function definitions, 0 structurally-identical duplicate classes, and 0 duplicate method definitions collapsed into the entries above).*
