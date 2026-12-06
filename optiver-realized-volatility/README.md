# Stock Volatility Lab · Project 002

**Daily stock volatility prediction and model failure analysis**

Human-led quantitative research · AI-assisted implementation

**[Explore the live dashboard](https://xvbzr4uzzp8.streamlit.app/)** · [Detailed results](research/forecast-D008/RESULTS.md) · [Technical guide](TECHNICAL_GUIDE.md)

## Research question

Can stock-specific models, with or without broad-market information, improve on a simple historical-volatility forecast—and when do they fail?

## Data and methods

The source is **Plotly daily stock OHLCV prices**, not Optiver intraday competition data. Modeling uses **2013–2015**; **2016–2018 remains reserved** for separately approved evaluation. The original Optiver folder name is retained for stable deployment and research links.

At each closing price, the target is the next **five trading sessions' close-to-close variation**: `sqrt(sum(next five daily log returns squared))`, without annualization or centering.

<a id="method-and-leakage-controls"></a>

- **M0:** a 20-session historical-volatility baseline.
- **M1:** per-stock Ridge regression using historical volatility, returns and downside variation.
- **M2:** the same Ridge approach plus broad-market features, excluding the focal stock from market aggregates.

Expanding 2014 tuning and quarterly 2015 evaluation use training-only scaling and labels that finish before validation begins. Narrow and conservative quality masks are compared on identical headline observations. The dashboard reads saved forecasts; it does not train or fetch current prices.

## Results at a glance

**2015 internal evaluation: 111,428 common stock-date observations across 482 stocks.** Lower errors are better.

![2015 internal comparison: stock-specific Ridge has the lowest RMSPE; stock plus market has the lowest MAE and RMSE under both cleaning policies.](research/forecast-D008/results/model-comparison.png)

| Conservative cleaning | RMSPE ↓ | MAE, pp ↓ | RMSE, pp ↓ | Bias, pp |
| --- | ---: | ---: | ---: | ---: |
| M0 · Historical volatility | 0.8774 | 1.3722 | 2.0146 | +0.2188 |
| M1 · Stock-specific Ridge | 0.5688 | 1.1973 | 1.8995 | −0.5454 |
| M2 · Stock + market Ridge | 0.5765 | 1.1865 | 1.8714 | −0.4761 |

RMSPE is a ratio (the chart displays percent). MAE, RMSE and bias are unannualized five-session volatility **percentage points**. Bias is `mean(forecast − actual)`; negative values indicate average underprediction.

<a id="bias-metric-tradeoffs-and-high-volatility-failures"></a>

Both Ridge models improve overall internal errors versus M0. M1's RMSPE is **35.2% lower**, while M2 has the lowest MAE/RMSE. RMSPE emphasizes relative misses on quiet outcomes; MAE measures absolute misses and RMSE penalizes large absolute misses more strongly. Both Ridge models underpredict on average, which may influence this comparison; no portion of the RMSPE improvement has been attributed to bias. [Metric disagreements and uncertainty](research/forecast-D008/RESULTS.md#why-rmspe-and-absolute-errors-disagree).

**The important failure:** both Ridge models are worse than the baseline on all three error metrics in the highest-volatility outcome band, defined using the 2014 target 90th percentile. RMSE there is **3.7986 / 4.3999 / 4.3142 pp** for M0/M1/M2. This is a retrospective diagnostic, not a forecast-time warning. [Concrete failures and evidence](research/forecast-D008/RESULTS.md#actual-retained-failure-cases).

## Technologies

Python · pandas · NumPy · scikit-learn · Streamlit · Plotly · PyArrow/Parquet · pytest

## Limitations

This short, previously explored history supports **internal research evidence**, not independent future-market accuracy or investment performance. Overlapping targets limit independence. Retrospective cleaning, incomplete coverage, survivorship and uncertain corporate-action adjustments limit historical realism; close-only variation misses intraday risk. Quiet targets strongly influence RMSPE and remain included. Log-target fits are exponentiated without retransformation correction; this may matter, but the causes of bias and extreme-outcome failures are not established. The market-feature advantage is uncertain, and the advanced conditional reference-stock hypothesis remains untested.

## Documentation

<a id="open-the-dashboard"></a>
<a id="current-deployment-references"></a>
<a id="reproduce-training-and-analysis"></a>
<a id="checks"></a>
<a id="preserved-research-and-authorship"></a>

- [Technical guide](TECHNICAL_GUIDE.md): local setup, current deployment references, reproducibility commands and validation evidence.
- [Full results](research/forecast-D008/RESULTS.md): both cleaning policies, coverage, uncertainty, metric disagreements and retained failures.
- [Human research decisions](research/DECISIONS.md) and [frozen exploratory foundation](research/feasibility-D006/README.md): hypotheses, choices and evidence leading to the experiment.

**Presentation v1.1; underlying research and forecasting models v1.0.**
