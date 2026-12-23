"""Normalize adapter results outside the operation timer."""

from __future__ import annotations

import json
import math
from collections import defaultdict
from datetime import timedelta
from typing import Any

from benchmarks.correctness.compare import convert

USER_COLUMNS = ("user", "uid", "user_id", "traj_id", "trajectory_id", "id")
TIME_COLUMNS = ("check-in_time", "datetime", "timestamp", "start_timestamp", "started_at", "t")
LAT_COLUMNS = ("latitude", "lat")
LON_COLUMNS = ("longitude", "lng", "lon", "long")
SERIES_METRICS = {"jump_lengths", "waiting_times"}
PYMOVE_FEATURES = {"jump_lengths": "dist_to_prev", "waiting_times": "time_to_prev"}
VALUE_ALIASES = {
    "number_of_locations": ("Number of Locations", "Number_of_locations", "n_locations"),
    "location_frequency": ("frequency", "freq"),
    "visits_per_location": ("visits", "count", "n_visits"),
}


def _column(frame, names, *, optional=False):
    normalized = {str(column).casefold().replace(" ", "_"): column for column in frame.columns}
    for name in names:
        if name.casefold().replace(" ", "_") in normalized:
            return normalized[name.casefold().replace(" ", "_")]
    if optional:
        return None
    raise ValueError(f"missing any of {names} in output columns {list(frame.columns)}")


def _frame(value):
    import pandas as pd

    if hasattr(value, "to_pandas"):
        value = value.to_pandas()
    if isinstance(value, pd.Series):
        value = value.to_frame(name="__value")
    if not isinstance(value, pd.DataFrame):
        raise ValueError(f"expected a table, got {type(value).__name__}")
    if isinstance(value.index, pd.RangeIndex) and value.index.name is None:
        return value
    names = []
    for i, name in enumerate(value.index.names):
        names.append(name if name is not None and name not in [*names, *value.columns] else f"__index{i}")
    return value.rename_axis(index=names).reset_index()


