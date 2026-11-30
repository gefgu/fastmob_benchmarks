"""Deterministic synthetic inputs for the generative-model suite.

Replaces the redistributed scikit-mobility reference parquets (one of them was
GeoLife-derived). The suite only ever read two of them:

* ``tessellation`` -- ``tile_id`` (str), ``lat``, ``lng``, ``population``, ``tot_outflow``
  (what Gravity/Radiation/EPR-family/GeoSim/STS-EPR need as spatial input);
* ``diary_training`` -- ``uid`` (int), ``datetime``, ``cluster`` (int): a regular GPS-like
  diary with one dominant "home" cluster, used to fit the Markov diary generator.

The inputs are seeded synthetic data matched to the summary statistics of the old redistributed
reference diary (row count, users, cluster count, home share, time span, sampling cadence); they are not
the same numbers, so results are not comparable with runs on the old reference files.
Everything is a pure function of the arguments (seeded ``numpy`` generator), so two runs --
and the fastmob and skmob sides of one run -- see identical inputs. Generation is
sub-second, so nothing is cached on disk.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

SEED = 42
N_TILES = 12  # the suite tiles/offsets this base catalogue up to the requested size (expand_tessellation)


def make_tessellation(n_tiles: int = N_TILES, seed: int = SEED) -> pd.DataFrame:
    """``n_tiles`` fictitious tiles inside a ~5x6 degree box (columns as listed in the module docstring)."""
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "tile_id": [str(36001 + 2 * i) for i in range(n_tiles)],
            "lat": rng.uniform(40.5, 45.0, n_tiles),
            "lng": rng.uniform(-79.5, -73.5, n_tiles),
            "population": np.round(rng.lognormal(mean=11.0, sigma=1.0, size=n_tiles)),
            "tot_outflow": np.full(n_tiles, 250, dtype="int64"),
        }
    )


def make_diary_training(
    n_users: int = 2,
    n_rows: int = 108_800,
    n_clusters: int = 89,
    home_share: float = 0.926,
    span_days: int = 150,
    seed: int = SEED,
) -> pd.DataFrame:
    """GPS-like diary: ``n_rows`` fixes per user over ``span_days``, dominant "home" cluster 0, Zipf-tailed others.

    Matches the old reference diary's summary statistics (2 users, ~108.8k rows each, 89 clusters, 92.6% of rows
    in cluster 0, geometric-ish decay over the rest, 1-5 s sampling inside ~300 sessions spread over ~5 months,
    sticky clusters: ~100 runs per user). Pass a small ``n_rows`` for unit tests.
    """
    rng = np.random.default_rng(seed)
    start = pd.Timestamp("2008-10-23 05:53:05")
    n_other = n_clusters - 1
    weights = 1.0 / np.arange(1, n_other + 1) ** 1.6
    weights /= weights.sum()
    frames = []
    for uid in range(1, n_users + 1):
        # non-home runs: every cluster once (shuffled), then extra Zipf draws
        extra = rng.choice(n_other, size=max(n_other // 8, 1), p=weights)
        run_clusters = rng.permutation(np.concatenate([np.arange(n_other), extra])) + 1
        counts = np.bincount(run_clusters, minlength=n_clusters)
        other_rows = (1.0 - home_share) * n_rows * weights[run_clusters - 1] / counts[run_clusters]
        other_len = np.maximum(np.round(other_rows), 1).astype(np.int64)
        home_total = max(n_rows - int(other_len.sum()), len(run_clusters) + 1)
        cuts = np.sort(rng.choice(np.arange(1, home_total), size=len(run_clusters), replace=False))
        home_len = np.diff(np.concatenate([[0], cuts, [home_total]]))
        lengths = np.empty(2 * len(run_clusters) + 1, dtype=np.int64)
        labels = np.zeros(2 * len(run_clusters) + 1, dtype=np.int64)
        lengths[0::2], lengths[1::2] = home_len, other_len
        labels[1::2] = run_clusters
        cluster = np.repeat(labels, lengths)[:n_rows]
        n = len(cluster)
        step = rng.choice([1, 2, 3, 4, 5], size=n, p=[0.16, 0.12, 0.12, 0.07, 0.53])
        n_sessions = min(300, max(n // 50, 1))
        boundaries = rng.choice(np.arange(1, max(n, 2)), size=n_sessions - 1, replace=False) if n_sessions > 1 else np.array([], dtype=int)
        gaps = np.zeros(n)
        free = max(span_days * 86_400 - int(step.sum()), 0)
        if len(boundaries):
            share = rng.dirichlet(np.ones(len(boundaries)))
            gaps[boundaries] = share * free
        seconds = np.cumsum(step + np.round(gaps)).astype(np.int64)
        frames.append(pd.DataFrame({"uid": uid, "datetime": start + pd.to_timedelta(seconds, unit="s"), "cluster": cluster}))
    return pd.concat(frames, ignore_index=True)


def load_model_inputs(seed: int = SEED, *, n_rows: int = 108_800) -> tuple[Any, Any]:
    """``(tessellation, diary_training)`` -- the pair every benchmark in the suite starts from."""
    return make_tessellation(seed=seed), make_diary_training(n_rows=n_rows, seed=seed)
