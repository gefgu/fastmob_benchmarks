"""r5py travel-time-matrix benchmark on the Beijing OSM extract (car), same GeoLife points as the network suite.

Run with JDK 21 on PATH/JAVA_HOME and an env that has r5py+geopandas:
    python run_r5py.py <osm.pbf> <geolife_225km2.parquet> [out.json]
"""
import json, resource, sys, time
import geopandas as gpd
import pandas as pd
import r5py

pbf, pts_path = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else "r5py_results.json"
res = {"r5py": r5py.__version__}

t = time.perf_counter()
net = r5py.TransportNetwork(pbf)
res["build_network_s"] = time.perf_counter() - t
res["build_peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024

pts = pd.read_parquet(pts_path).drop_duplicates(["latitude", "longitude"]).reset_index(drop=True)
for n in (100, 1000):
    s = pts.sample(n, random_state=0).reset_index(drop=True)
    g = gpd.GeoDataFrame({"id": range(n)}, geometry=gpd.points_from_xy(s.longitude, s.latitude), crs=4326)
    times = []
    for _ in range(3):
        t = time.perf_counter()
        m = r5py.TravelTimeMatrix(net, origins=g, destinations=g,
                                  transport_modes=[r5py.TransportMode.CAR]).copy()
        times.append(time.perf_counter() - t)
    res[f"ttm_{n}x{n}_s"] = sorted(times)[len(times) // 2]
    res[f"ttm_{n}x{n}_all_s"] = times
    res[f"ttm_{n}x{n}_connected"] = int(m["travel_time"].notna().sum())
    res["peak_rss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
json.dump(res, open(out, "w"), indent=1); print(json.dumps(res, indent=1))
