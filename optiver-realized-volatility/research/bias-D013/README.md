# D013 — Forecast bias evidence for the lead's interpretation

**Diagnostic implementation complete; scientific interpretation pending the human lead.** These are descriptive calculations on unchanged v1.0 forecasts, not new forecasts, a validated reliability alarm or causal findings. The lead approved the [plan](PLAN.md); human objectives/authorization and AI implementation remain separate in [DECISIONS.md](../DECISIONS.md) and [IMPLEMENTATION.md](../IMPLEMENTATION.md). No D013 human conclusion or model-change recommendation is recorded here.

## Scope and integrity

Source: the existing Plotly daily-price study and its saved five-session forecasts; no Optiver intraday data or new dataset was used.

The pinned v1.0 bundle passed all **22 file hashes**. It contains **254,520 stock-date-policy grid rows**, including unavailable forecasts/targets. The common headline sample remains **111,428 rows per policy, 482 stocks and 247 origin dates** (January 2–December 23, 2015), with target ends no later than December 31. All 7,712 saved evaluation fits have matured training labels. All six original headline score records reconcile; saved-coefficient replay differs by **0.0**. No model was fitted.

Primary comparisons below always use that same sample for all three models and both masks. Unavailable grid rows are not newly deleted or reclassified. Their original [coverage ledger](../forecast-D008/results/coverage.json) remains authoritative. **Zero headline targets: 0.** Every eligible small positive target remains in RMSPE. Bias/MAE/RMSE below are unannualized five-session volatility **percentage points (pp)**; RMSPE is a ratio.

## 1. Stock-level evidence

| Policy | Model | Stocks with negative mean error | Median stock bias, pp | Equal-stock bias, pp |
| --- | --- | ---: | ---: | ---: |
| narrow | M0 | 9/482 (1.87%) | +0.1906 | +0.2179 |
| narrow | M1 | 466/482 (96.68%) | -0.4563 | -0.5072 |
| narrow | M2 | 450/482 (93.36%) | -0.3727 | -0.4195 |
| conservative | M0 | 9/482 (1.87%) | +0.1906 | +0.2179 |
| conservative | M1 | 463/482 (96.06%) | -0.4873 | -0.5495 |
| conservative | M2 | 450/482 (93.36%) | -0.4210 | -0.4810 |

Negative average error occurs across many stocks in the observed sample; these counts are **not independent stock-level tests**. Equal-stock summaries give each stock one vote, while pooled summaries weight its available dates. Full per-stock counts and losses, alphabetically stored, are in [stocks.json](results/stocks.json). The concentration curve orders stocks only to describe where loss accumulated; it is not a reference-stock ranking.

![Per-stock bias and underprediction concentration, both cleaning policies](results/stock-bias.png)

For conservative M1/M2, respectively, 34.65% of stocks account for half of total underprediction magnitude and 33.82% of stocks account for half of total underprediction magnitude. This is a concentration statistic for the existing errors, not the fraction of stocks proved unreliable.

## 2. Quarters and origin-time market conditions

| Conservative sample | Rows | Stocks | M0 bias, pp | M1 bias, pp | M2 bias, pp |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2015Q1 | 22,133 | 482 | +0.3178 | -0.4572 | -0.3931 |
| 2015Q2 | 30,244 | 482 | +0.2044 | +0.0151 | -0.0159 |
| 2015Q3 | 30,670 | 482 | +0.0454 | -1.0410 | -0.8241 |
| 2015Q4 | 28,381 | 482 | +0.3443 | -0.6759 | -0.6550 |

The origin broad-decline flag is the **existing** rule: at least 60% of eligible focal-excluded donors decline at least 1% in that session; the saved feature requires at least 250 donors. No new context threshold was selected. On the common sample there are **10,765 flagged rows on 24 dates**, versus **100,663 ordinary rows on 223 dates**. Dates are not certified independent economic episodes.

| Conservative context | M0 bias, pp | M1 bias, pp | M2 bias, pp |
| --- | ---: | ---: | ---: |
| ordinary | +0.2464 | -0.5013 | -0.4765 |
| origin_broad_decline | -0.0398 | -0.9582 | -0.4720 |

For M1, the decline-minus-ordinary bias point difference is −0.4569 pp; the paired 20-session interval is **[−0.9504, +0.0576] pp**, and the 60-session interval also spans zero. M2's point difference is +0.0045 pp, with a 20-session interval **[−0.5104, +0.3914] pp**. These descriptive comparisons cannot establish a market-condition effect or isolate it from changing composition, training support or severity. [All context contrasts](results/context_contrasts.json).

![Quarter and origin-condition bias, both masks](results/quarter-context.png)

The continuous plots below include every conservative M2 headline row. Their x-values stop at the origin close; y-values are errors realized later. Colors encode counts, not a fitted risk classifier. All plotted observations and tails are retained.

![Continuous origin-time inputs and later errors](results/origin-context.png)

## 3. Retrospective extreme-outcome evidence

