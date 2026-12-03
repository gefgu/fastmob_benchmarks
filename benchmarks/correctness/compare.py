"""Tolerance rules for unmeasured tier-1 correctness outputs."""

from __future__ import annotations

import math
from bisect import bisect_left, bisect_right
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Any

DISTANCE_METRICS = {"distance_straight_line", "jump_lengths", "maximum_distance", "radius_of_gyration"}
EXACT_METRICS = {"home_location", "work_location", "number_of_locations", "visits_per_location", "od_matrix"}
UNIT_SCALE = {
    "km": 1.0, "m": 1e-3, "s": 1.0, "ms": 1e-3, "h": 3600.0,
    "km²": 1.0, "m²": 1e-6, "bit": 1.0, "nat": 1 / math.log(2),
}
EARTH_RADIUS_M = 6_371_008.8
EVENT_TIME_NS = 1_000_000_000


@dataclass(frozen=True)
class Comparison:
    passed: bool
    reason: str | None = None


def convert(value: float, unit: str) -> float:
    return value * UNIT_SCALE[unit]


def _tolerance(operation: str) -> tuple[float, float]:
    if operation in EXACT_METRICS:
        return 0, 0
    if operation == "waiting_times":
        return 0, 1e-3
    if operation in DISTANCE_METRICS or operation == "mean_square_displacement":
        return 1e-3, 1e-6
    return 1e-6, 1e-9


def _values_agree(a: Any, b: Any, relative: float, absolute: float) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_values_agree(x, y, relative, absolute) for x, y in zip(a, b))
    if type(a) in (float, int) and type(b) in (float, int):
        return math.isclose(a, b, rel_tol=relative, abs_tol=absolute)
    return a == b


def _distance_m(a: list, b: list) -> float:
    lat_a, lat_b = math.radians(a[2]), math.radians(b[2])
    delta_lon = math.radians(a[3] - b[3])
    h = math.sin((lat_a - lat_b) / 2) ** 2 + math.cos(lat_a) * math.cos(lat_b) * math.sin(delta_lon / 2) ** 2
    return 2 * EARTH_RADIUS_M * math.asin(min(1, math.sqrt(h)))


def _matched_events(reference: list[list], other: list[list]) -> int:
    """Maximum one-to-one matching within time and coordinate tolerances."""
    by_user = defaultdict(list)
    for row in other:
        by_user[row[0]].append(row)
    for rows in by_user.values():
        rows.sort(key=lambda row: row[1])
    times = {user: [row[1] for row in rows] for user, rows in by_user.items()}
    candidates = []
    for row in reference:
        user, timestamp = row[:2]
        stamps = times.get(user, [])
        lo = bisect_left(stamps, timestamp - EVENT_TIME_NS)
        hi = bisect_right(stamps, timestamp + EVENT_TIME_NS)
        candidates.append([(user, i) for i in range(lo, hi) if _distance_m(row, by_user[user][i]) <= 1])

    owners = {}
    for start in range(len(reference)):
        queue = deque([start])
        seen = {start}
        via = {}
        previous = {}
        while queue:
            index = queue.popleft()
            found = False
            for candidate in candidates[index]:
                if candidate in via:
                    continue
                via[candidate] = index
                owner = owners.get(candidate)
                if owner is None:
                    while True:
                        index = via[candidate]
                        owners[candidate] = index
                        if index == start:
                            break
                        candidate = previous[index]
                    found = True
                    break
                if owner not in seen:
                    seen.add(owner)
                    previous[owner] = candidate
                    queue.append(owner)
            if found:
                break
    return len(owners)


def compare_outputs(operation: str, reference: dict, other: dict) -> Comparison:
    if reference["kind"] != other["kind"]:
        return Comparison(False, "normalized output kinds differ")
    if reference.get("users") != other.get("users"):
        return Comparison(False, "user sets differ")
    if reference["kind"] == "events":
        expected, observed = reference["events"], other["events"]
        if abs(len(expected) - len(observed)) * 100 > len(expected):
            return Comparison(False, f"event counts differ: {len(expected)} vs {len(observed)}")
        matched = _matched_events(expected, observed)
        if matched * 100 < 99 * len(expected):
            return Comparison(False, f"matched {matched}/{len(expected)} reference events")
        return Comparison(True)

    expected, observed = reference["values"], other["values"]
    if set(expected) != set(observed):
        return Comparison(False, "value keys differ")
    relative, absolute = _tolerance(operation)
    for key, value in expected.items():
        if not _values_agree(value, observed[key], relative, absolute):
            return Comparison(False, f"value differs at {key}")
    return Comparison(True)
