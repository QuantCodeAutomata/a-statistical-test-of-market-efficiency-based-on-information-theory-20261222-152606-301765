"""Static figures (PNG) for the three experiments."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.stats_test import null_distribution


def plot_error_bound(n_grid: np.ndarray, bounds: dict[int, np.ndarray], path: str) -> None:
    """Figure 1: asymptotic upper bound of |R(t, n_j)| for several q."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for q, b in bounds.items():
        ax.plot(n_grid, b, label=f"q = {q}")
    ax.set_ylim(0, 1)
    ax.set_xlabel("$n_j$")
    ax.set_ylabel("asymptotic upper bound of $|R(t, n_j)|$")
    ax.set_title("Theorem 2 error bound ($p_j^L=1/2$, $t=1$, $\\varepsilon=1$)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_pdf_cdf(sample: np.ndarray, L: int, n: int, bins: int, path: str) -> None:
    """Figures 2 and 3: simulated versus asymptotic gamma PDF and CDF."""
    dist = null_distribution(L, n)
    grid = np.linspace(0, max(sample.max(), dist.ppf(0.999)), 400)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].hist(sample, bins=bins, density=True, alpha=0.5, label="simulation")
    axes[0].plot(grid, dist.pdf(grid), "r", label="asymptotic gamma")
    axes[0].set_title(f"PDF, L={L}, n={n}")
    axes[0].set_xlabel("$\\hat I^{L+1}$")
    axes[0].set_ylabel("density")
    axes[1].step(np.sort(sample), np.arange(1, len(sample) + 1) / len(sample), where="post", label="simulation")
    axes[1].plot(grid, dist.cdf(grid), "r", label="asymptotic gamma")
    axes[1].set_title(f"CDF, L={L}, n={n}")
    axes[1].set_xlabel("$\\hat I^{L+1}$")
    axes[1].set_ylabel("cumulative probability")
    for ax in axes:
        ax.legend()
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_ks(n_values: list[int], ks: list[float], ks_mean: list[float], lines: tuple[float, ...], path: str) -> None:
    """Figure 4: KS statistic versus n with the 5%, 1% and 0.1% reference lines."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(n_values, ks, "o-", label="single run")
    ax.plot(n_values, ks_mean, "s--", label="mean over repetitions")
    for line, alpha in zip(lines, ("5%", "1%", "0.1%")):
        ax.axhline(line, color="grey", lw=0.8)
        ax.text(n_values[-1], line, f" p={alpha}", va="bottom", ha="right", fontsize=8)
    ax.set_xlabel("n")
    ax.set_ylabel("Kolmogorov-Smirnov statistic")
    ax.set_title("KS statistic, simulated $\\hat I^2$ vs asymptotic gamma (L=1)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_information(series: dict[str, pd.Series], thresholds: dict[float, float], path: str) -> None:
    """Figure 6: rolling market information per asset with the confidence thresholds."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 7))
    for ax, (name, s) in zip(axes.ravel(), series.items()):
        ax.plot(s.index, s.values, lw=1.2)
        for c, thr in thresholds.items():
            ax.axhline(thr, color="grey", lw=0.8)
            ax.text(s.index[0], thr, f" {c:.1%}", va="bottom", fontsize=7, color="grey")
        ax.set_title(name)
        ax.set_ylabel("estimated information $\\hat I^2$")
        ax.set_xlabel("date")
        ax.tick_params(axis="x", rotation=30)
        ax.grid(alpha=0.3)
    fig.suptitle("Market information on a rolling window of n=100 daily returns (L=1)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
