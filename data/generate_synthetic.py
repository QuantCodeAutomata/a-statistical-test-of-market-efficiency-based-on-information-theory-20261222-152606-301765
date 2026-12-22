"""Synthetic efficient-market series: iid fair Bernoulli increments (paper Sections 2 and 3.2.2)."""

import numpy as np


def simulate_efficient_market(n_trajectories: int, n: int, seed: int) -> np.ndarray:
    """(n_trajectories, n) array of iid Bernoulli(1/2) increment indicators X_i."""
    if n_trajectories < 1 or n < 2:
        raise ValueError("need n_trajectories >= 1 and n >= 2")
    rng = np.random.default_rng(seed)
    return rng.integers(0, 2, size=(n_trajectories, n), dtype=np.int8)
