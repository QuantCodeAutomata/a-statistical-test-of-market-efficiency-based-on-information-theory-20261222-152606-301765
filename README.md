# A statistical test of market efficiency based on information theory

Replication of Xavier Brouty and Matthieu Garcin, *A statistical test of market efficiency based on
information theory* (arXiv:2208.11976, 2022, https://arxiv.org/abs/2208.11976).

The paper measures the information contained in a series of price increases through the Shannon entropy of
its symbolic (up/down) representation. Under the efficient market hypothesis (EMH) the plug-in estimator
of market information `I_hat^{L+1}` follows asymptotically a gamma law `Gamma(2^{L-1}, 1/(ln(2) n))`, which gives
a statistical test of efficiency on a rolling window.

## Experiments

| Module | Content | Paper |
|---|---|---|
| `exp/exp1_error_bound.py` | Asymptotic bound of the error term `R(t, n_j)` for q = 2..5 | Theorem 2, Figure 1 |
| `exp/exp2_monte_carlo.py` | Simulated versus asymptotic law of `I_hat^{L+1}` under the EMH, KS statistic versus n | Figures 2, 3, 4 |
| `exp/exp3_empirical.py` | Rolling test (L = 1, n = 100) on CAC 40, Russell 2000, Perficient, BTC/USD in 2021 | Section 4, Figure 6 |

## Layout

- `src/`: `config.py` (all parameters), `error_bound.py`, `information.py` (estimator), `stats_test.py` (gamma law, p-values, KS), `plots.py`
- `data/`: `data_loader.py` (market data), `generate_synthetic.py` (iid fair Bernoulli series)
- `exp/`, `tests/`, `results/` (tables, PNG figures, `RESULTS.md`)

## Usage

```bash
pip install -r requirements.txt
cp .env.example .env        # fill in DATALOADER_API_KEY and MASSIVE_API_KEY (needed by exp3 and the market_data tests)
python -m pytest -m "not market_data"   # unit tests
python -m pytest                        # also the market-data tests
python -m exp.exp1_error_bound
python -m exp.exp2_monte_carlo          # about 20 s
python -m exp.exp3_empirical
./reproduce.sh                          # everything
```

All experiments run in the paper's configuration; no experiment was reduced. Experiment 2 additionally
repeats the Kolmogorov-Smirnov study `KS_N_REPLICATIONS` times to give the sampling dispersion of the statistic.

## Data

Stock (PRFT, dividend-adjusted) and crypto (X:BTCUSD) daily closes come from the QuantX Dataloader
(`https://quantx-api.limex.pro/apis/dataloader`). The index levels (CAC 40, Russell 2000) are not served by the
Dataloader on this plan and come from Yahoo Finance. Downloads are cached outside the repository (`/tmp/market_info_cache`).
The paper does not name its data provider.
