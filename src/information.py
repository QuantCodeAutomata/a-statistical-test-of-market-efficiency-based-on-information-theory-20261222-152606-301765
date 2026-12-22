"""Plug-in estimator of the market information I^{L+1} (paper Section 2 and 3.1)."""

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view


def binary_increments(prices: pd.Series) -> pd.Series:
    """X_i = 1{P_i - P_{i-1} > 0}, indexed by the date of P_i (first price dropped)."""
    if prices.isna().any():
        raise ValueError("prices contain NaN")
    return (prices.diff().iloc[1:] > 0).astype(np.int8)


def _xlog2x(x: np.ndarray) -> np.ndarray:
    """x * log2(x) with the convention 0 * log2(0) = 0."""
    out = np.zeros_like(x, dtype=float)
    pos = x > 0
    out[pos] = x[pos] * np.log2(x[pos])
    return out


def estimate_information_batch(series: np.ndarray, L: int) -> np.ndarray:
    """Estimated market information I_hat^{L+1} for each row of a binary array.

    series: (N, n) array of 0/1 increments. Each row has n - L (prefix, suffix) pairs;
    p_i = n_i / (n - L), pi_i = m_i / n_i (contribution 0 when n_i = 0),
    I_hat = H_star - H with H_star = 1 + H^L (eq. (2)) and H the entropy of eq. (1).
    """
    x = np.atleast_2d(np.asarray(series))
    if L < 1 or x.shape[1] <= L:
        raise ValueError("need 1 <= L < n")
    if not np.isin(x, (0, 1)).all():
        raise ValueError("series must be binary")
    n_rows, n = x.shape
    m = n - L
    n_pref = 2**L
    code = np.zeros((n_rows, m), dtype=np.int64)
    for k in range(L):  # integer code of the length-L prefix X_t..X_{t+L-1}
        code += x[:, k : k + m].astype(np.int64) << (L - 1 - k)
    flat = (code + np.arange(n_rows)[:, None] * n_pref).ravel()
    suffix = x[:, L:].ravel().astype(float)
    size = n_rows * n_pref
    n_i = np.bincount(flat, minlength=size).reshape(n_rows, n_pref).astype(float)
    m_i = np.bincount(flat, weights=suffix, minlength=size).reshape(n_rows, n_pref)
    p = n_i / m
    pi = np.divide(m_i, n_i, out=np.zeros_like(m_i), where=n_i > 0)
    h_prefix = -_xlog2x(p).sum(axis=1)  # H^L
    h_next = -(_xlog2x(p * pi) + _xlog2x(p * (1 - pi))).sum(axis=1)  # H^{L+1}
    info = (1.0 + h_prefix) - h_next
    assert np.all(info > -1e-9), "Theorem 1: I_hat must be non-negative"
    return np.maximum(info, 0.0)


def estimate_information(increments: np.ndarray, L: int) -> float:
    """Estimated market information I_hat^{L+1} of one binary series."""
    return float(estimate_information_batch(np.asarray(increments)[None, :], L)[0])


def rolling_information(prices: pd.Series, n: int, L: int) -> pd.Series:
    """I_hat^{L+1} on the last n increments (n + 1 prices) at each date.

    The first value is at the date of the (n+1)-th price.
    """
    inc = binary_increments(prices)
    if len(inc) < n:
        raise ValueError("fewer than n increments available")
    windows = sliding_window_view(inc.to_numpy(), n)
    return pd.Series(estimate_information_batch(windows, L), index=inc.index[n - 1 :], name="information")
