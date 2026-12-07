# D014 — Available evidence and unresolved controlled probes

**Saved-record investigation complete; controlled empirical probes blocked. Human interpretation pending.**

Workflow deliverables: **4/5 complete (80%)**. Feasibility: **3/3 assessed**. New empirical probes: **0/3 completed (0%)**. Milestone 4 is not counted as complete: the original records needed to execute H1/H2/H3 could not be authenticated. The other milestones cover provenance, saved-record/mathematical work, probe decisions and this reproducible evidence report.

[Approved plan](PLAN.md) · [Mathematical derivations and original tuning table](MATH_AND_EVIDENCE.md) · [Independent verification](VERIFICATION.json) · [Checks/progress](CHECKS.json) · [Unchanged D013 evidence](../bias-D013/README.md)

This is exploratory follow-up on previously examined 2013–2015 evidence from the Plotly daily-price study. Research/models remain v1.0; presentation remains v1.1. No factor was estimated, model retrained, grid expanded, new benchmark implemented, metric changed, forecast recalibrated or production app modified. Reserved 2016–2018 remains unopened.

## 1. Provenance and feasibility

All **22 pinned v1.0 artifacts** match their original bundle hashes. The original forecast source/design and D013 output ledger were checked. D013's verification was reused; its diagnostic analysis was not rerun. New term-level arithmetic was checked against the original predictions and D013's saved sample counts/bias.

An attached-workspace filename inventory found no original row-level tuning prediction/fit files, complete training panels, training matrices or cross-products. Observed output-hash ledgers belong to later diagnostic runs and do not list the original tuning predictions/fits. They cannot authenticate the missing training run. No training/archive body was opened by the inventory. This does not establish that records do not exist in other storage. [Recorded inventory](results/inventory.json) · [Verified inputs](results/provenance.json).

| Probe | Status | Missing requirement | What was NOT substituted |
| --- | --- | --- | --- |
| H1: log-location/dispersion scale probe | **Blocked — not run** | Original pre-2015 out-of-fold alpha-100 predictions/targets, dates, maturity and original run hash ledger | No calibration on 2015 residuals, factor inferred from average bias or invented training distribution |
| H2: alpha 10 versus saved 100 in Q1 | **Blocked — not run** | Exact original training matrices or sufficient cross-products, row identities/scalers/maturity/provenance | No new-alpha solution inferred from alpha-100 coefficients or replacement history |
| H3: objective-specific scale probe | **Blocked — not run** | Same authenticated pre-2015 row-level records as H1 | No criterion-specific multiplier estimated on 2015 outcomes or fabricated row predictions from aggregate scores |

The audit is not a probe runner. Merely adding a matching filename cannot authenticate it or trigger a fit. [Machine-readable dispositions](results/probe_status.json). Missing records remain unresolved; no download or weaker substitute was used to claim an experiment succeeded.

## 2. Established mathematics, separate from observed cause

- An unrestricted squared-log-error predictor targets `E[log Y|X]`. Its exponential generally differs from `E[Y|X]`, by Jensen's inequality. Actual finite penalized Ridge predictions are not guaranteed to equal this oracle. The true conditional Jensen gap and the fitted-function error cannot be separated from saved forecasts alone.
- v1.0's intercept is unpenalized. With centered training inputs it equals the training mean log target up to numerical precision. Shrinkage acts on slopes and need not lower every forecast. A fixed alpha does not identify its effect on 2015 errors without a matched alternative fit.
- Level squared error, absolute error, squared-log error and percentage-squared error favor different point quantities. Under the required finite inverse moments, the percentage-squared-error optimum is `E[Y^-1|X]/E[Y^-2|X]`. This is a mathematical property, not evidence that it caused a measured portion of these models' bias.

The conditional-mean gap, shrinkage, misspecification and changing market/data distributions can interact. No causal percentage is estimated. Full assumptions, derivations and limitations are preserved in [MATH_AND_EVIDENCE.md](MATH_AND_EVIDENCE.md).

