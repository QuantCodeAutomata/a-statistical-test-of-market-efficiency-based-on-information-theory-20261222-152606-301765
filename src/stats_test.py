"""Asymptotic law of I_hat under the EMH and the statistical test (paper Sections 3.2.2, 3.3)."""

import math

import numpy as np
import pandas as pd
from scipy import stats


def null_distribution(L: int, n: int):
    """Frozen Gamma(k = 2^(L-1), theta = 1 / (ln(2) n)), eq. (11)."""
    if L < 1 or n < 1:
        raise ValueError("need L >= 1 and n >= 1")
    return stats.gamma(a=2 ** (L - 1), scale=1.0 / (math.log(2) * n))


def critical_values(L: int, n: int, confidences: tuple[float, ...]) -> dict[float, float]:
    """Thresholds of I_hat at each confidence level (quantiles of the null law)."""
    dist = null_distribution(L, n)
    return {c: float(dist.ppf(c)) for c in confidences}


def p_values(information: np.ndarray, L: int, n: int) -> np.ndarray:
    """p-value 1 - F(I_hat) of the null hypothesis I^{L+1} = 0."""
    return null_distribution(L, n).sf(np.asarray(information, dtype=float))


def rejection_rates(
    information: pd.Series, L: int, n: int, confidences: tuple[float, ...]
) -> dict[float, float]:
    """Percentage of dates at which the EMH is rejected (p-value < 1 - confidence)."""
    if len(information) == 0:
        raise ValueError("empty information series")
    pv = p_values(information.to_numpy(), L, n)
    return {c: 100.0 * float(np.mean(pv < 1.0 - c)) for c in confidences}


def ks_statistic(sample: np.ndarray, L: int, n: int) -> float:
    """One-sample KS statistic against the fully specified asymptotic gamma law."""
    return float(stats.kstest(sample, null_distribution(L, n).cdf).statistic)


def ks_critical_value(n_samples: int, alpha: float) -> float:
    """Exact one-sample KS critical statistic for sample size n_samples at p-value alpha."""
    return float(stats.kstwo.isf(alpha, n_samples))
