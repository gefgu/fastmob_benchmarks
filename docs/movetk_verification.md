# MoveTK C++ baselines: patches and output check (2026-12-25)

The drivers in `benchmarks/{outliers,simplify,preprocessing,jump_lengths}/movetk_cpp/` time MoveTK at the pinned commit
`facd6ba`. Checking their outputs against fastmob (`scripts/movetk_verification.py`, untimed) found three problems, now handled:

1. **Greedy outlier detector (upstream bug).** `GreedyOutlierDetector` declares `m_predicate` before `m_threshold`, so the
   predicate is built from an uninitialised threshold and the detector kept only the first point of every user whatever the threshold.
2. **Zheng outlier detector (upstream bug).** The loop never advances its previous-point iterator and never emits the last segment,
   so the driver returned no points. `scripts/movetk_patches/outlier_detectors.patch` fixes both detectors; `scripts/setup_movetk.sh`
   applies it (idempotent) and the outliers driver must be rebuilt after it (`benchmarks/outliers/movetk_cpp/build.sh`).
3. **Outliers input (this repo).** `benchmarks/outliers/movetk_cpp/data/geolife_4M.csv` built in August had `timestamp_s` about
   1000 times too small (172,259 of 173,870 consecutive timestamps of user 0 were equal). It was regenerated with
   `prepare_data.py --only geolife`; the earlier outliers results were set aside and the suite was rerun.

Result of the check (MoveTK vs fastmob, same inputs, 100 km/h, 4M-row GeoLife slice and the 110-row Brightkite slice):

| Operation | Result |
|---|---|
| Greedy, Brightkite | all 3 users identical (34 kept points) |
| Zheng, Brightkite | all 3 users identical (55 kept points) |
| Greedy, GeoLife 4M | 3,658,946 (MoveTK) vs 3,658,505 (fastmob) kept points; 99.94% of the kept indices are shared; 7 of 18 users identical |
| Zheng, GeoLife 4M | 3,678,845 vs 3,678,480; 99.95% shared; 9 of 18 users identical |
| Douglas-Peucker, GeoLife 4M | 92,345 vs 92,347 kept points; 96.7% of the kept indices are shared; no user identical |
| Frechet, Hausdorff (two 3,000-point trajectories) | 12.92090 vs 12.92085 km (3.7e-6 relative); 9.06257 vs 9.06257 km (1.1e-8) |
| Chan-Chin, Imai-Iri | not implemented in fastmob; only the kept counts (3,862,758 and 3,866,264) are recorded |

The differences on GeoLife are not explained by this check. MoveTK's speed predicate uses an exact geodesic distance
(`movetk::geo::distance_exact`); whether that, or the projection used for Douglas-Peucker, accounts for them was not tested.