## 3. New saved-record audit: intercept reference and slope terms

For each original fit, let `b` be its saved intercept and let `p` be the existing forecast. We calculate only the algebraic reference `g=exp(b)` and the identity

```text
p - actual = (g - actual) + (p - g).
```

**g is not a new forecast, benchmark, estimated smearing factor or conditional mean.** It is an algebraic quantity from an existing coefficient. No RMSPE/MAE/RMSE is computed for g and no alternative prediction file is produced. The two terms are not identified causal components of bias. In particular, a gap between this reference and 2015 outcomes cannot be called the actual conditional Jensen gap; the original training arithmetic means and true conditional distributions are unknown.

All rows below use exactly the original **111,428 matched observations per policy across 482 stocks**. Means of g are computed per saved stock/quarter fit and then averaged over those original evaluation rows; they are not `exp(mean(b))` or an equal-fit average. Percent columns describe five-session variation; differences use volatility percentage points (pp).

| Policy | Model | Mean reference g, % | Mean existing p, % | Mean actual, % | Mean g−actual, pp | Mean p−g, pp | Existing bias, pp |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| narrow | M1 | 2.4656 | 2.6874 | 3.1930 | -0.7274 | +0.2217 | -0.5057 |
| narrow | M2 | 2.4656 | 2.7749 | 3.1930 | -0.7274 | +0.3092 | -0.4182 |
| conservative | M1 | 2.4526 | 2.6476 | 3.1930 | -0.7405 | +0.1951 | -0.5454 |
| conservative | M2 | 2.4526 | 2.7170 | 3.1930 | -0.7405 | +0.2644 | -0.4761 |

For conservative M1/M2, the original forecasts are above their saved-intercept reference in **60.18%/62.53%** of headline rows. Their average p−g is positive, while average p−actual remains negative. These measured identities do not determine whether a smaller alpha would raise or lower forecasts, or whether retransformation would explain the discrepancy. Feature log terms are correlated and basis-dependent, not causal feature effects. Full pooled/quarter/offset identities and mean feature terms are in [saved_fit_terms.json](results/saved_fit_terms.json).

![Saved fitted-function means and algebraic terms](results/saved-fit-terms.png)

Quarter results include sign changes in p−g; the positive pooled mean is not a claim about every observation or quarter.

![Quarterly algebraic terms](results/quarterly-fit-terms.png)

## 4. Regularization and selection evidence already saved

The original 2014 tuning grid tests alpha 0.1, 1, 10 and 100 on a common cohort. Each candidate score pools 57,408 policy records across the original folds/masks, not independent market episodes. Its existing endpoint biases are:

| Model | Bias at alpha 0.1, pp | Bias at alpha 100, pp | Difference, pp |
| --- | ---: | ---: | ---: |
| M1 | -0.223545 | -0.260291 | -0.036746 |
| M2 | -0.234433 | -0.274551 | -0.040118 |

These are sensitivity observations from the recorded 2014 tuning run, not a numerical attribution of 2015 bias. No row-level tuning outcomes are available to construct paired stock/fold uncertainty. No error bar is fabricated from eight aggregate records.

**RMSPE, MAE and RMSE all select alpha 100 for both families within this existing grid.** The saved selector audit therefore has no selected-alpha difference to attribute to choosing RMSPE over those alternative metrics. This does not make the population objectives equivalent, prove that the grid contains a globally optimal model, or test a changed coefficient-training loss. [All original scores/selectors](results/tuning_audit.json).

![Original 2014 tuning sensitivity](results/original-tuning.png)

The saved evaluation fits have **129–601 training rows**; median support is 474 under narrow cleaning and 413 under conservative cleaning, in each family. Because the objective uses residual sums, alpha/n ranges **0.1664–0.7752** when expressed as a mean-loss penalty coefficient. This normalization is not a measured shrinkage effect or effective degrees of freedom: the training design geometry is missing. [Training-record profile](results/training_profile.json).

## 5. Matching samples and uncertainty

