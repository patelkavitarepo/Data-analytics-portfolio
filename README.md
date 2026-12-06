# Data Analytics Portfolio

Human-led research and AI-assisted software implementation, focused on reproducible data analysis, interactive applications, and honest evaluation of model failures.

## Explore the completed projects

| Project | What to explore | Technologies | Publication status |
| --- | --- | --- | --- |
| **002 · [Stock Volatility Lab](optiver-realized-volatility/README.md)** | Five-session volatility forecasts, chronological model comparisons, data-quality evidence and failure analysis. **[Open live dashboard](https://xvbzr4uzzp8.streamlit.app/)** | Python, pandas, NumPy, scikit-learn, Streamlit, Plotly, Parquet, pytest | Research v1.0 on `main`; v1.1 presentation update. Real Plotly daily stock prices; internal 2015 evaluation only. |
| **006 · [Synthetic Portfolio Research Showcase](markowitz-synthetic-showcase/README.md)** | Five reproducible investigations of portfolio-risk estimation, correlation changes and optimization stability. [Read the case study](markowitz-synthetic-showcase/CASE_STUDY.md). | Python, Streamlit, Plotly, pytest | Published synthetic-only v0.1.0 on `main`. **No empirical ETF performance demonstrated.** |
| **001 · [Stock Market Analytics Dashboard](https://github.com/patelkavitarepo/Data-analytics-portfolio/tree/feat/stock-market-dashboard/stock-market-dashboard)** | Historical stock comparisons, returns, rolling volatility, drawdowns and SQL-backed price exploration. | Python, SQLite/SQL, pandas, NumPy, Streamlit, Plotly | Completed implementation on `feat/stock-market-dashboard`; **not present on `main`**. Link opens its actual project branch. |

## Start with Stock Volatility Lab

**Question:** Can stock-specific models, with or without broad-market information, improve on a simple historical-volatility forecast?

Across **111,428 common stock-date observations and 482 stocks**, the stock-specific Ridge model recorded **0.5688 RMSPE**, versus **0.8774** for the historical baseline under conservative cleaning. Both learned models improved overall internal errors, but **both performed worse than the baseline on the highest-volatility outcomes**. These are historical internal findings, not live-market forecasting accuracy or investment performance.

The Ridge models **underpredict volatility on average**. Because RMSPE gives greater weight to errors on low-volatility outcomes, that tendency may influence the comparison; the evidence does not quantify how much, if any, of the improvement is caused by bias.

[Project summary and results chart](optiver-realized-volatility/README.md) · [Full results and retained failures](optiver-realized-volatility/research/forecast-D008/RESULTS.md) · [Human research decisions](optiver-realized-volatility/research/DECISIONS.md) · [Live historical-results dashboard](https://xvbzr4uzzp8.streamlit.app/)

## How the work is presented

Research questions, methodological approvals and interpretations are recorded separately from AI-generated implementation and recommendations. Project documentation links to source code, automated tests, provenance, measured results and limitations. Synthetic evidence is labeled explicitly; unfinished research on other branches is not presented as completed empirical work.

The live Stock Volatility Lab displays saved historical forecasts; it does not fetch current prices or train models during a visit. The original multi-stock vulnerability hypothesis remains a [future research extension](optiver-realized-volatility/research/DECISIONS.md#d010--2026-11-10--human-interpretation-of-d008-and-future-questions).
