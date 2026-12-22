"""Asymptotic upper bound of the error term R(t, n_j) of Theorem 2 (paper eq. (10))."""

import math

import numpy as np


def lah_number(k: int, l: int) -> int:
    """Lah number L(k, l) = C(k-1, l-1) * k! / l! (Proposition 4)."""
    if k < 1 or not 1 <= l <= k:
        raise ValueError("need k >= 1 and 1 <= l <= k")
    return math.comb(k - 1, l - 1) * math.factorial(k) // math.factorial(l)


def asymptotic_error_bound(
    n_j: np.ndarray | float,
    q: int,
    p_j_l: float = 0.5,
    t: float = 1.0,
    epsilon: float = 1.0,
    lah_order: int = 4,
) -> np.ndarray | float:
    """Upper bound of |R(t, n_j)| of eq. (10); epsilon = 1 gives the asymptotic expression.

    bound = eps/96 * (q-1)^(1-1/q) * (4q-1)^3
            * sum_{l=1}^{4} |2^5 t p / (15 ln 2)|^l L(4, l) / (5 q l - 1)^(1/q)
            * n_j^(-2 + 1/(2q))
    """
    if q < 2 or int(q) != q:
        raise ValueError("q must be an integer >= 2")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    n_arr = np.asarray(n_j, dtype=float)
    if np.any(n_arr <= 0):
        raise ValueError("n_j must be positive")
    base = abs(2**5 * t * p_j_l / (15 * math.log(2)))
    series = sum(
        base**l * lah_number(lah_order, l) / (5 * q * l - 1) ** (1 / q)
        for l in range(1, lah_order + 1)
    )
    prefactor = epsilon / 96 * (q - 1) ** (1 - 1 / q) * (4 * q - 1) ** 3
    out = prefactor * series * n_arr ** (-2 + 1 / (2 * q))
    return float(out) if np.ndim(n_j) == 0 else out


def loglog_slope(n_grid: np.ndarray, bound: np.ndarray) -> float:
    """Least-squares slope of log(bound) against log(n_j)."""
    return float(np.polyfit(np.log(n_grid), np.log(bound), 1)[0])


def expected_slope(q: int) -> float:
    """Convergence exponent -(2 - 1/(2q)) of the bound in n_j."""
    return -(2 - 1 / (2 * q))