The existing 2014 q90 boundary is **4.8873% five-session variation**. The 15,311 observations above it are **13.74%** of the common sample. This is a stock/outcome band, not a list of broad-market stress dates; at least one stock enters it on every headline date.

| Conservative model | Share of total underprediction magnitude in highest band | Underprediction frequency within band | Band bias, pp | Band RMSE, pp |
| --- | ---: | ---: | ---: | ---: |
| M0 | 62.99% | 85.28% | -2.4090 | 3.7986 |
| M1 | 56.25% | 97.01% | -3.5057 | 4.3999 |
| M2 | 56.88% | 95.94% | -3.3733 | 4.3142 |

All six pre-existing bands, both signs of error and both masks are included in [metrics.json](results/metrics.json). The highest-band Ridge errors remain worse than the baseline on RMSPE, MAE and RMSE, matching v1.0. These eventual outcomes were not available when forecasts were made. No tail observation is removed from a score, and error concentration is not a causal explanation.

![Outcome-band contributions under both cleaning policies](results/outcome-contributions.png)

## 4. Training experience: what can and cannot be verified

**Exact historical min/max ranges cannot be verified for all fits.** Complete original training-feature histories were not found in this workspace; the saved fit records contain dates/counts, scaler moments and coefficients, not extrema. Committed returns contain only 2015. No replacement data was downloaded, no features/history were invented and no model was refitted. The original [KMI case evidence](../forecast-D008/kmi_extrapolation.json) is retained as historical evidence, not generalized or independently reconstructed into all-fit ranges.

The available diagnostic is `max(abs((origin_feature − saved_training_mean) / saved_training_scale))`. It uses each forecast's exact quarterly fit. Own-seven-input distances are identical between M1 and M2 because the original training rows/scalers were shared; all-eleven-input M2 distances include four additional opportunities for a large maximum. Compare those views separately. This is neither a Mahalanobis distance, a training-range test nor a validated out-of-distribution classifier. No cutoff was established.

The following cases were fixed examples in D008, not newly selected as reliable/unreliable stocks. Independent saved-record calculations give:

| Case | Forecast / actual variation | Signed error, pp | Own-7 distance | All-input distance |
| --- | --- | ---: | ---: | ---: |
| PWR · 2015-10-09 · M2 | 2.7254% / 33.6944% | -30.9690 | 2.764 | 2.764 |
| KMI · 2015-12-04 · M1 | 40.6488% / 8.6855% | +31.9632 | 11.801 | 11.801 |
| MDLZ · 2015-06-19 · M2 | 1.8860% / 0.1388% | +1.7472 | 0.486 | 0.689 |

Across all conservative M1 under/overpredictions, the median own-input distance is 1.814/1.664; for M2 it is 1.808/1.679. The distributions overlap. These are outcome-conditioned descriptive summaries, not a deployable group assignment. Large positive and negative errors remain visible across the continuous plot. It does not isolate distance from forecast scale, volatility, stock identity or market conditions. [Full distance summaries](results/distance.json).

![Continuous standardized distance and signed errors](results/distance-evidence.png)

## 5. Existing-error accounting and metric disagreements

Let `e = forecast − actual`, `U = max(−e, 0)`, `O = max(e, 0)`. Then bias = mean(O−U), MAE = mean(O+U), RMSE² = mean(O²+U²), and RMSPE² = mean((O/y)²+(U/y)²) on positive targets. Subgroup contributions add using the full metric denominator before square roots; they are not replacement scores.

| Conservative model | Mean underprediction U, pp | Mean overprediction O, pp | Bias = O−U, pp | Underprediction share of absolute loss | Of squared loss | Of squared percentage loss |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M0 | 0.5767 | 0.7955 | +0.2188 | 42.03% | 52.81% | 5.69% |
| M1 | 0.8713 | 0.3259 | -0.5454 | 72.78% | 86.45% | 23.20% |
| M2 | 0.8313 | 0.3552 | -0.4761 | 70.06% | 85.27% | 21.28% |

For example, M2's negative bias combines **0.8313 pp mean underprediction magnitude** and **0.3552 pp mean overprediction magnitude**. Yet overpredictions supply 78.72% of its squared percentage loss, while underpredictions supply 85.27% of its squared absolute loss. Dividing by a small actual volatility changes a miss's relative weight. This accounting does **not** estimate what fraction of M1/M2's improvement was caused by downward bias or what a bias correction would achieve. No correction or counterfactual prediction was calculated.

The unchanged conservative RMSPE/MAE/RMSE are M0 **0.8774 / 1.3722 / 2.0146**, M1 **0.5688 / 1.1973 / 1.8995**, M2 **0.5765 / 1.1865 / 1.8714** (absolute errors in pp). M2−M1's descriptive 20-session RMSPE-difference interval spans zero; MAE's does too. All paired metric differences, including RMSE and bias, are retained in [paired_differences.json](results/paired_differences.json), without treating a selected interval as proof of general improvement.

## Dependence-aware uncertainty and coverage limits

