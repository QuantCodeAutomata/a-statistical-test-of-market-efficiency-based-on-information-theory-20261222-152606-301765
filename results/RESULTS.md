# Results: A statistical test of market efficiency based on information theory

Paper: Xavier Brouty and Matthieu Garcin, *A statistical test of market efficiency based on information theory*,
arXiv:2208.11976 (2022), https://arxiv.org/abs/2208.11976.

Verdict rules: "reproduced" when the value is within the rounding or stated dispersion of the paper's value or within 10 %
of it; "not reproduced" when the difference is material (more than 50 % and beyond the rounding or sampling noise);
otherwise "partially reproduced". Files: `exp1_bound_table.csv`, `exp1_slopes.csv`, `exp2_pdf_cdf_checks.csv`,
`exp2_ks_table.csv`, `exp3_rejection_rates.csv`, `exp3_information_summary.csv`, and figures `fig1`-`fig4`, `fig6`.

## Numerical evaluation of the asymptotic error bound for the approximation of the characteristic-function summands (Theorem 2, Figure 1)

Equation (10) with epsilon = 1, p_j^L = 1/2, t = 1, Lah numbers L(4, l) = 24, 36, 12, 1 (`fig1_error_bound.png`).
Bound at n_j = 200 for q = 2, 3, 4, 5: 0.0137, 0.0757, 0.2699, 0.7306 (paper: 0.02, 0.07, 0.26, 0.72).

| n_j | q=2 | q=3 | q=4 | q=5 |
|---|---|---|---|---|
| 200 | 0.0137 (paper 0.02) | 0.0757 (0.07) | 0.2699 (0.26) | 0.7306 (0.72) |
| 400 | 0.0041 (0.01) | 0.0212 (0.02) | 0.0736 (0.07) | 0.1958 (0.19) |
| 600 | 0.0020 (0.00) | 0.0101 (0.01) | 0.0344 (0.03) | 0.0906 (0.09) |
| 800 | 0.0012 (0.00) | 0.0060 (0.00) | 0.0201 (0.01) | 0.0525 (0.05) |
| 1000 | 0.0008 (0.00) | 0.0040 (0.00) | 0.0132 (0.01) | 0.0343 (0.03) |

Verdicts (`exp1_bound_table.csv`): 16 of 20 cells reproduced; partially reproduced: (200, q=2), (400, q=2), (800, q=3);
not reproduced: (800, q=4), 0.0201 against 0.01. Log-log slopes of the bound over n_j in [1, 1000] equal
-1.75, -1.8333, -1.875, -1.90 for q = 2..5, i.e. -(2 - 1/(2q)) exactly (`exp1_slopes.csv`): reproduced, including
O(n_j^-1.75) for q = 2. The bound increases with q at every n_j of the grid: reproduced.
The paper's 0.01 for q = 4 at n_j = 800 is inconsistent with the paper's own rate: the paper's 0.07 at n_j = 400 decaying as
n_j^-1.875 gives at least 0.0177 at n_j = 800, which is what the formula returns; the differences in the other cells
are of the size of the two-decimal rounding and of reading the values from a plot.

## Monte Carlo validation of the asymptotic gamma distribution of the market information estimator under the EMH, with Kolmogorov-Smirnov tests (Figures 2, 3, 4)

1,000 iid fair Bernoulli trajectories per configuration, seed fixed in `src/config.py`.

Figures 2 and 3 (`fig2_pdf_cdf_L1_n100.png`, `fig3_pdf_cdf_L2_n4000.png`, `exp2_pdf_cdf_checks.csv`): CDF of the simulation
at the points read from the paper's figures.

| (L, n) | x | simulated CDF | asymptotic CDF | paper |
|---|---|---|---|---|
| (1, 100) | 0.01 | 0.483 | 0.500 | 0.48 |
| (1, 100) | 0.02 | 0.723 | 0.750 | 0.74 |
| (1, 100) | 0.07 | 0.994 | 0.992 | 0.99 |
| (2, 4000) | 0.0005 | 0.424 | 0.403 | 0.40 |
| (2, 4000) | 0.001 | 0.775 | 0.764 | 0.78 |
| (2, 4000) | 0.0025 | 0.991 | 0.992 | 1.00 |

