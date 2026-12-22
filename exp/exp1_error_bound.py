"""Experiment 1: numerical evaluation of the Theorem 2 error bound (Figure 1)."""

import numpy as np
import pandas as pd

from src import config as C
from src.error_bound import asymptotic_error_bound, expected_slope, lah_number, loglog_slope
from src.plots import plot_error_bound


def verdict(value: float, paper: float) -> str:
    """Verdict against a two-decimal paper value: inside its rounding interval or within the
    relative tolerance is reproduced; within one rounding unit is partially reproduced."""
    diff = abs(value - paper)
    if diff <= C.BOUND_ROUNDING or diff <= C.BOUND_REL_TOL * abs(paper):
        return "reproduced"
    if diff <= 2 * C.BOUND_ROUNDING:
        return "partially reproduced"
    return "not reproduced"


def main() -> None:
    n_grid = np.arange(1, C.BOUND_N_MAX + 1)
    kwargs = dict(p_j_l=C.BOUND_P_J_L, t=C.BOUND_T, epsilon=C.BOUND_EPSILON, lah_order=C.BOUND_LAH_ORDER)
    bounds = {q: asymptotic_error_bound(n_grid, q, **kwargs) for q in C.BOUND_Q_VALUES}
    plot_error_bound(n_grid, bounds, f"{C.RESULTS_DIR}/fig1_error_bound.png")

    rows = []
    for n in C.BOUND_N_TABLE:
        for i, q in enumerate(C.BOUND_Q_VALUES):
            value = asymptotic_error_bound(n, q, **kwargs)
            paper = C.PAPER_BOUND_TABLE[n][i]
            rows.append(dict(n_j=n, q=q, bound=value, paper_value=paper, verdict=verdict(value, paper)))
    table = pd.DataFrame(rows)
    table.to_csv(f"{C.RESULTS_DIR}/exp1_bound_table.csv", index=False, float_format="%.5f")

    mask = n_grid >= min(C.BOUND_N_TABLE)
    slopes = pd.DataFrame([
        dict(q=q, fitted_slope=loglog_slope(n_grid[mask], bounds[q][mask]), expected_slope=expected_slope(q))
        for q in C.BOUND_Q_VALUES
    ])
    slopes.to_csv(f"{C.RESULTS_DIR}/exp1_slopes.csv", index=False, float_format="%.5f")

    ordered = all(bool(np.all(bounds[a] < bounds[b])) for a, b in zip(C.BOUND_Q_VALUES, C.BOUND_Q_VALUES[1:]))
    print("Lah numbers L(4, l):", [lah_number(4, l) for l in range(1, 5)])
    print(table.to_string(index=False))
    print(slopes.to_string(index=False))
    print("lower q gives a lower bound at every n_j of the grid:", ordered)


if __name__ == "__main__":
    main()