Resampling uses **1,000 fixed-forecast replicates**, seed 8009, whole consecutive calendar blocks and the same draws for all stocks, models and policies. The full 252-origin-session grid supplies **13 blocks at length 20** and **5 at length 60**, including short final blocks and unscored final origin dates. Results do not assume each stock-day is independent, but neither block convention proves economic independence or calibrated 95% coverage. Intervals condition on the already fitted models and do not include model-selection uncertainty.

| Conservative model | Bias, pp | 20-session descriptive 95% interval, pp | 60-session interval, pp |
| --- | ---: | --- | --- |
| M0 | +0.2188 | [+0.0007, +0.4404] | [+0.1246, +0.3208] |
| M1 | -0.5454 | [-0.8054, -0.2907] | [-0.8524, -0.0962] |
| M2 | -0.4761 | [-0.7250, -0.2580] | [-0.7416, -0.0959] |

![Whole-calendar-block bias intervals](results/bias-uncertainty.png)

All five exchange-session origin offsets are reported. Conservative M1 bias ranges **−0.5601 to −0.5321 pp**; M2 **−0.4987 to −0.4630 pp**. Each offset reduces within-stock target overlap but leaves shared market shocks. All leave-one-block-out bias values are also retained: conservative M1 ranges **−0.6059 to −0.4754 pp** for 20-session removals and M2 **−0.5263 to −0.3979 pp**. These are sensitivity views, not cleaned or improved headline scores. [Offsets](results/nonoverlap.json) · [Every omitted block](results/leave_one_block_out.json).

Some quarter-level 60-session draws omit that quarter entirely: the Q4 interval has **76 unestimable replicates out of 1,000**. Finite-replicate intervals and missing counts are disclosed, not silently treated as 1,000 supported draws. For each conservative model, nine stock-replicate cells at length 60 have no observations; represented-stock counts range 481–482. For conservative M1, the descriptive interval for the fraction of stocks with negative bias is **81.52%–98.13%** at length 20 and **61.20%–98.14%** at length 60. This uncertainty concerns calendar variation, not independent draws of 482 stocks. [All uncertainty and support](results/uncertainty.json).

Both cleaning policies give the same headline observations/targets and market inputs, while learned forecasts and training scalers can differ because past training availability differs. M1 negative-stock counts are 466 narrow versus 463 conservative; M2 is 450 under both. Full tables retain both policies. Agreement on a selected common sample does not eliminate coverage/selection bias. Retrospective masks, source survivorship/adjustment ambiguity, unknown original feed timing and the short, previously examined history still limit every analysis. No reliable warning rule, causal mechanism or future-market generalization is established here.

## Verification and reproduction

- **21 diagnostic tests passed** on Python 3.12.14 in the final local run. Fixtures are labeled synthetic; real-data tests only read/replay saved forecasts and block training-module imports/network access. Tests cover tiny/zero targets, loss identities, metric disagreements, sample/fit/maturity/protected-date errors, artifact tampering, block pairing, missing replicates, feature-distance alignment and v1.0 output protection.
- Independent calculations rebuilt **2,970 metric records** with maximum difference **4.44×10⁻¹⁶**, and reconciled every quarter/context/outcome loss partition. [Verification and fixed-case distances](VERIFICATION.json).
- **14 shared tables/charts** from the initial and final diagnostic runs were byte-identical after adding the context-contrast output. Inputs were re-hashed after each run. This numerical/artifact repeat check does not claim byte identity across arbitrary dependency versions.
- Six figures were visually inspected. No original source data, saved forecast/score/mask, app/configuration or frozen research artifact changed. 2016–2018 remains unopened; v1.0 research and v1.1 presentation versions are unchanged. Remote CI status is separate from the local checks above.

From `optiver-realized-volatility/`, using a fresh ignored environment/output directory:

```bash
python -m venv artifacts/d013-venv
source artifacts/d013-venv/bin/activate
python -m pip install -r research/bias-D013/requirements.txt
OPENBLAS_NUM_THREADS=1 MPLCONFIGDIR=/tmp/d013-matplotlib python -m daily_study.bias_diagnostics --output artifacts/bias-D013-reproduce
python research/bias-D013/verify_results.py --results artifacts/bias-D013-reproduce --output artifacts/bias-D013-verification.json
python -m pytest -q tests/test_bias_diagnostics.py
```

No Kaggle access, raw-price download or training history is needed for these available diagnostics. Existing output directories are rejected, protecting prior results. Exact training-range reconstruction remains unavailable. Diagnostic provenance and all output hashes are in [manifest.json](results/manifest.json) and [output_hashes.json](results/output_hashes.json). All generated tables are JSON; original models/predictions are never overwritten.

## Human interpretation — pending

Please interpret this evidence before economic conclusions or model changes are proposed. No new human conclusion is inferred from the earlier hypothesis or from technical completion. **What do the broad stock-level underprediction, quarter variation and opposing absolute-versus-percentage loss contributions suggest to you about the models' current reliability?**
