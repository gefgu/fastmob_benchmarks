"""Minimal smoke test for Tracktable: build a two-point trajectory in the
terrestrial (lon/lat) domain and compute its length and duration.
"""
import datetime

from tracktable.core import geomath
from tracktable.domain.terrestrial import Trajectory, TrajectoryPoint

p1 = TrajectoryPoint()
p1[0], p1[1] = -104.9903, 39.7392  # Denver
p1.timestamp = datetime.datetime(2020, 1, 1, 0, 0, 0)
p1.object_id = "veh1"

p2 = TrajectoryPoint()
p2[0], p2[1] = -74.0060, 40.7128  # New York City
p2.timestamp = datetime.datetime(2020, 1, 1, 5, 0, 0)
p2.object_id = "veh1"

traj = Trajectory.from_position_list([p1, p2])
print(traj)

print("\nLength (km):", geomath.length(traj))
print("End-to-end distance (km):", geomath.end_to_end_distance(traj))
print("Duration:", traj[-1].timestamp - traj[0].timestamp)
