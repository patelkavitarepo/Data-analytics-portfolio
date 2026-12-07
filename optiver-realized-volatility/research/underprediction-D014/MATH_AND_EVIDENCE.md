# D014 — Mathematical properties, saved evidence and untested explanations

**Planning evidence, not new experiment results.** Read [the concise plan](PLAN.md). Population formulas below assume positive volatility Y and the finite conditional moments used in each expression. They do not assume stock volatility follows a lognormal law or that the fitted model is correctly specified. Existing zero-target treatment remains unchanged.

## A. Log fitting and exponentiation

For an unrestricted predictor, expected squared log error is minimized by `m(X)=E[log Y|X]`. Jensen gives

```text
exp(m(X)) <= E[Y|X].
```

The inequality is strict for nondegenerate conditional log volatility under the required moments. Thus exponentiating an oracle log-mean generally yields a geometric-mean quantity rather than the arithmetic conditional mean that minimizes level squared error. It is a conditional median only with additional assumptions about conditional log residuals. The actual finite, penalized, possibly misspecified Ridge function f(X) is not guaranteed to equal m(X).

A useful identification boundary is the identity

```text
E[Y|X] - exp(f(X))
  = [E[Y|X] - exp(m(X))] + [exp(m(X)) - exp(f(X))].
```

The first term is the population Jensen gap; the second includes estimation, shrinkage, misspecification and distribution differences. Saved errors alone do not identify either conditional term or assign percentages of observed 2015 bias to them.

For the proposed residual probe, on the SAME past out-of-fold rows let `r_i=log(y_i/p_i)`. Then

```text
G = exp(mean(r_i))
S = mean(exp(r_i))
S/G = mean(exp(r_i - mean(r_i))) >= 1.
```

