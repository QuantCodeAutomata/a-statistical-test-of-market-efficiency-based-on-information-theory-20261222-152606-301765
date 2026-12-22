"""Experiment 3: rolling-window test of market efficiency on 2021 daily data (Figure 6, Section 4)."""

import pandas as pd

from data.data_loader import load_close
from src import config as C
from src.information import rolling_information
from src.plots import plot_information
from src.stats_test import critical_values, rejection_rates


def main() -> None:
    assets = {**C.EMP_ASSETS, **C.EMP_ETF_SENSITIVITY}
    prices, meta = load_close(assets, C.EMP_START, C.EMP_END, C.EMP_IDENTITY_DATE)
    for name, m in meta.items():
        print(name, m)
    info = {name: rolling_information(s, C.EMP_N, C.EMP_L) for name, s in prices.items()}
    thresholds = critical_values(C.EMP_L, C.EMP_N, C.EMP_CONFIDENCES)
    print("thresholds:", thresholds)

    rows, summary = [], []
    for name, series in info.items():
        # the paper's display period starts at the end of May for the indices and the stock
        shown = series[series.index >= "2021-05-26"] if name != "BTC/USD" else series[series.index >= "2021-04-11"]
        rates = rejection_rates(shown, C.EMP_L, C.EMP_N, C.EMP_CONFIDENCES)
        summary.append(dict(asset=name, symbol=meta[name]["symbol"], data_source=meta[name]["data_source"],
                            first_date=shown.index[0].date(), last_date=shown.index[-1].date(), n_dates=len(shown),
                            min_info=shown.min(), mean_info=shown.mean(), max_info=shown.max()))
        for c in C.EMP_CONFIDENCES:
            paper = C.PAPER_REJECTION_RATES.get(name, {}).get(c)
            rows.append(dict(asset=name, confidence=c, threshold=thresholds[c], rejection_rate_pct=rates[c],
                             paper_pct=paper, abs_diff_pp=None if paper is None else abs(rates[c] - paper),
                             verdict=None if paper is None else
                             ("reproduced" if abs(rates[c] - paper) <= C.EMP_REJECTION_ABS_TOL else "not reproduced")))
        info[name] = shown
    pd.DataFrame(rows).to_csv(f"{C.RESULTS_DIR}/exp3_rejection_rates.csv", index=False, float_format="%.4f")
    pd.DataFrame(summary).to_csv(f"{C.RESULTS_DIR}/exp3_information_summary.csv", index=False, float_format="%.5f")
    plot_information({k: v for k, v in info.items() if k in C.EMP_ASSETS}, thresholds,
                     f"{C.RESULTS_DIR}/fig6_market_information.png")
    print(pd.DataFrame(rows).to_string(index=False))
    print(pd.DataFrame(summary).to_string(index=False))


if __name__ == "__main__":
    main()
