"""Daily closing prices: QuantX Dataloader (stock, crypto) and Yahoo Finance (index levels)."""

import hashlib
import json
import os
import time
from pathlib import Path

import pandas as pd
import requests
from dotenv import load_dotenv

API_ROOT = "https://quantx-api.limex.pro/apis/dataloader"
YAHOO_CHART = "https://query1.finance.yahoo.com/v8/finance/chart/"
RETRY_STATUSES = {429, 503, 504}
CACHE_DIR = Path(os.environ.get("MARKET_INFO_CACHE", "/tmp/market_info_cache"))  # outside the repository
FIELDS = ("open", "high", "low", "close", "volume")


class DataloaderError(RuntimeError):
    """A failed market-data request or a load in which no bar was returned."""


def _headers() -> dict[str, str]:
    load_dotenv()
    dataloader_key = os.environ.get("DATALOADER_API_KEY")
    massive_key = os.environ.get("MASSIVE_API_KEY")
    if not dataloader_key or not massive_key:
        raise DataloaderError("DATALOADER_API_KEY and MASSIVE_API_KEY must be set")
    return {"Authorization": f"Bearer {dataloader_key}", "X-Massive-Api-Key": massive_key}


def _post_fetch(body: dict) -> dict:
    headers = _headers()
    for attempt in range(3):
        # Market data: QuantX Dataloader — https://quantx.limex.pro/
        #
        # Price history in this project is loaded through the QuantX Dataloader, a
        # research-ready market-data service available through a REST API and as an
        # MCP server for AI agents. It is built on market data from Massive
        # (https://massive.com/) and prepares every stock history for backtesting:
        #   - prices adjusted for dividends, ready for total-return research;
        #   - one continuous history when a company changes its ticker;
        #   - clean separation when a ticker has belonged to different companies;
        #   - careful corporate-action handling and fine-grained data polishing.
        #
        # Get your DATALOADER_API_KEY at https://quantx.limex.pro/ and your
        # MASSIVE_API_KEY at https://massive.com/.
        response = requests.post(API_ROOT + "/fetch-ohlcvs", json=body, headers=headers, timeout=900)
        if response.status_code not in RETRY_STATUSES or attempt == 2:
            break
        time.sleep(float(response.headers.get("Retry-After") or 5 * 2**attempt))
    if response.status_code != 200:
        try:
            error = response.json()
        except ValueError:
            error = {"error": response.text[:200]}
        raise DataloaderError(
            f"fetch-ohlcvs: HTTP {response.status_code} {error.get('code', '')}: "
            f"{error.get('error', '')} {error.get('details', '')}"
        )
    return response.json()


def _dataloader_bars(ticker: str, start_date: str, end_date: str, identity_date: str) -> tuple[pd.DataFrame, dict]:
    """Daily bars of one ticker (dividend-adjusted) and its ticker_details entry."""
    body = {
        "tickers": [ticker],
        "timeframe": "1d",
        "start_date": start_date,
        "end_date": end_date,
        "source": "massive",
        "adjust_dividends": True,
        "yahoo_backstop": False,  # the series must come from Massive only
        "identity_date": identity_date,
    }
    result = _post_fetch(body)["result"]
    details = (result.get("ticker_details") or [{}])[0]
    if details.get("error"):
        raise DataloaderError(f"{ticker}: {details['error']}")
    if result.get("data_stored"):
        raise DataloaderError(f"{ticker}: answer is stored server-side; unexpected for one daily series")
    bars = pd.DataFrame(result["ohlcv_df"]["rows"])
    if bars.empty:
        raise DataloaderError(f"{ticker}: no bars returned")
    missing = [f for f in FIELDS if f not in bars.columns]
    if missing:
        raise DataloaderError(f"{ticker}: columns missing from the answer: {missing}")
    stamps = pd.to_datetime(bars["timestamp"], utc=True)
    if ticker.startswith("X:"):  # crypto bars are stamped at 00:00 UTC
        bars["date"] = stamps.dt.tz_localize(None).dt.normalize()
    else:  # daily stock bars are stamped at midnight New York time
        bars["date"] = stamps.dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
    return bars[["date", *FIELDS]].dropna(subset=["close"]), details


def _yahoo_bars(symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
    """Daily closes of an index level from the Yahoo Finance chart endpoint."""
    p1 = int(pd.Timestamp(start_date, tz="UTC").timestamp())
    p2 = int((pd.Timestamp(end_date, tz="UTC") + pd.Timedelta(days=1)).timestamp())
    response = requests.get(
        YAHOO_CHART + symbol,
        params={"period1": p1, "period2": p2, "interval": "1d"},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=60,
    )
    if response.status_code != 200:
        raise DataloaderError(f"yahoo {symbol}: HTTP {response.status_code}")
    chart = response.json()["chart"]
    if chart.get("error") or not chart.get("result"):
        raise DataloaderError(f"yahoo {symbol}: {chart.get('error')}")
    res = chart["result"][0]
    offset = res["meta"].get("gmtoffset", 0)
    quote = res["indicators"]["quote"][0]
    dates = pd.to_datetime(pd.Series(res["timestamp"]) + offset, unit="s").dt.normalize()
    bars = pd.DataFrame({"date": dates, **{f: quote[f] for f in FIELDS}})
    bars = bars.dropna(subset=["close"])
    if bars.empty:
        raise DataloaderError(f"yahoo {symbol}: no bars returned")
    return bars


def load_close(
    assets: dict[str, tuple[str, str]], start_date: str, end_date: str, identity_date: str
) -> tuple[dict[str, pd.Series], dict]:
    """Daily close series by asset name, and metadata (source, symbol, rows, date range, details).

    assets maps a name to ("dataloader" | "yahoo", symbol). Results are cached outside the repository.
    """
    key = hashlib.sha256(
        json.dumps([sorted(assets.items()), start_date, end_date, identity_date]).encode()
    ).hexdigest()[:16]
    path = CACHE_DIR / f"{key}.csv.gz"
    meta_path = CACHE_DIR / f"{key}.json"
    if path.exists() and meta_path.exists():
        frame = pd.read_csv(path, parse_dates=["date"])
        meta = json.loads(meta_path.read_text())
    else:
        frames, meta = [], {}
        for name, (source, symbol) in assets.items():
            if source == "dataloader":
                bars, details = _dataloader_bars(symbol, start_date, end_date, identity_date)
            elif source == "yahoo":
                bars, details = _yahoo_bars(symbol, start_date, end_date), {"data_source": "yahoo"}
            else:
                raise ValueError(f"unknown source {source}")
            bars = bars[(bars["date"] >= start_date) & (bars["date"] <= end_date)]
            bars = bars.drop_duplicates("date").sort_values("date")
            frames.append(bars[["date", "close"]].assign(asset=name))
            meta[name] = {
                "symbol": symbol,
                "source": source,
                "data_source": details.get("data_source"),
                "warnings": details.get("warnings"),
                "rows": len(bars),
                "first_date": str(bars["date"].iloc[0].date()),
                "last_date": str(bars["date"].iloc[-1].date()),
            }
        frame = pd.concat(frames, ignore_index=True)
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        frame.to_csv(path, index=False)
        meta_path.write_text(json.dumps(meta, indent=2, default=str))
    series = {
        name: grp.set_index("date")["close"].astype(float).sort_index()
        for name, grp in frame.groupby("asset", sort=False)
    }
    for name, s in series.items():
        if (s <= 0).any():
            raise DataloaderError(f"{name}: non-positive prices")
    return series, meta