def _numeric(value, unit=None):
    import pandas as pd

    if isinstance(value, timedelta):
        return value.total_seconds()
    if hasattr(value, "tolist"):
        value = value.tolist()
    if isinstance(value, (list, tuple)):
        return [_numeric(item, unit) for item in value]
    if value is None or pd.isna(value):
        return None
    if isinstance(value, timedelta):
        return value.total_seconds()
    if unit:
        value = convert(float(value), unit)
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def _key(*parts):
    return json.dumps(parts, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def _user_keys(values):
    return sorted({str(user) for user in values})


def _unique_put(values, key, value):
    if key in values:
        raise ValueError(f"duplicate normalized output key {key}")
    values[key] = value


def _value_table(frame, operation, library):
    users = _column(frame, (*USER_COLUMNS, "__index0"))
    column = _column(frame, (operation, *VALUE_ALIASES.get(operation, ()), "__value"), optional=True)
    if column is None:
        candidates = [column for column in frame.columns if column != users]
        if len(candidates) != 1:
            raise ValueError(f"ambiguous {operation} value column in {list(frame.columns)}")
        column = candidates[0]
    values = {}
    unit = {
        ("humobi", "waiting_times"): "h",
        ("pymove", "jump_lengths"): "m", ("pymove", "distance_straight_line"): "m", ("pymove", "maximum_distance"): "m",
    }.get((library, operation))
    if operation in SERIES_METRICS:
        stamps = _column(frame, (*TIME_COLUMNS, "__index2"), optional=True)
        if stamps is not None:
            frame = frame.sort_values(stamps, kind="stable")
        samples = defaultdict(list)
        for user, item in frame[[users, column]].itertuples(index=False, name=None):
            value = _numeric(item, unit)
            if isinstance(value, list):
                samples[_key(str(user))].extend(value)
            elif value is not None:
                samples[_key(str(user))].append(value)
            else:
                samples.setdefault(_key(str(user)), [])
        values = dict(samples)
    else:
        for user, item in frame[[users, column]].itertuples(index=False, name=None):
            _unique_put(values, _key(str(user)), _numeric(item, unit))
    return {"kind": "values", "users": _user_keys(frame[users]), "values": values}


def _coordinates(frame):
    lat = _column(frame, LAT_COLUMNS, optional=True)
    lon = _column(frame, LON_COLUMNS, optional=True)
    if lat is not None and lon is not None:
        return frame, lat, lon
    geometry = _column(frame, ("geometry",))
    return frame.assign(__lat=frame[geometry].y, __lon=frame[geometry].x), "__lat", "__lon"


def _events(value):
    import pandas as pd

    if hasattr(value, "trajectories"):
        frames = [traj.df.assign(__trajectory=traj.id) for traj in value.trajectories]
        if not frames:
            return {"kind": "events", "users": [], "events": []}
        value = pd.concat(frames)
    frame = _frame(value)
    if frame.empty:
        return {"kind": "events", "users": [], "events": []}
    frame, lat, lon = _coordinates(frame)
    user = _column(frame, (*USER_COLUMNS, "__trajectory", "trajectory", "parent_traj_id"))
    timestamp = _column(frame, (*TIME_COLUMNS, "start_time", "__index0"))
    result = []
    for uid, stamp, latitude, longitude in frame[[user, timestamp, lat, lon]].itertuples(index=False, name=None):
        ns = pd.Timestamp(stamp).value
        if pd.isna(stamp) or not (math.isfinite(latitude) and math.isfinite(longitude)):
            raise ValueError("non-finite event coordinates or timestamp")
        result.append([str(uid), ns, float(latitude), float(longitude)])
    return {"kind": "events", "users": _user_keys(frame[user]), "events": sorted(result)}


def _trajectory_series(trajectories, operation):
    column = "get_distance_col" if operation == "jump_lengths" else "get_timedelta_col"
    values = {
        _key(str(traj.id)): [_numeric(value) for value in traj.df[getattr(traj, column)()].iloc[1:].tolist()]
        for traj in trajectories
    }
    return {"kind": "values", "users": _user_keys(traj.id for traj in trajectories), "values": values}


def _indexed_distance(value, raw, library, operation):
    ordered = raw.sort_values(["user", "check-in_time"], kind="stable")
    values = {}
    if library == "transbigdata":
        series = list(value)
        if len(series) != len(ordered):
            raise ValueError("TransBigData output length differs from the prepared points")
        for user, group in ordered.assign(__distance=series).groupby("user", sort=False):
            values[_key(str(user))] = [_numeric(item, "m") for item in group["__distance"].iloc[:-1]]
    else:
        offset = 0
        for user, group in ordered.groupby("user", sort=False):
            if len(group) < 2:
                continue
            count = len(group) - 1 if operation == "jump_lengths" else 1
            entries = [_numeric(item) for item in value[offset:offset + count]]
            values[_key(str(user))] = entries if operation == "jump_lengths" else entries[0]
            offset += count
        if offset != len(value):
            raise ValueError("Tracktable output length differs from the prepared trajectories")
    return {"kind": "values", "users": sorted(json.loads(key)[0] for key in values), "values": values}


def _visits_at_locations(frame, raw):
    count = _column(frame, ("visits_per_location", *VALUE_ALIASES["visits_per_location"], "__value"))
    location = _column(frame, ("location_id", "location id", "area"), optional=True)
    if location is not None:
        values = {_key(str(key)): _numeric(value) for key, value in frame[[location, count]].itertuples(index=False, name=None)}
    else:
        frame, lat, lon = _coordinates(frame)
        mapping = defaultdict(set)
        for latitude, longitude, identifier in raw[["latitude", "longitude", "location_id"]].itertuples(index=False, name=None):
            mapping[(latitude, longitude)].add(str(identifier))
        values = {}
        for latitude, longitude, hits in frame[[lat, lon, count]].itertuples(index=False, name=None):
            keys = mapping[(latitude, longitude)]
            if len(keys) != 1:
                raise ValueError("coordinate-to-location-ID mapping is not unique")
            _unique_put(values, _key(next(iter(keys))), _numeric(hits))
    return {"kind": "values", "values": values}


def _keyed_coordinates(frame, operation):
    frame, lat, lon = _coordinates(frame)
    user = _column(frame, (*USER_COLUMNS, "__index0"))
    values = {}
    if operation == "location_frequency":
        metric = _column(frame, (operation, *VALUE_ALIASES[operation], "__value"))
        for uid, latitude, longitude, reading in frame[[user, lat, lon, metric]].itertuples(index=False, name=None):
            _unique_put(values, _key(str(uid), float(latitude), float(longitude)), _numeric(reading))
    else:
        for uid, latitude, longitude in frame[[user, lat, lon]].itertuples(index=False, name=None):
            _unique_put(values, _key(str(uid)), [_numeric(latitude), _numeric(longitude)])
    return {"kind": "values", "users": _user_keys(frame[user]), "values": values}


def normalize(suite: str, operation: str, library: str, output: Any, raw: Any = None) -> dict:
    if suite == "preprocessing":
        return _events(output)
    if operation == "mean_square_displacement":
        return {"kind": "values", "values": {"mean": _numeric(float(output))}}
    if library in {"tracktable", "transbigdata"} and operation in {"jump_lengths", "radius_of_gyration"}:
        return _indexed_distance(output, raw, library, operation)
    if library == "movingpandas" and operation in SERIES_METRICS:
        return _trajectory_series(output.trajectories, operation)

    frame = _frame(output)
    if operation in {"home_location", "work_location", "location_frequency"}:
        return _keyed_coordinates(frame, operation)
    if operation == "visits_per_location":
        return _visits_at_locations(frame, raw)
    if operation == "od_matrix":
        origin, destination, count = (_column(frame, (key,)) for key in ("origin_area", "destination_area", "count"))
        return {"kind": "values", "values": {
            _key(str(a), str(b)): _numeric(n) for a, b, n in frame[[origin, destination, count]].itertuples(index=False, name=None)
        }}
    if library == "ptrail" and operation == "jump_lengths":
        column = _column(frame, ("Distance",))
        frame = frame.rename(columns={column: operation})
    if library == "pymove" and operation in PYMOVE_FEATURES:
        frame = frame.rename(columns={PYMOVE_FEATURES[operation]: operation})
    return _value_table(frame, operation, library)
