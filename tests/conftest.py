"""Shared fixtures and markers."""

import os

import pandas as pd
import pytest
from dotenv import load_dotenv

from data.data_loader import load_close

load_dotenv()


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "market_data: needs live market data (DATALOADER_API_KEY, MASSIVE_API_KEY)")


@pytest.fixture(scope="session")
def market_slice(request: pytest.FixtureRequest) -> dict[str, pd.Series]:
    """Reduced slice (PRFT and BTC/USD, mid-2021 to end 2021) loaded once through the data loader."""
    if not (os.environ.get("DATALOADER_API_KEY") and os.environ.get("MASSIVE_API_KEY")):
        pytest.skip("DATALOADER_API_KEY / MASSIVE_API_KEY not set")
    assets = {"Perficient": ("dataloader", "PRFT"), "BTC/USD": ("dataloader", "X:BTCUSD")}
    series, _ = load_close(assets, "2021-07-01", "2021-12-31", "2021-12-31")
    return series
