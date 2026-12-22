"""All experiment parameters (module-level variables only)."""

# ---------------------------------------------------------------- general
RESULTS_DIR = "results"  # output directory for tables and static figures
SEED = 20211231  # random seed of every Monte Carlo run; not specified in the paper

# ------------------------------------------- Experiment 1: Theorem 2 bound
BOUND_Q_VALUES = (2, 3, 4, 5)  # free parameter q of Theorem 2 (integer >= 2); Sec. 3.2.1, Fig. 1
BOUND_P_J_L = 0.5  # prefix probability p_j^L used in Fig. 1; Sec. 3.2.1
BOUND_T = 1.0  # argument t of the characteristic function; Fig. 1 caption
BOUND_EPSILON = 1.0  # epsilon replaced by 1 for the asymptotic expression; Sec. 3.2.1
BOUND_LAH_ORDER = 4  # k in L(k, l) of eq. (10); the sum runs over l = 1..4
BOUND_N_MAX = 1000  # largest n_j on the plotted grid; Fig. 1
BOUND_N_TABLE = (200, 400, 600, 800, 1000)  # n_j values of the Fig. 1 table; Fig. 1
# Values of the Fig. 1 table (two decimals), columns = q = 2..5; Fig. 1
PAPER_BOUND_TABLE = {
    200: (0.02, 0.07, 0.26, 0.72),
    400: (0.01, 0.02, 0.07, 0.19),
    600: (0.00, 0.01, 0.03, 0.09),
    800: (0.00, 0.00, 0.01, 0.05),
    1000: (0.00, 0.00, 0.01, 0.03),
}
BOUND_ROUNDING = 0.005  # half unit of the two-decimal rounding of the paper's values
BOUND_REL_TOL = 0.10  # relative tolerance of a "reproduced" verdict

# ------------------------------------- Experiment 2: Monte Carlo, Figs 2-4
MC_N_TRAJECTORIES = 1000  # number of simulated trajectories per configuration; Sec. 3.2.2, Figs 2-4
MC_CONFIGS = ((1, 100), (2, 4000))  # (L, n) of Figs 2 and 3; Sec. 3.2.2
KS_L = 1  # pattern length of the Kolmogorov-Smirnov study; Fig. 4
KS_N_VALUES = (10, 20, 40, 60, 80, 150, 200, 300, 400, 600, 800, 1000)  # series lengths n; Fig. 4
KS_PAPER_LINES = (0.038, 0.043, 0.049)  # statistics quoted for p-values 5%, 1%, 0.1%; Fig. 4 caption
KS_ALPHAS = (0.05, 0.01, 0.001)  # p-values attached to KS_PAPER_LINES; Fig. 4 caption
KS_PAPER_VALUES = {  # KS statistic read from Fig. 4
    10: 0.099, 20: 0.085, 40: 0.071, 60: 0.054, 80: 0.042, 150: 0.036,
    200: 0.030, 300: 0.026, 400: 0.025, 600: 0.026, 800: 0.027, 1000: 0.025,
}
KS_N_REPLICATIONS = 200  # independent repetitions of the whole KS study for its mean/sd; not in the paper
KS_REL_TOL = 0.10  # relative tolerance of a "reproduced" verdict
KS_ABS_TOL = 0.010  # sampling noise of a KS statistic from 1,000 draws (about one s.d.); not in the paper
FIG_CDF_POINTS = {  # CDF values read from Figs 2 and 3: {(L, n): ((x, F(x)), ...)}
    (1, 100): ((0.01, 0.48), (0.02, 0.74), (0.07, 0.99)),
    (2, 4000): ((0.0005, 0.40), (0.001, 0.78), (0.0025, 1.00)),
}
MC_HIST_BINS = 25  # histogram bins of the simulated PDF; not specified in the paper

# --------------------------- Experiment 3: empirical test, 2021 daily data
EMP_L = 1  # pattern length; Sec. 4
EMP_N = 100  # rolling window of daily returns; Sec. 4
EMP_CONFIDENCES = (0.95, 0.99, 0.999)  # confidence levels of the test; Sec. 4, Fig. 6
EMP_START = "2021-01-01"  # first price date (the first window must lie in 2021); Sec. 4
EMP_END = "2021-12-31"  # last price date ("end December 2021"); Sec. 4
EMP_IDENTITY_DATE = "2021-12-31"  # as-of date identifying the intended security
# asset name -> (source, symbol); indices come from Yahoo Finance because the Dataloader and
# Massive do not serve index levels on this plan; stock and crypto come from the Dataloader.
EMP_ASSETS = {
    "CAC 40": ("yahoo", "^FCHI"),
    "Russell 2000": ("yahoo", "^RUT"),
    "Perficient": ("dataloader", "PRFT"),
    "BTC/USD": ("dataloader", "X:BTCUSD"),
}
EMP_ETF_SENSITIVITY = {"Russell 2000 (IWM ETF)": ("dataloader", "IWM")}  # robustness check; not in the paper
# Rejection rates reported in Sec. 4: asset -> {confidence: rate in %}
PAPER_REJECTION_RATES = {
    "CAC 40": {0.95: 60.8, 0.99: 31.0, 0.999: 4.4},
    "Russell 2000": {0.95: 0.0, 0.99: 0.0, 0.999: 0.0},
    "Perficient": {0.95: 57.0, 0.99: 15.2},
    "BTC/USD": {0.95: 4.2},
}
EMP_REJECTION_ABS_TOL = 5.0  # percentage points: paper rates have no stated dispersion; not in the paper