All six points agree with the paper within 0.03 (sampling noise of a 1,000-sample CDF is about 0.015): reproduced. The KS statistic of
the single run is 0.047 for (L=1, n=100) and 0.034 for (L=2, n=4000). The sample means (0.01531 and 0.000705) are close to
the gamma means (0.01443 and 0.000721). The simulated maxima (0.089, 0.0043) exceed the supports read from the paper's
figures (about 0.07-0.08 and 0.003), which is expected for the largest of 1,000 draws of a distribution with an exponential tail
(L = 1) and a gamma tail (L = 2). The distribution is a gamma with shape 1 for L=1 (mode at 0) and shape 2 for L=2 (unimodal).

Figure 4 (`fig4_ks_statistic.png`, `exp2_ks_table.csv`): KS statistic of `I_hat^2` against the fully specified `Gamma(1, 1/(ln(2) n))`.
Columns: single run (as in the paper's single study), mean and standard deviation over 200 independent repetitions.

| n | paper | single run | mean (sd) | share of repetitions below 0.038 |
|---|---|---|---|---|
| 10 | 0.099 | 0.247 | 0.207 (0.014) | 0.000 |
| 20 | 0.085 | 0.111 | 0.112 (0.013) | 0.000 |
| 40 | 0.071 | 0.063 | 0.069 (0.010) | 0.000 |
| 60 | 0.054 | 0.055 | 0.055 (0.010) | 0.130 |
| 80 | 0.042 | 0.041 | 0.047 (0.010) | 0.390 |
| 150 | 0.036 | 0.040 | 0.037 (0.008) | 0.730 |
| 200 | 0.030 | 0.027 | 0.036 (0.010) | 0.755 |
| 300 | 0.026 | 0.044 | 0.032 (0.008) | 0.870 |
| 400 | 0.025 | 0.019 | 0.032 (0.008) | 0.920 |
| 600 | 0.026 | 0.024 | 0.029 (0.008) | 0.935 |
| 800 | 0.027 | 0.026 | 0.029 (0.009) | 0.895 |
| 1000 | 0.025 | 0.018 | 0.029 (0.008) | 0.930 |

Verdicts (tolerance: 0.01, about one standard deviation of the statistic, or 10 %): single run 9 reproduced, 2 partially
reproduced (n = 20, 300), 1 not reproduced (n = 10); mean over repetitions 10 reproduced, 1 partially reproduced (n = 20), 1 not
reproduced (n = 10). The qualitative result holds: the statistic decreases with n, stays above 0.038 for n <= 60 on average, and
stabilises around 0.03 for n >= 200; the average statistic is at or below the paper's 5 % line (0.038) from n = 150 on.
The exact one-sample KS critical values for 1,000 draws are 0.0428, 0.0513, 0.0615 (5 %, 1 %, 0.1 %), against 0.038, 0.043, 0.049
quoted in the paper; the paper's lines are drawn in the figure. Against the exact 5 % value, 0.0428, the mean statistic is below the line from n = 80
(0.047 is slightly above; 0.037 at n = 150). The value at n = 10 (0.21 against 0.099) is not explained: with the estimator
normalised by n - L (the only normalisation for which the prefix probabilities sum to one) a series of 10 draws gives
nine (prefix, suffix) pairs and a strongly discrete distribution of `I_hat^2`, hence a large KS distance to a continuous law; a slice test of
the alternative normalisation n_i / n made the statistic larger (0.55), so the cause of the gap was not identified.

## Empirical test of market efficiency on CAC 40, Russell 2000, Perficient stock, and BTC/USD in 2021 with a rolling-window market information estimator

L = 1, n = 100 daily returns (101 prices) per window, gamma thresholds 0.0432, 0.0664, 0.0997 at 95 %, 99 %, 99.9 %
(`fig6_market_information.png`, `exp3_rejection_rates.csv`, `exp3_information_summary.csv`). Display periods: 26 May 2021
(27 May for the Russell 2000 and Perficient) to 31 December 2021; BTC/USD 11 April to 31 December 2021.

| Asset (dates) | Level | Rejection rate | Paper | Verdict |
|---|---|---|---|---|
| CAC 40 (158) | 95 % | 60.1 % | 60.8 % | reproduced |
| CAC 40 | 99 % | 32.3 % | 31.0 % | reproduced |
| CAC 40 | 99.9 % | 4.4 % | 4.4 % | reproduced |
| Russell 2000 (152) | 95 / 99 / 99.9 % | 0 / 0 / 0 % | never rejected | reproduced |
| Perficient (152) | 95 % | 55.9 % | 57.0 % | reproduced |
| Perficient | 99 % | 14.5 % | 15.2 % | reproduced |
| BTC/USD (265) | 95 % | 1.9 % | 4.2 % | partially reproduced |

The rejection-rate verdicts use a tolerance of 5 percentage points because the paper gives no dispersion; the CAC 40 and Perficient
rates differ from the paper's by at most 1.3 points. The BTC/USD rate differs by 2.3 points, which is 5 dates out of 265
against 11 in the paper, and its relative gap (55 %) exceeds 50 %, so the verdict is partially reproduced rather than reproduced.
Information levels (`exp3_information_summary.csv`): mean 0.053 (CAC 40, range 0.008-0.110), 0.047 (Perficient, 0.017-0.084),
0.0078 (Russell 2000, 0.0001-0.022), 0.0149 (BTC/USD, 0.0008-0.059). Russell 2000 and BTC/USD have lower information than CAC 40 and
Perficient, as in the paper. The paper's CAC 40 range of about 0.018-0.068 is narrower than ours (0.008-0.110); the paper's range
refers to the dates it lists, not to the whole period, so this is not a contradiction. The CAC 40 figures at individual dates
and the rank reversal between CAC 40 and Perficient were not compared date by date.
Sensitivity: the IWM ETF in place of the Russell 2000 index gives no rejection at any level (mean 0.0066).

## Deviations from the paper

- Data source: the paper does not name its provider. Perficient (PRFT, dividend-adjusted) and BTC/USD (X:BTCUSD) come from the
  QuantX Dataloader with `data_source = massive`; the Dataloader flags that BTC/USD is loaded as a single symbol without
  adjustment, which does not matter for a crypto close. The CAC 40 (^FCHI) and Russell 2000 (^RUT) levels come from Yahoo
  Finance, because Massive index symbols (I:FCHI, I:RUT) are not authorised (NOT_AUTHORIZED) and the Dataloader does not serve Yahoo index symbols. These two
  series differ in source from the other two. Whether the paper uses adjusted or raw closes is not stated; dividend-adjusted closes
  are used for PRFT (an increase indicator can differ from the raw close on ex-dividend dates).
- Sample: first estimation dates are 26 May 2021 (CAC 40), 27 May 2021 (Russell 2000, Perficient) and 11 April 2021 (BTC/USD);
  the last date is 31 December 2021 (the paper says "end December 2021"). Prices start on the first 2021 trading day, so the first
  window lies entirely in 2021. The 100-return window counts trading days of each series (7/7 for BTC/USD).
- Price increases: a zero change counts as a non-increase, X_i = 1{P_i - P_{i-1} > 0}.
- Experiment 1: the paper's printed table is used for the verdicts; equation (10) is implemented as printed with epsilon = 1.
- Experiment 2: the estimator uses n - L prefix observations per series (p_i = n_i / (n - L)); the paper does not specify
  n_i / n versus n_i / (n - L). The 1,000 trajectories are drawn independently for each n. The KS reference lines of the paper
  (0.038, 0.043, 0.049) differ from the exact values for 1,000 draws (0.0428, 0.0513, 0.0615); the paper does not explain its values.
  The 200 repetitions of the study are an addition to quantify sampling noise.
- Experiment 2: the gap at n = 10 (and the partial agreement at n = 20) is not explained (see above).
- Experiment 3: the BTC/USD rejection rate at 95 % (1.9 % against 4.2 %) is not explained; the data provider and the exact
  closing convention of the paper's BTC/USD series are unknown.

## Not reproduced

- The date-specific values of the information series quoted in the discussion of Figure 6 (for example CAC 40 on 27/07/2021, 25/09/2021, 25/11/2021)
  and the monthly rank comparison between CAC 40 and Perficient were not compared one by one; Figure 6 is reproduced as a figure only.
- The exact (non-asymptotic) distribution of the estimator and the proofs of the paper are not part of the replicated experiments.
