# Guide for coding agents

Implements the replication of Brouty and Garcin, "A statistical test of market efficiency based on information theory"
(arXiv:2208.11976, 2022): the plug-in market information estimator `I_hat^{L+1}`, its asymptotic gamma law under the efficient market
hypothesis, and the rolling-window test.

## Layout
- `src/config.py`: every experiment parameter (module-level variables, with meaning, unit and source).
- `src/error_bound.py` (Theorem 2 bound), `src/information.py` (estimator, rolling window), `src/stats_test.py` (gamma law, p-values, KS), `src/plots.py` (PNG figures).
- `data/data_loader.py` (QuantX Dataloader for PRFT and BTC/USD, Yahoo Finance for index levels; cache in `/tmp`), `data/generate_synthetic.py` (iid fair Bernoulli series).
- `exp/exp1_error_bound.py`, `exp/exp2_monte_carlo.py`, `exp/exp3_empirical.py`; `tests/`; `results/` (aggregate tables, PNG figures, `RESULTS.md`).

## Commands
- Setup: `pip install -r requirements.txt`; copy `.env.example` to `.env` and fill in the keys (never commit `.env`).
- Tests: `python -m pytest -m "not market_data"` (unit tests); `python -m pytest` also runs the market-data tests (skipped without keys).
- Experiments (paper configuration; there is no reduced mode): `python -m exp.exp1_error_bound`, `python -m exp.exp2_monte_carlo`, `python -m exp.exp3_empirical`, or `./reproduce.sh`.
- Experiment commands overwrite the files in `results/`; after a rerun, check the numbers and verdicts in `results/RESULTS.md` against the new files and update them by hand.

## Conventions
- Parameters only in `src/config.py`; market data only through `data/data_loader.py`; synthetic data only through `data/generate_synthetic.py`.
- Unit tests use synthetic inputs; tests marked `market_data` use a small cached slice and skip without API keys.
- No raw or market-derived time series, caches or `.html` files in the repository; `results/` holds aggregate tables and static images only.
