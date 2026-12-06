# Proposed technical audit — separate approval required

**Status: AI-generated proposal only. No audit experiment, new fit, calibration, expanded grid or HAR benchmark has been implemented or run for v1.1.** Presentation changes preserve the v1.0 forecasts, scores, masks and research evidence. This proposal does not amend the approved three-model experiment.

## Questions and evidence boundaries

The lead's [D010 interpretation](research/DECISIONS.md#d010--2026-11-10--human-interpretation-of-d008-and-future-questions) raises insufficient diversity of extreme training conditions and ineffective use of historical information as possible explanations, not established causes. The proposed audit would distinguish statistical mechanisms from those broader hypotheses; it cannot establish either cause from this short history alone.

Before implementation, approve a written protocol covering these four workstreams, candidate settings, metric priorities, eligibility and failure handling. Use only 2013–2015. Keep **2016–2018 unopened** until a separate explicit evaluation approval. Freeze the current design, forecasts and scores; write any approved audit outputs to a new versioned directory. Never overwrite D008 or the dashboard bundle.

**2015 has already informed these questions.** Any new 2015 comparison is exploratory internal follow-up, even if its preprocessing is chronological. It cannot become a fresh holdout by renaming it. Choose settings using purged expanding 2013–2014 folds only; require every training/calibration label to mature before the next validation origin. Fit scalers and any correction using training information only. Keep quarterly evaluation timing, exact five-session target, cleaning policies and focal-stock exclusion comparable. Do not access later data to obtain more convenient folds.

## 1. Forecast bias and conditional failures

**Question:** Is the average negative error widespread, concentrated in particular stocks/quarters, or mainly a consequence of severe outcomes and extrapolation?

Proposed diagnostics, first using saved forecasts without fitting:

- Signed error `e = forecast − actual`; pooled and stock-balanced mean error, median error, over/underprediction frequency, MAE, RMSE and RMSPE, with counts and coverage for each policy on identical rows.
- Calibration plots and signed errors by forecast magnitude, origin-time historical volatility, broad-market conditions and available training support. Define bin boundaries using earlier training/tuning information. If regression-based calibration diagnostics are proposed, specify them before fitting and label their coefficients descriptive.
- Separately show realized-outcome bands and retained largest failures as retrospective diagnostics. They cannot serve as a forecast-time alarm or validate a switching rule. Examine input-range violations using each saved fit's own training ranges, without adding an adaptive model.
- Paired whole-calendar-block uncertainty, stocks resampled jointly, plus all five non-overlapping-origin offsets. State the limited number of blocks and dependence; do not treat thousands of overlapping stock-days as independent events.

A lower mean bias can coexist with worse RMSPE or larger tails. Near-zero average signed error can arise from cancellation. These diagnostics would not establish that back-transformation or scarce extreme examples caused the failures.

## 2. Log-scale back-transformation and the forecast objective

The current fit estimates a linear function of `log(y)` with Ridge and returns `exp(fitted_log_y)`, where `y` is positive five-session volatility. In general, `exp(E[log(y)|X])` differs from `E[y|X]`. It describes a geometric-mean target under a correctly specified log model, and is a conditional median only under additional residual assumptions. Regularization, misspecification and changing residual distributions also matter.

