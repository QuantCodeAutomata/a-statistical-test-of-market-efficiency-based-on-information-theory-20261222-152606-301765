import numpy as np
import pytest

from src.information import rolling_information
from src.stats_test import rejection_rates

pytestmark = pytest.mark.market_data


def test_loaded_prices_are_positive_daily_series(market_slice):
    for name, s in market_slice.items():
        assert len(s) > 100 and (s > 0).all() and s.index.is_monotonic_increasing, name
    assert len(market_slice["BTC/USD"]) > len(market_slice["Perficient"])  # crypto trades 7/7


def test_rolling_information_on_loaded_data_is_valid(market_slice):
    for s in market_slice.values():
        info = rolling_information(s, 100, 1)
        assert len(info) == len(s) - 100 and np.all(info >= 0)
        rates = rejection_rates(info, 1, 100, (0.95, 0.99, 0.999))
        assert rates[0.95] >= rates[0.99] >= rates[0.999]
