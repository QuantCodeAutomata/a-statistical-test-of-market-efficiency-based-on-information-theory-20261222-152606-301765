"""Experiment 2: Monte Carlo validation of the asymptotic gamma law under the EMH (Figures 2-4)."""

import numpy as np
import pandas as pd

from data.generate_synthetic import simulate_efficient_market
from src import config as C
from src.information import estimate_information_batch
from src.plots import plot_ks, plot_pdf_cdf
from src.stats_test import ks_critical_value, ks_statistic, null_distribution


def simulate_information(L: int, n: int, seed: int) -> np.ndarray:
    """I_hat^{L+1} of N_TRAJECTORIES iid fair Bernoulli series of length n."""
    return estimate_information_batch(simulate_efficient_market(C.MC_N_TRAJECTORIES, n, seed), L)


def run_pdf_cdf() -> pd.DataFrame:
    """Figures 2 and 3: simulated versus asymptotic distribution for each (L, n)."""
    rows = []
    for i, (L, n) in enumerate(C.MC_CONFIGS):
        sample = simulate_information(L, n, C.SEED + i)
        dist = null_distribution(L, n)
        plot_pdf_cdf(sample, L, n, C.MC_HIST_BINS, f"{C.RESULTS_DIR}/fig{2 + i}_pdf_cdf_L{L}_n{n}.png")
        rows.append(dict(L=L, n=n, point="KS statistic", x=np.nan, simulated=ks_statistic(sample, L, n),
                         asymptotic=np.nan, paper=np.nan))
        for x, paper_cdf in C.FIG_CDF_POINTS[(L, n)]:
            rows.append(dict(L=L, n=n, point="CDF", x=x, simulated=float(np.mean(sample <= x)),
                             asymptotic=float(dist.cdf(x)), paper=paper_cdf))
        rows.append(dict(L=L, n=n, point="mean", x=np.nan, simulated=float(sample.mean()),
                         asymptotic=float(dist.mean()), paper=np.nan))
        rows.append(dict(L=L, n=n, point="max", x=np.nan, simulated=float(sample.max()),
                         asymptotic=np.nan, paper=np.nan))
    return pd.DataFrame(rows)


def verdict(value: float, paper: float) -> str:
    """Within the tolerance of KS sampling noise or the relative tolerance: reproduced."""
    diff = abs(value - paper)
    if diff <= C.KS_ABS_TOL or diff <= C.KS_REL_TOL * paper:
        return "reproduced"
    return "not reproduced" if diff > 0.5 * paper + C.KS_ABS_TOL else "partially reproduced"


def run_ks() -> pd.DataFrame:
    """Figure 4: KS statistic of I_hat^2 against Gamma(1, 1/(ln2 n)) for each n.

    One run (SEED) corresponds to the paper's single study; KS_N_REPLICATIONS independent repetitions
    give the mean and standard deviation of the statistic.
    """
    crit = [ks_critical_value(C.MC_N_TRAJECTORIES, a) for a in C.KS_ALPHAS]
    values = np.zeros((C.KS_N_REPLICATIONS, len(C.KS_N_VALUES)))
    for r in range(C.KS_N_REPLICATIONS):
        for j, n in enumerate(C.KS_N_VALUES):
            seed = C.SEED + 1000 * (r + 1) + j
            values[r, j] = ks_statistic(simulate_information(C.KS_L, n, seed), C.KS_L, n)
    rows = []
    for j, n in enumerate(C.KS_N_VALUES):
        rows.append(dict(
            n=n, ks_single_run=values[0, j], ks_mean=values[:, j].mean(), ks_std=values[:, j].std(ddof=1),
            frac_below_5pct_line=float(np.mean(values[:, j] < crit[0])), paper=C.KS_PAPER_VALUES[n],
            verdict_single=verdict(values[0, j], C.KS_PAPER_VALUES[n]),
            verdict_mean=verdict(values[:, j].mean(), C.KS_PAPER_VALUES[n]),
        ))
    table = pd.DataFrame(rows)
    plot_ks(list(table["n"]), list(table["ks_single_run"]), list(table["ks_mean"]), C.KS_PAPER_LINES,
            f"{C.RESULTS_DIR}/fig4_ks_statistic.png")
    print("exact one-sample KS critical values for 1000 draws (5%, 1%, 0.1%):", np.round(crit, 4))
    return table


def main() -> None:
    pdf_table = run_pdf_cdf()
    pdf_table.to_csv(f"{C.RESULTS_DIR}/exp2_pdf_cdf_checks.csv", index=False, float_format="%.6g")
    print(pdf_table.to_string(index=False))
    ks_table = run_ks()
    ks_table.to_csv(f"{C.RESULTS_DIR}/exp2_ks_table.csv", index=False, float_format="%.5f")
    print(ks_table.to_string(index=False))


if __name__ == "__main__":
    main()
