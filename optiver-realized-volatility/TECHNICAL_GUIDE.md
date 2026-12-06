# Technical guide and complete v1.1 reference

Local setup, deployment references, leakage controls, reproduction commands, validation records and research provenance are retained below in full from the README at commit `2784a8b9da3f81cfc0ec09a4522ce07ac028cd5d`. Numerical findings and historical verification claims are unchanged.

[Concise project overview](README.md) | [Local dashboard setup](#open-the-dashboard) | [Deployment references](#current-deployment-references) | [Reproduce analysis](#reproduce-training-and-analysis) | [Validation](#checks) | [Research and authorship](#preserved-research-and-authorship)

For maintainers: [folder migration proposal](FOLDER_MIGRATION_PLAN.md) and [technical audit proposal](TECHNICAL_AUDIT_PROPOSAL.md). Neither has been implemented. The audit remains subject to separate research approval; this documentation cleanup does not begin D013.

Repository maintenance reviews: [Project 001 safe-merge requirements](../docs/PROJECT_001_MERGE_REVIEW.md) and [branch inventory](../docs/BRANCH_INVENTORY.md). These are review records, not changes to other projects or authorizations to merge/delete.

## Preserved full reference

# Stock Volatility Lab · Project 002

**Daily Stock Volatility Prediction and Model Failure Analysis**

Human-led research · AI-assisted implementation. **v1.1 presentation update; research/models remain v1.0.**

Can stock-specific models improve on a simple historical-volatility forecast—and where do they fail? This completed quantitative research project compares a historical baseline with two Ridge models, forecasts the next **five trading sessions**, and makes data-quality decisions, metric tradeoffs and failure cases inspectable.

**[Open the live dashboard](https://xvbzr4uzzp8.streamlit.app/)** · [Full results](research/forecast-D008/RESULTS.md) · [Human decisions](research/DECISIONS.md) · [v1.1 change notes](RELEASE_NOTES_v1.1.md)

**Technologies:** Python · pandas · NumPy · scikit-learn (Ridge) · Streamlit · Plotly · PyArrow/Parquet · pytest.

**Data:** Plotly's historical **daily stock OHLCV prices**, from [`all_stocks_5yr.csv`](https://github.com/plotly/datasets/blob/0c447c47b757ad74edecab31f0d72f849d2e67c2/all_stocks_5yr.csv). This is **not Optiver intraday competition data**. The legacy folder name records the project's original direction; [the source decision](research/DECISIONS.md#d002--2026-11-09--daily-data-pilot-approval-human-supplied) and [archived Optiver foundation](README_OPTIVER_FOUNDATION.md) preserve that history. Modeling uses only **2013–2015**; **2016–2018 remains reserved** for separately approved evaluation.

## Results at a glance

Actual **2015 internal evaluation**, on the same **111,428 stock-date observations across 482 stocks** for every model and both cleaning policies. Lower errors are better.

![2015 internal results: stock-specific Ridge has the lowest RMSPE; stock plus market has the lowest MAE and RMSE under both cleaning policies.](research/forecast-D008/results/model-comparison.png)

The chart shows RMSPE as **percent**; the table shows its **ratio** (0.5688 = 56.88%). MAE/RMSE and bias are unannualized five-session volatility **percentage points**, not stock-return or dollar errors.

| Conservative cleaning | RMSPE ↓ | MAE, pp ↓ | RMSE, pp ↓ | Signed bias, pp |
| --- | ---: | ---: | ---: | ---: |
| M0 · 20-session historical volatility | 0.8774 | 1.3722 | 2.0146 | +0.2188 |
| M1 · Stock-specific Ridge | 0.5688 | 1.1973 | 1.8995 | −0.5454 |
| M2 · Stock + broad-market Ridge | 0.5765 | 1.1865 | 1.8714 | −0.4761 |

Both learned models improve overall internal errors versus M0. M1's RMSPE is **35.2% lower** than M0's. M2 has lower MAE/RMSE than M1 but higher RMSPE; the documented paired uncertainty intervals span zero, so these point differences do not establish a reliable benefit from market features. [Both policies, coverage and uncertainty](research/forecast-D008/RESULTS.md).

## Bias, metric tradeoffs and high-volatility failures

- **Forecast bias:** `mean(forecast − actual)`. Negative values mean average underprediction. M1/M2 underpredict on average on this sample; M0 overpredicts on average. These averages can conceal large errors in both directions. Both Ridge models fit log volatility and exponentiate without a back-transformation correction; this is a limitation, **not proof of the cause of their bias**.
- **RMSPE** squares errors relative to actual volatility, giving very quiet outcomes substantial weight. **MAE** measures average absolute misses in volatility units. **RMSE** uses the same units but penalizes large absolute misses more strongly. For M2, the smallest 1% of actual targets contribute **23.68% of squared percentage loss**, versus **1.26% of absolute loss**. No small positive target is removed. [Metric explanation and evidence](research/forecast-D008/RESULTS.md#why-rmspe-and-absolute-errors-disagree).
- **High-volatility failures:** for actual targets above the 2014 tuning-period 90th percentile (15,311 evaluation rows), M0/M1/M2 RMSE is **3.7986 / 4.3999 / 4.3142 pp**. Both learned models are worse than the baseline in this band on **all three error metrics**. The band uses the eventual outcome and is a retrospective diagnostic, not an available forecast-time warning.
- **Concrete failures:** PWR's October 9 M2 forecast was **2.7254%**, versus **33.6944%** actual five-session variation; KMI's December 4 M1 forecast was **40.6488%**, versus **8.6855%** actual. These illustrate underprediction and extrapolation/overprediction. [Retained cases and quote/event evidence](research/forecast-D008/RESULTS.md#actual-retained-failure-cases).

**What this demonstrates:** a reproducible end-to-end research workflow with chronological evaluation, transparent cleaning comparisons and model failure analysis. It does not establish future accuracy, profitable trading or the advanced reference-stock hypothesis. The short history, previously explored 2015 period, overlapping targets, survivorship, uncertain corporate-action adjustments and retrospective masks limit the evidence. More diverse stress examples and ineffective use of historical information are the [lead's hypotheses](research/DECISIONS.md#d010--2026-11-10--human-interpretation-of-d008-and-future-questions), not proven causes.

## Open the dashboard

**Live:** [Stock Volatility Lab](https://xvbzr4uzzp8.streamlit.app/) — open this HTTPS link in Safari on an iPad. It displays saved historical results, not current market predictions. Physical iPad/Safari verification is not claimed.

Explore stock/date/model/policy filters, predicted-versus-actual charts, quarterly results, metric disagreements, retained failures, coverage and CSV exports. Full-study scores remain visible independently of filters. The included results bundle needs no Kaggle account, credentials, raw download or retraining.

To run locally with Python 3.11 or 3.12, from the repository root:

```bash
cd optiver-realized-volatility
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run forecast_app.py
```

### Current deployment references

| Setting | Value |
| --- | --- |
| GitHub repository | `patelkavitarepo/Data-analytics-portfolio` |
| Published source branch | `main` (PR #2 is already merged) |
| Forecast dashboard entrypoint | `optiver-realized-volatility/forecast_app.py` |
| Python supported by project | 3.11 or 3.12 |
| Live URL supplied by the project lead | https://xvbzr4uzzp8.streamlit.app/ |

These are the current repository launch references, not a claim that private Streamlit deployment settings were inspected. This documentation-only update uses a separate branch and does not change the deployment, app files, requirements, bundle or runtime paths. Original `app.py` remains the archived Optiver exploration UI; use **forecast_app.py** for this daily-stock project. Paths resolve relative to the app file.

**Keep the existing folder and entrypoint for now.** The [safe folder-renaming proposal](FOLDER_MIGRATION_PLAN.md) explains a separately reviewed migration with compatibility paths and rollback. No folder is renamed in v1.1.

## Method and leakage controls

At close t, target `sqrt(sum(r[t+1:t+5]^2))` requires five consecutive valid
exchange-session log returns. No annualization, centering, imputation, invented
prices or new outlier deletion. D003's approved masks are used separately.

M0 projects 20-session mean squared return over five sessions. M1 fits per-stock
log-positive-volatility Ridge on seven own features; M2 adds four broad-market
features with focal exclusion and common conservative donors. The same complete
training rows isolate feature addition. Scaling uses training data only.
Forecasts are exponentiated without clipping or post-hoc calibration.

2014 Q3/Q4 expanding folds choose one alpha per family from the fixed four-value
grid; both choose 100. Tuning labels finish before 2015. Quarterly 2015 refits
use only then-matured labels. **Every training target ends before validation.**
Targets are rebuilt from date/column-filtered discovery returns; existing future-
target columns are not read. Last five origin sessions are not scored. No
2016–2018 model data or scores are loaded.

RMSPE is accompanied by MAE/RMSE, bias, stock-balanced summaries, calendar-block
uncertainty and all non-overlapping-origin offsets. Zero targets would remain
in absolute metrics and be disclosed separately for undefined percentage errors;
none occurs in the actual headline sample. Log-fit limitations are not hidden
behind an epsilon. Retrospective masks, unresolved actions and prior exploration
of 2015 still prevent certified real-time/pristine-holdout claims.

[Approved plan](research/forecast-D008/PLAN.md) · [Pre-score design](research/forecast-D008/design.json)
· [Run provenance](research/forecast-D008/results/manifest.json)
· [Independent verification](research/forecast-D008/verification.json)

## Reproduce training and analysis

The dashboard works immediately. Full reproduction requires the approved immutable
Plotly CSV and D003's verified masks. Keep inputs/private runs in ignored data/
and artifacts/ directories, using fresh output folders.

```bash
python -m pip install -r requirements-quality.txt
mkdir -p data
curl -L https://raw.githubusercontent.com/plotly/datasets/master/all_stocks_5yr.csv \
  -o data/all_stocks_5yr.csv
python -m daily_study.clean \
  --csv data/all_stocks_5yr.csv \
  --evidence research/daily-quality/evidence.json \
  --output artifacts/clean-local-D003
python -m daily_study.forecast \
  --clean-run artifacts/clean-local-D003 \
  --design research/forecast-D008/design.json \
  --output artifacts/forecast-local
python -m daily_study.verify_forecast \
  --run artifacts/forecast-local \
  --output /tmp/forecast-verification.json
python -m daily_study.forecast_bundle \
  --run artifacts/forecast-local \
  --output artifacts/forecast-review-bundle
```

Source SHA256 must be
`6aea253cd19de60b568143991aaf1fa482456565c389205658d236e595e716cf`;
D003 refuses a different snapshot. Original whole-source QC is preserved; the
forecast loader then projects only required 2013–2015 fields. No reserved-period
forecasting result is generated. Source/input hashes are checked before/after.
Fit coefficients, scaling, training cutoffs, tuning scores, predictions,
eligibility flags, label reason bits and failure reconstructions are saved.

Review a reproduced bundle with:

```bash
FORECAST_RESULTS_DIR=artifacts/forecast-review-bundle python -m streamlit run forecast_app.py
```

Exact run versions are recorded. Numerical reproducibility is distinguished from
image/Parquet metadata bytes. The hosted dashboard never trains at runtime.

## Checks

```bash
python -m pytest -q
```

Actual local suite: **64 passed**, Python 3.12.14, with 11 existing calendar
timedelta deprecation warnings. Independent checks replayed 460,486 forecasts
exactly and reconstructed labels/baselines and headline scores. Synthetic test
fixtures are not portfolio findings.

For a real-browser check, start Streamlit separately, then:

```bash
python -m pip install -r requirements-browser.txt
python -m playwright install chromium
APP_URL=http://127.0.0.1:8501 python tests/browser_smoke_forecast.py
```

Set CHROMIUM_EXECUTABLE to use an installed browser and SCREENSHOT_DIR for exports.
Chromium desktop/touch checks were actually run with controls, downloads and no
application/JavaScript errors. Physical iPad/Safari has not been tested. CI checks
Python 3.11/3.12; its current result is separate from local checks.

## Preserved research and authorship

[Presentation changes](RELEASE_NOTES_v1.1.md) · [Folder migration proposal](FOLDER_MIGRATION_PLAN.md) · [Technical audit proposal — not implemented](TECHNICAL_AUDIT_PROPOSAL.md)

- [Human decisions](research/DECISIONS.md) retain hypotheses, interpretations,
  approvals and D008/D009 scope/training authorization.
- [AI implementation log](research/IMPLEMENTATION.md) separates implementation,
  recommendations, actual checks and limitations from human contributions.
- D001–D006 is frozen at `db4d868a46e7436afcfb41668fcf229a7860d978`, tag
  `research-d001-d006-freeze`; findings, code, masks and evidence remain intact.
- [Daily-data quality investigation](research/daily-quality/README.md),
  [D003 ledger](research/cleaning-D003/README.md),
  [D004 evidence](research/declines-D004/README.md),
  [D005 CVR proposal](research/CVR-D005/README.md) and
  [D006 feasibility](research/feasibility-D006/README.md) remain accessible.
- [D007 source search](research/source-search-D007/PAUSED.md) stays paused; no
  new source adopted. [Original Optiver foundation](README_OPTIVER_FOUNDATION.md)
  and optiver/ plus app.py are retained, not claimed as official-data results.

The advanced vulnerability/conditional-reference hypothesis is future work. No
reliability score or forced references are added. The lead interprets findings;
AI code is not represented as manually written by the lead. No merge or later-
period evaluation occurs without approval.

The [lead's D010 interpretation](research/DECISIONS.md#d010--2026-11-10--human-interpretation-of-d008-and-future-questions)
preserves two unproven explanations for extreme-outcome failures: insufficient
diverse stress examples and ineffective use of historical-volatility information
under unfamiliar conditions. Recognizing unfamiliar states and varying reliance
on the baseline is a future question, not an implemented or approved new model.
The distinction between overall internal gains and highest-outcome-band failures
must remain explicit. No retraining or reserved-period access is authorized.
