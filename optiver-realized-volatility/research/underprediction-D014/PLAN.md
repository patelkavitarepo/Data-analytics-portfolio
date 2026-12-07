# D014 — Systematic volatility underprediction: proposed research plan

**Historical status:** the lead approved this plan in the conversation on 2026-12-07. The proposed text below is preserved. [Current evidence and blocked-probe report](README.md): four workflow milestones complete; empirical comparison milestone blocked by missing authenticated records.

**Awaiting lead approval. Documentation/evidence review only; no new fit, calibration or experiment has run.**

**Human priority:** understand systematic underprediction before attempting improvements aimed at extreme outcomes. [D013](../bias-D013/README.md) remains the starting evidence; its diagnostics will not be repeated. Mathematical derivations, the saved tuning evidence and limits of identification are in [MATH_AND_EVIDENCE.md](MATH_AND_EVIDENCE.md).

## What is already established

- **Mathematics:** log-squared-error fitting targets a log-scale quantity. Even an oracle `exp(E[log Y|X])` generally differs from `E[Y|X]`. Actual penalized fits need not equal that oracle. Jensen's inequality alone does not prove why these particular forecasts underpredict.
- **Implementation:** v1.0 fits standardized per-stock Ridge to log positive volatility, with an unpenalized intercept, then exponentiates. Ridge shrinks slopes; it does not force every prediction downward.
- **Saved empirical evidence:** D013 documents negative average errors across most stocks. In the 2014 tuning grid, larger alpha accompanies more negative pooled bias, but all three reported loss metrics choose **100** in both families. Replacing RMSPE selection with MAE/RMSE selection within this grid would select the same model. This cannot explain a different selected-alpha outcome.

## Controlled comparisons proposed for later approval/execution

Keep original forecasts immutable. Every alternative would be a separately labeled mechanistic probe, not a replacement headline result. Change one mechanism at a time; never combine a new alpha and a scale adjustment.

| Candidate explanation | Smallest useful comparison | Required records and limitation |
| --- | --- | --- |
| **H1: transformation/forecasted quantity** | Hold saved fits fixed. From the same strictly pre-2015 out-of-fold residuals `r=log(Y/p)`, compare original p, `G*p` where `G=exp(mean r)`, and `S*p` where `S=mean(exp r)`. G isolates log-location adjustment; S/G measures residual-dispersion uplift. Freeze one factor per model family, pooled across the original paired policy records, and assess the existing 2015 sample. | Needs original row-level alpha-100 tuning predictions, targets, dates, target ends and coverage. These are absent from the committed bundle. A pooled factor assumes transportable residual behavior and can conceal stock/context heterogeneity. Higher forecasts mechanically change mean bias; improvement would not prove a unique log-transform cause. |
| **H2: regularization** | Existing scalar tuning results already permit an alpha-sensitivity audit without fitting. A minimal new contrast would fit **alpha 10 only** against the saved alpha-100 counterpart for the first chronological evaluation quarter, Q1 2015, keeping training rows, scalers, features, response/link, intercept convention and evaluation rows identical. | Needs the exact original Q1 training feature/target matrices or sufficient cross-products, plus row identities/maturity/provenance. Means/scales/coefficients alone cannot recover a new-alpha solution. Histories are currently unavailable; no substitute reconstruction/download is authorized. Q1 alone cannot explain year-wide bias. |
| **H3: training loss versus selection loss** | First audit the already saved grid: RMSPE, MAE and RMSE select the same alpha. To isolate loss preference with minimal freedom, freeze forecast shapes and estimate one positive scale per family on the **same pre-2015 out-of-fold rows**, separately minimizing log SSE, level SSE and percentage SSE; assess frozen factors on 2015. The log-SSE arm is shared with H1. | Needs the same missing row-level tuning records as H1. This one-parameter experiment tests objective preference for scale, **not the effect of changing the loss that learned the full coefficient vector**. A full training-objective contrast requires a separately registered method; do not add a new estimator or expand the grid to manufacture differing winners. |

The proposed common scale is a deliberately minimal pooled probe, not a stock-specific production calibration. Both policy records concern shared stock-date outcomes and are not independent observations. No factor is estimated from 2015 errors. If original records cannot be verified, report the affected experiment as blocked; complete the mathematical/saved-record audit without fetching replacement data or inventing history.

## Evidence standards and milestones after approval

Each milestone is 20% of five verified deliverables; blocked questions remain explicitly unresolved even when their feasibility assessment is complete.

1. **Provenance and feasibility:** pin inputs; reuse D013 verification; check available tuning/history records and their dates/identities. Never open 2016–2018 or whole-source raw prices.
2. **Saved-record audit:** document estimands, intercept/slope contributions in existing fits, and original tuning sensitivity. Such contributions and correlations are descriptive, not causal feature effects.
3. **Controlled-probe contract:** verify identical samples and training-only maturity; lock factor formulas and the Q1 alpha contrast. Stop affected probes if records are missing. Approval of this plan is required before any computation of alternative forecasts.
4. **Approved, feasible comparisons:** retain bias/RMSPE/MAE/RMSE, all positive targets and both masks. Use paired calendar-block resampling with all stocks/models/policies jointly, 20/60-session sensitivities and all five origin offsets; show sparse/empty support. Q1 has very few blocks. No metric switching, clipping, favorable-stock selection or successful-result requirement.
5. **Reproducible evidence review:** separate mathematical facts, measured relationships and unresolved hypotheses; verify original hashes unchanged; present results for the lead's interpretation before conclusions or model changes.

All 2015 comparisons are exploratory follow-up to already examined data, not new holdout proof. The three mechanisms can interact; no additive causal percentage decomposition is identifiable from the fixed records. D001–D006, D013, original models/results, cleaning, the live app and reserved period remain unchanged. Research/models stay v1.0; presentation stays v1.1. No automatic merge.

**Branch/review:** this documentation-only branch is stacked on the verified D013 commit `46ef78c2c8646a7f328bb087ecee03ca2c496187`, targeting `research/d013-forecast-bias` while PR #20 remains unmerged. Neither PR is authorized to merge here.