G adjusts the residual log location; S adds an empirical dispersion component. S*p is motivated by retransformation, but a single unconditional factor is not generally `E[Y|X]` under heteroskedastic or changing residual distributions. Comparing p with S*p alone confounds location and dispersion, which is why G is included. Any gain would remain a controlled scaling observation, not proof that retransformation explains the whole model bias. [Duan's original retransformation paper](https://doi.org/10.1080/01621459.1983.10478017) motivates smearing; no smearing estimate was computed here.

## B. Ridge's directional implications

[The existing fitting code](../../daily_study/forecast.py) uses `StandardScaler` and `Ridge(alpha=..., solver='svd')` with the default fitted intercept. The pinned [scikit-learn 1.7.2 implementation/documentation](https://github.com/scikit-learn/scikit-learn/blob/1.7.2/sklearn/linear_model/_ridge.py) specifies residual **sum** of squares plus alpha times squared slope norm. No sample weights are passed.

For centered standardized X and z=log Y, the normal equations are

```text
beta_alpha = (X'X + alpha I)^(-1) X' (z - mean(z))
intercept = mean(z)                         (up to numerical precision)
```

The intercept is not penalized. Consequently the training mean fitted log value equals the training mean log target, even when slopes shrink. Larger alpha does not simply subtract a constant from all forecasts. Singular-direction shrinkage factors depend on `d_j²/(d_j²+alpha)`; changes at a particular new X may be positive or negative. Correlated-feature coefficients need not each move monotonically toward zero. Moreover, alpha/n is the equivalent penalty coefficient if residual sums are expressed as mean loss, so alpha 100 has different relative strength across training sizes.

Existing coefficients/scalers and prediction inputs allow an algebraic `log p = intercept + standardized_inputs @ coefficients` decomposition (D013 already verified the full replay). Such terms are basis-dependent and correlated, not causal feature effects. The intercept alone is not the average realized volatility. Missing training targets prevent checking the empirical arithmetic/geometric training gap, and missing X'X/X'z prevent recovering alpha-10 coefficients from alpha-100 coefficients. Solving a new-alpha system would itself be a training experiment and is not performed now.

## C. Training objective and selection metric are distinct

For unrestricted conditional point forecasts, level squared error favors `E[Y|X]`; absolute error favors a conditional median. With finite inverse moments, squared percentage error satisfies

```text
E[(a-Y)^2/Y^2 | X]
 = a² E[Y^-2|X] - 2a E[Y^-1|X] + 1

a_RMSPE(X) = E[Y^-1|X] / E[Y^-2|X].
```

The positive square root in RMSPE does not change which forecast minimizes squared percentage loss. This target generally differs from both arithmetic mean and log-mean forecasts. For example, **only under an assumed conditional lognormal distribution** with log mean m and log variance s², the three targets are `exp(m+s²/2)` (level SSE), `exp(m)` (log SSE) and `exp(m-3s²/2)` (percentage SSE). This is an analytic illustration, not a distribution fitted to these stocks.

v1.0 does **not** train coefficients by percentage error: it fits penalized log SSE and then uses tuning RMSPE to select among four alpha candidates. Selecting among a finite grid is not equivalent to optimizing the population RMSPE target pointwise.

A minimal future objective comparison can freeze p_i and vary only a positive multiplier c on the same past out-of-fold sample:

```text
c_log = exp(mean(log(y_i/p_i)))
c_level_SSE = sum(p_i*y_i) / sum(p_i²)
c_percentage_SSE = sum(p_i/y_i) / sum((p_i/y_i)²).
```

The feature coefficients and forecast shape remain fixed; the only changed element is the criterion estimating c. No factor has been calculated. This experiment can show how different losses prefer different scales in that restricted family, not why the original full coefficient estimates were biased. It is a calibration experiment requiring approval, not a hidden score adjustment.

## D. Existing 2014 tuning evidence — observed, not causal attribution

The [saved score file](../forecast-D008/results/tuning_scores.json) and [selected settings](../forecast-D008/results/selected_settings.json) were read and their hashes checked against the unchanged v1.0 bundle ledger. The tuning code constructs a common stock/date sample across four alphas and both masks before scoring. Each row below pools **57,408 policy records**, not 57,408 independent market events. Metrics combine the original 2014 Q3/Q4 folds and both policies; they are not the 2015 headline scores. Absolute errors/bias are five-session volatility pp.

| Family | Alpha | RMSPE | MAE, pp | RMSE, pp | Bias, pp |
| --- | ---: | ---: | ---: | ---: | ---: |
| M1 | 0.1 | 0.792593 | 1.189724 | 1.838688 | −0.223545 |
| M1 | 1 | 0.787828 | 1.187876 | 1.834785 | −0.225031 |
| M1 | 10 | 0.765116 | 1.175632 | 1.815131 | −0.234669 |
| M1 | 100 | 0.729006 | 1.142621 | 1.776997 | −0.260291 |
| M2 | 0.1 | 0.799595 | 1.186419 | 1.846524 | −0.234433 |
| M2 | 1 | 0.791883 | 1.184209 | 1.840481 | −0.238098 |
| M2 | 10 | 0.759720 | 1.170122 | 1.813771 | −0.254067 |
| M2 | 100 | 0.719571 | 1.131214 | 1.768003 | −0.274551 |

**What this shows:** within this historical tuning comparison, increasing alpha accompanies more negative pooled bias and lower values of every reported error metric. RMSPE, MAE and RMSE all minimize at 100 for both families. Selection by the alternative saved metrics would therefore make no selected-alpha change inside the existing candidate set. No grid expansion is justified merely to force a disagreement.

**What it cannot show:** how much of 2015 bias alpha 100 caused, per-stock/per-fold uncertainty of the tuning comparison, the optimum outside the grid, or the effect of changing the full training objective. Those require missing row-level tuning predictions/fit records or exact training histories. An association between saved coefficient magnitudes, training counts and subsequent bias would not identify regularization as its cause.

## E. Data feasibility and provenance limits

D013 already established 463/482 conservative M1 and 450/482 M2 stocks with negative average 2015 errors, and the opposing absolute/percentage loss contributions. Those tables and calculations are reused through links, not rerun. No D013 human interpretation is inferred from the lead's new research priority.

The public bundle contains 2015 predictions with features, alpha-100 evaluation coefficients/scalers, aggregate tuning scores and settings, but not row-level `tuning_predictions.parquet`, full tuning fits or original 2013–2015 training panels. A fresh filename inventory found none of those histories in this workspace. Aggregate bias/MAE/RMSE/RMSPE cannot recover residual distributions or objective-specific scale factors. Evaluation coefficients cannot recover the training Gram matrix. Saved moments do not invent missing training rows.

Before any approved probe, require the original forecast-run output-hash ledger as well as source/design fingerprints; matching aggregate totals alone cannot authenticate recovered row-level files. Recovered records must match stock/date/policy/fold keys, original eligibility/scalers and matured labels. Calibration records must end before the first 2015 origin; no 2015 error may choose a scale. Unsupported stocks/cohorts and policy duplication must be disclosed. Reuse of previously selected 2014 tuning records and already examined 2015 outcomes makes follow-up exploratory, not independent confirmation. Missing records block their probes rather than weaken standards. No new data download, retraining, calibration or protected-period access was performed for this plan.
