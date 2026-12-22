import math

import numpy as np
import pandas as pd
import pytest

from data.generate_synthetic import simulate_efficient_market
from src.information import estimate_information_batch
from src.stats_test import critical_values, ks_critical_value, ks_statistic, null_distribution, p_values, rejection_rates


def test_null_distribution_parameters():
    d = null_distribution(2, 4000)
    assert d.kwds["a"] == 2 and d.kwds["scale"] == pytest.approx(1 / (math.log(2) * 4000))


def test_critical_values_match_exponential_quantiles_L1_n100():
    c = critical_values(1, 100, (0.95, 0.99, 0.999))
    theta = 1 / (math.log(2) * 100)
    for conf, v in c.items():
        assert v == pytest.approx(-math.log(1 - conf) * theta)
    assert c[0.95] == pytest.approx(0.0433, abs=1e-4)
    assert c[0.99] == pytest.approx(0.0664, abs=1e-4)
    assert c[0.999] == pytest.approx(0.0997, abs=1e-4)


def test_p_value_decreases_with_information():
    pv = p_values(np.array([0.0, 0.02, 0.05, 0.1]), 1, 100)
    assert pv[0] == 1.0 and np.all(np.diff(pv) < 0)


def test_rejection_rate_known_case():
    thr = critical_values(1, 100, (0.95,))[0.95]
    s = pd.Series([0.0, 0.0, thr * 1.01, thr * 2])
    assert rejection_rates(s, 1, 100, (0.95,))[0.95] == pytest.approx(50.0)
    with pytest.raises(ValueError):
        rejection_rates(pd.Series([], dtype=float), 1, 100, (0.95,))


def test_rejection_rate_under_null_is_close_to_level():
    info = estimate_information_batch(simulate_efficient_market(2000, 400, 11), 1)
    rate = rejection_rates(pd.Series(info), 1, 400, (0.95,))[0.95]
    assert 2.5 < rate < 7.5


def test_ks_small_under_null_large_under_wrong_scale():
    info = estimate_information_batch(simulate_efficient_market(1000, 800, 3), 1)
    assert ks_statistic(info, 1, 800) < 0.05
    assert ks_statistic(info, 1, 100) > 0.5


def test_ks_critical_value_close_to_asymptotic_formula():
    assert ks_critical_value(1000, 0.05) == pytest.approx(1.358 / math.sqrt(1000), rel=0.05)