Only the known, hash-authenticated 2015 prediction bundle is read. Matching stock/date/policy identities, the actual quarterly fit, training-label maturity and positive headline eligibility are checked. D013 sample counts and original biases remain unchanged. No outcome chooses an alpha, scale or favorable cohort.

For the new algebraic terms, use the existing **1,000 joint calendar-block draws**, seed 8009, lengths 20 and 60, with all stocks/models/policies drawn together. There are only **13/5 calendar blocks**; interval coverage and independent economic episodes are not established. Intervals condition on saved fits, not retrained models. The 20-session conservative p−g intervals are **[+0.1188,+0.2799] pp for M1** and **[+0.1208,+0.4336] pp for M2**. They quantify descriptive calendar variability in the algebraic terms, not mechanism identification or the effect of changing alpha.

All five origin offsets are retained and reconcile with the pre-existing D013 offset ledger. Their new term summaries appear alongside full-sample/quarter rows; none is selected to favor a result. Shared shocks remain after overlap reduction. Quarter-level long-block intervals can be unsupported: up to **76/1,000** draws omit a quarter entirely. Finite/unestimable counts are explicit. [Term intervals](results/term_uncertainty.json). Marginal interval endpoints should not be added as a confidence interval for their sum.

No paired uncertainty or performance comparison is reported for H1/H2/H3: **none ran**. Their future controls remain exactly those registered in the approved plan, including chronological calibration, matching samples, existing metrics and both policies. No probe combines a scaling change with a regularization change.

## 6. Verification and reproducibility

- **13 audit tests passed** locally on Python 3.12.14, final run 0.35s. Synthetic fixtures test safeguards/identities; they are not substitute experiments. Coverage includes untrusted filename/ledger gates, unopened training/archive bodies, original-grid/sample checks, protected dates, scaler validation, term identities, all-offset accounting, JSON evidence types, network/training-import prohibition and v1.0/D013 write protection.
- Independent arithmetic verified **40 pooled/quarter/offset term records with maximum scalar difference 0.0**, eight unchanged tuning rows and six selector outcomes. Input/output hashes and blocked statuses were also checked. [VERIFICATION.json](VERIFICATION.json).
- A first export caught a NumPy-integer JSON serialization error; it was fixed and covered by a regression test. No partial export was accepted as verified evidence. The final run completed and was independently checked before being published.
- Six unchanged numeric/chart outputs were byte-identical across successful runs while all-offset summaries were added. Workspace inventories are contextual metadata and may differ across machines or after creating outputs; identical inventory paths are not a numerical reproducibility claim.
- The three charts were visually inspected. Original v1.0/D013 blobs and append-only research histories are checked separately in [CHECKS.json](CHECKS.json). Remote CI status is separate from local tests.

From `optiver-realized-volatility/`, use a fresh ignored environment/output directory:

```bash
python -m venv artifacts/d014-venv
source artifacts/d014-venv/bin/activate
python -m pip install -r research/bias-D013/requirements.txt
OPENBLAS_NUM_THREADS=1 MPLCONFIGDIR=/tmp/d014-matplotlib python -m daily_study.underprediction_audit --output artifacts/d014-reproduce
python research/underprediction-D014/verify_audit.py --results artifacts/d014-reproduce --output artifacts/d014-verification.json
python -m pytest -q tests/test_underprediction_audit.py
```

This command audits available records only. It never runs H1/H2/H3, fetches data, fits a model or estimates a calibration factor. Output paths must be fresh D014 evidence or ignored artifacts. The checked provenance, source versions and file hashes are in [manifest.json](results/manifest.json) and [output_hashes.json](results/output_hashes.json). No live app/deployment file is changed.

## Human interpretation — pending

The mathematical possibilities, saved empirical relationships and unexecuted probes remain separate. We cannot identify the cause or partition the observed bias with the records currently available. No scientific conclusion is attributed to the lead, no production model change is proposed, and neither PR #20 nor PR #21 is merged.

**How do you interpret positive average slope terms alongside negative forecast bias, and the fact that all three saved selection metrics choose the same alpha?**