**Proposed controlled comparison, only if approved:** hold the features, Ridge family and split fixed; compare the existing transform against a predeclared training-only retransformation adjustment. [Duan's smearing estimator](https://doi.org/10.1080/01621459.1983.10478017) motivates multiplying `exp(f(X))` by an estimate of `E[exp(residual)|X]`. A single global smearing factor assumes that this expectation is stable across conditions. Per-stock estimates can be unstable with short, dependent histories; a constant factor may fail under heteroskedasticity.

Prefer chronologically out-of-fold, matured training residuals for estimating a correction rather than optimistic in-sample residuals. Predeclare calibration-window support, missing-factor fallback, and whether one common or per-stock factor is being tested; do not select whichever improves 2015. These choices require approval. The familiar `exp(sigma²/2)` correction additionally assumes normal log errors with a suitable constant variance; do not treat it as automatic.

**Why the metric matters:** the squared-error-optimal forecast is the conditional arithmetic mean; absolute error favors a conditional median. For strictly positive targets with finite inverse moments, minimizing expected squared percentage loss instead gives

```text
forecast*(X) = E[1/y | X] / E[1/y² | X].
```

Thus mean-oriented retransformation can improve RMSE or signed bias while worsening RMSPE. A correction is not universally “unbiased” for all objectives. Report all three existing metrics and signed bias; retain every small positive target. Zero targets remain in absolute metrics and are counted separately where percentage errors are undefined. No epsilon, clipping or silent trimming to improve scores.

## 3. Expanded Ridge regularization

Both families chose `alpha=100`, the upper edge of `[0.1, 1, 10, 100]`. This establishes a boundary of the tested search, not that more regularization will help.

**Proposed finite grid for approval:** retain those four values and add `1,000` and `10,000`, using unchanged features, training-only scaling, identical training rows, the same shared-alpha-per-family rule across policies/stocks, and the same purged 2014 tuning folds. Lock the grid before running it; do not keep extending it in response to 2015. If the new optimum again lies on the boundary, report that limitation rather than search indefinitely.

Compare tuning stability across folds, error distributions, coefficient magnitudes and sensitivity to out-of-range inputs. Keep M0 and frozen v1.0 results visible. Ridge's alpha also interacts with training sample size because the loss is a residual sum of squares; the audit should disclose changing rows per fit rather than interpret a single alpha as equal shrinkage everywhere. Do not add stock-specific alpha selection, features or architectures in this workstream. Further search or calibration combinations would need a new multiplicity/selection plan.

## 4. An appropriate HAR-style daily-data benchmark

[Corsi's HAR-RV framework](https://doi.org/10.1093/jjfinec/nbp001) uses components at daily, weekly and monthly horizons. Plotly offers daily closes, not intraday realized variance. A benchmark here must be labeled **HAR-style squared-daily-return proxy**, not a replication of intraday HAR-RV.

A concrete candidate for approval is a per-stock direct five-session linear regression. Let `q_t = log(close_t / close_(t−1))²`, and define at the origin close:

```text
D_t = q_t
W_t = mean(q_t, ..., q_(t−4))
M_t = mean(q_t, ..., q_(t−21))
V_t = (q_(t+1) + ... + q_(t+5)) / 5
Vhat_t = b0 + bD D_t + bW W_t + bM M_t
volatility forecast = sqrt(5 * Vhat_t)
```

Use an intercept and ordinary least squares as a deliberately simple proposed benchmark, with 1/5/22-session histories fixed in advance. A direct multi-session target avoids comparing a one-day variance prediction with the existing five-session volatility target. `V_t` is a close-to-close proxy, not integrated intraday variance; overnight moves and noisy squared daily returns remain limitations. Existing M1 already has multi-horizon historical inputs, but is not this specified HAR-style regression.

OLS can predict negative variance. **Before approval, choose and document the handling.** A candidate is to map negative `Vhat` to zero, report the number and magnitude affected, and retain those forecasts in every applicable metric. This is an explicit projection, not a hidden repair. Alternatively, a log specification would require its own approved zero policy and retransformation experiment; do not silently add it as another model. Do not borrow future masks or forward-fill incomplete histories. Use the existing cohort, purging, training-support guard and both policies; score common rows against M0/M1/M2 and separately disclose wider benchmark availability. The guard is not proof of sufficient independent evidence.

## Deliverables if approved

A locked audit protocol, separate reproducible outputs, tests for any changed calculations, paired coverage/error tables, uncertainty and failure cases, and a clear account of negative or inconclusive findings. Run one controlled change at a time; do not combine a new alpha, correction and benchmark into a single claimed improvement. Preserve all v1.0 artifacts and the lead's original conditional-vulnerability hypothesis as future research. No production deployment, replacement score, reserved-period access or merge is authorized by this proposal.
