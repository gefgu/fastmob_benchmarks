"""Deterministic synthetic inputs for the generative-model suite.

Replaces the redistributed scikit-mobility reference parquets (one of them was
GeoLife-derived). The suite only ever read two of them:

* ``tessellation`` -- ``tile_id`` (str), ``lat``, ``lng``, ``population``, ``tot_outflow``
  (what Gravity/Radiation/EPR-family/GeoSim/STS-EPR need as spatial input);
* ``diary_training`` -- ``uid`` (int), ``datetime``, ``cluster`` (int): a regular GPS-like
  diary with one dominant "home" cluster, used to fit the Markov diary generator.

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
    n_users: int = 2, days: int = 14, step_seconds: int = 300, n_clusters: int = 20, seed: int = SEED
) -> pd.DataFrame:
    """A regular ``step_seconds`` diary for ``n_users``: nights at cluster 0, daytime mostly at clusters 1-2, rare others."""
    rng = np.random.default_rng(seed)
    start = pd.Timestamp("2008-10-23 00:00:00")
    stamps = start + pd.to_timedelta(np.arange(0, days * 86_400, step_seconds), unit="s")
    hour = stamps.hour.to_numpy()
    frames = []
    for uid in range(1, n_users + 1):
        cluster = np.zeros(len(stamps), dtype="int64")
        daytime = (hour >= 8) & (hour < 20)
        draw = rng.random(len(stamps))
        cluster[daytime & (draw < 0.55)] = 1
        cluster[daytime & (draw >= 0.55) & (draw < 0.75)] = 2
        rare = daytime & (draw >= 0.75) & (draw < 0.80)
        cluster[rare] = rng.integers(3, n_clusters, int(rare.sum()))
        frames.append(pd.DataFrame({"uid": uid, "datetime": stamps, "cluster": cluster}))
    return pd.concat(frames, ignore_index=True)


def load_model_inputs(seed: int = SEED, *, days: int = 14) -> tuple[Any, Any]:
    """``(tessellation, diary_training)`` -- the pair every benchmark in the suite starts from."""
    return make_tessellation(seed=seed), make_diary_training(days=days, seed=seed)
