# D013 — Forecast Bias Investigation: proposed diagnostic plan

**Historical status:** the lead subsequently approved this plan, as documented in PR #20, in the conversation. Diagnostic implementation is now authorized; the original proposed text below is preserved. Completed evidence is in [README.md](README.md).

**Awaiting lead approval. Planning only; no diagnostics or implementation have begun.**

The lead asks whether the existing Ridge models' average underprediction is widespread or concentrated, when it changes, and when forecasts become unreliable. This plan proposes descriptive tests of the saved v1.0 forecasts, not a correction, new model or validated reliability alarm. Methods below are AI recommendations; the research objective and restrictions are [human decisions](../DECISIONS.md#d013--2026-12-06--request-a-forecast-bias-diagnostic-plan).

## Fixed evidence and access boundary

Start from the [v1.0 bundle](../forecast-D008/results/bundle_hashes.json), [design](../forecast-D008/design.json), saved predictions, evaluation-fit records and existing training provenance. Baseline repository: `3657f07a125454d159ddcb927e2a35465802bf19`.

After approval, verify hashes, dates, fit IDs and eligibility before analysis. Preserve the existing five-session target, M0/M1/M2, narrow/conservative policies and identical saved headline rows (previously reported as 111,428 origins across 482 stocks). Other saved coverage is supplementary, explicitly labeled. Missing/invalid records trigger investigation, not silent deletion. No small-positive-target trimming, denominator epsilon or changed metrics; zero targets retain v1.0 treatment and disclosed counts.

Only 2013–2015 is eligible. Do not open raw whole-source prices or reserved 2016–2018 observations. No refitting, recalibration, alpha expansion, HAR benchmark, new cleaning, deployment change or replacement v1.0 result. Store any later approved diagnostic outputs separately under D013. Research/models stay v1.0; presentation stays v1.1. This is follow-up within previously examined discovery data, not independent confirmation.

## Five comparisons

| Question | Proposed evidence | Interpretation boundary |
| --- | --- | --- |
| **1. Widespread or concentrated?** | Per-stock signed-bias distribution, fraction with negative average error, median stock bias and equal-stock-weighted versus pooled summaries. Plot cumulative contributions to total underprediction magnitude, with per-stock counts. Compare M0/M1/M2 on the same rows. | Do not equate negative bias in many stocks with independent evidence from many market shocks. No per-stock significance ranking or reference-stock selection. |
| **2. Quarters and market conditions?** | Q1–Q4 summaries; existing origin-time broad-decline flag; continuous relationships with saved own historical volatility, market volatility, donor-return median and downside breadth. Show counts, stock coverage and policy agreement. | The existing flag means at least 60% of eligible focal-excluded donors declined at least 1% that session. These are close-of-origin inputs, not tomorrow's information. No outcome-selected thresholds or new reliability gate. Quarter differences can reflect composition, training support and market changes. |
| **3. Extreme outcomes?** | Use all existing 2014-fixed target bands, including above q90. Compare each band's row share with its share of total underprediction, absolute loss, squared loss and squared percentage loss. Report both over- and underprediction. | Realized future volatility is retrospective. A large outcome contribution does not establish a usable forecast-time warning or a causal explanation. |
| **4. Inputs outside training experience?** | Join each forecast to its actual saved quarterly fit. If verified training histories exist, compare within-range versus any-feature-outside-range forecasts, with feature counts and exceedance sizes. Otherwise show `max_j abs((x_j − mean_j) / scale_j)` using saved training means/scales, continuously, without a reliability cutoff. | Exact range checks and standardized distance answer different questions. Neither establishes out-of-distribution detection or failure causation. Compare common own-feature distances separately from the larger M2 feature set. |
| **5. Bias versus metric rankings?** | Decompose signed error and each existing loss into over/underprediction contributions, by stock, quarter, context and outcome band. Reconcile subgroup contributions with unchanged headline metrics. | Explain weighting and cancellation; do not claim that bias caused a quantified share of improvement. No counterfactual debiasing or altered forecasts. |

**Accounting definitions:** with `e = forecast − actual`, define `U = max(−e, 0)` and `O = max(e, 0)`. Bias is `mean(O − U)`; MAE is `mean(O + U)`; RMSE² is `mean(O² + U²)`; RMSPE² uses `mean((O/y)² + (U/y)²)` for positive targets. Subgroup contributions use each metric's full eligible denominator (positive-target count for RMSPE) and add on the squared-loss scale before square roots. Underprediction shares use total U, not net bias, which can approach zero through cancellation. These are decompositions of existing metrics, not new selection scores.

## Training-range feasibility checkpoint

Code/provenance inspection shows that evaluation-fit records save dates, training counts, means, scales and coefficients, **not universal per-feature minima/maxima**. The committed return panels contain 2015 only. The existing [KMI example](../forecast-D008/kmi_extrapolation.json) provides exact ranges for one case, not all fits. No complete original training-history artifact was located in this workspace during file inventory.

After approval, first check whether the original, hash-verifiable 2013–2015 cleaned returns/training-feature histories are available. Reconstruct feature summaries only, using the original donor universe, complete-feature rules, positive matured labels and `target_end < validation_start`. Verify row counts and saved scaler moments; never call model-fitting entrypoints. If provenance cannot be matched, mark exact ranges unavailable and seek a separate data-recovery decision. Continue the saved-forecast diagnostics; do not manufacture extrema from means/scales or fetch/reclean data automatically. Standardized distance is a separately labeled limited diagnostic, not a substitute claim about actual historical ranges.

Origin inputs/range flags are **potentially observable at the origin within the supplied records**. Retrospective masks and unknown feed timing still prevent certified point-in-time availability. Outcome bands and error-based concentration are always retrospective.

## Dependence, uncertainty and reporting

Use paired whole-calendar-block resampling, all stocks/models/policies jointly: retain D008's 1,000 replicates, seed 8009, 20-session blocks and 60-session sensitivity. Show group date/block support and unestimable/empty replicates. These are descriptive intervals conditional on fixed forecasts, not calibrated significance or model-selection uncertainty. There are few blocks and no assurance of independent economic episodes.

Show all five non-overlapping-origin offsets, anchored to the shared exchange-session grid, without choosing a favorable offset. Also show each leave-one-calendar-block-out bias result to expose shock concentration; these sensitivity views never replace headline scores. Overlap removal does not remove shared-market dependence. Treat many subgroup comparisons as exploratory; do not label stocks statistically reliable from isolated intervals.

## Milestones and approval gate

1. **Now:** review artifact contract and propose this plan; no new diagnostic findings.
2. **After approval — integrity:** verify read-only inputs, matching samples, dates and training-range availability; report any blocked component.
3. **Distribution/context:** stock, quarter and origin-condition charts with coverage and dependence-aware uncertainty.
4. **Failure/metric evidence:** retrospective bands, range/distance comparisons, loss accounting and overlap/block sensitivities.
5. **Lead review:** present actual charts, tables, limitations and reproducible verification; ask the lead to interpret them before offering economic conclusions or proposing corrective experiments.

Give a short update at each milestone, including what was established and what remains uncertain. Tests after approval should cover loss identities, grouping/weighting, sample alignment, chronological fit matching, zero/tiny targets, shared-block resampling, range feasibility and prohibited fits/protected-date access. Verify original artifact hashes before and after. This plan requests approval for diagnostics only; it does not authorize any forecast change or automatic merge.
