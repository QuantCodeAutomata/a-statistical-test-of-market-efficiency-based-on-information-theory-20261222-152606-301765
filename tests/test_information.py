import math

import numpy as np
import pandas as pd
import pytest

from data.generate_synthetic import simulate_efficient_market
from src.information import binary_increments, estimate_information, estimate_information_batch, rolling_information


def test_alternating_series_has_maximal_information_L1():
    x = np.tile([0, 1], 500)
    assert estimate_information(x, 1) == pytest.approx(1.0, abs=0.01)


def test_perfectly_balanced_series_has_zero_information():
    # each prefix is followed by 0 and 1 equally often
    x = np.array([0, 0, 1, 1] * 250)
    assert estimate_information(x, 1) == pytest.approx(0.0, abs=0.01)


def test_matches_direct_entropy_definition():
    rng = np.random.default_rng(0)
    x = rng.integers(0, 2, 60)
    pre, suf = x[:-1], x[1:]
    h_star = 1.0
    h2 = 0.0
    h1 = 0.0
    for i in (0, 1):
        ni = np.sum(pre == i)
        p = ni / len(pre)
        pi = np.sum((pre == i) & (suf == 1)) / ni
        h1 -= p * math.log2(p)
        for q in (p * pi, p * (1 - pi)):
            if q > 0:
                h2 -= q * math.log2(q)
    assert estimate_information(x, 1) == pytest.approx(h_star + h1 - h2, abs=1e-12)


def test_nonnegative_theorem_1_and_ordering_invariance():
    x = simulate_efficient_market(200, 50, 1)
    for L in (1, 2, 3):
        assert np.all(estimate_information_batch(x, L) >= 0)
    flipped = 1 - x  # relabelling the symbols leaves the entropy unchanged
    assert np.allclose(estimate_information_batch(x, 2), estimate_information_batch(flipped, 2))


def test_constant_series_edge_case():
    assert estimate_information(np.ones(30, dtype=int), 1) == pytest.approx(1.0, abs=1e-12)  # deterministic series


def test_invalid_inputs():
    with pytest.raises(ValueError):
        estimate_information(np.array([0, 1, 2, 1]), 1)
    with pytest.raises(ValueError):
        estimate_information(np.array([0, 1]), 2)


def test_mean_under_efficiency_matches_gamma_mean():
    x = simulate_efficient_market(2000, 400, 5)
    assert estimate_information_batch(x, 1).mean() == pytest.approx(1 / (math.log(2) * 400), rel=0.1)


def test_binary_increment_is_strict_increase():
    p = pd.Series([1.0, 2.0, 2.0, 1.0, 3.0])
    assert list(binary_increments(p)) == [1, 0, 0, 1]


def test_rolling_window_uses_exactly_n_increments_without_lookahead():
    rng = np.random.default_rng(2)
    prices = pd.Series(100 + rng.normal(size=130).cumsum(), index=pd.bdate_range("2021-01-01", periods=130))
    n = 100
    roll = rolling_information(prices, n, 1)
    assert len(roll) == len(prices) - n
    assert roll.index[0] == prices.index[n]
    t = roll.index[10]
    window = prices.loc[:t].iloc[-(n + 1):]
    expected = estimate_information((window.diff().iloc[1:] > 0).astype(int).to_numpy(), 1)
    assert roll.loc[t] == pytest.approx(expected)
    truncated = rolling_information(prices.loc[:t], n, 1)
    assert truncated.loc[t] == pytest.approx(roll.loc[t])
