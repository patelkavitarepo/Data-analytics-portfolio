# AI implementation log — separate from human decisions

## 2026-11-09 — Research foundation

**AI-assisted implementation:** created a separate worktree and feature branch
`feat/002-optiver-research` from `origin/main`. Project 001's checkout, code,
requirements, branch, and PR were left unchanged. This project has its own ignore
rules, dependency list, pytest configuration, research documents, and workflow.

**Source review:** consulted indexed official competition data/evaluation/host-Q&A
material. Found a direct Kaggle network denial and no configured local Kaggle
credentials. This is a data-access blocker, not an empirical finding.

**Code written by AI assistance:** target-free book/trade features, within-window
realized volatility, explicit zero-depth/coverage behavior, RMSPE validation,
manifest-gated local discovery runner, SHA-256 source tracking, stock profile and
chart generation, explicit-context similarity/count utility, private review UI,
and synthetic-fixture tests. No complex or simple prediction models were trained.

**Methodological proposals drafted by AI assistance:** indicator definitions,
factor/selection-bias warnings, individual/pooled/shared/static-peer/context-aware
comparisons, controls, nested time-group validation, and publication boundaries.
These have not been adopted as human decisions. No empirical interpretation is
attributed to the lead.

**Empirical outputs:** none. Test outputs are temporary synthetic fixtures and are
not portfolio findings. Official schema compatibility, data coverage, economic
validity, and forecast performance remain untested on real competition files.

### Verification actually run

- Python 3.12.14, pandas 2.3.3, NumPy 2.5.4, PyArrow 26.0.1, Plotly 6.9.0,
  Streamlit 1.67.0, pytest 9.2.0. Reused an already installed environment without
  changing Project 001's dependencies.
- `python -m pytest -q` from the project folder: **13 passed** in 1.38 seconds on
  the current code. This includes a temporary Parquet-to-feature-to-chart run
  using labeled synthetic fixtures and a deliberately unreadable target file,
  verifying that the initial runner never reads target values or excluded windows.
- Real Chromium browser against the running UI at port 8504, 1024×1366 touch
  viewport: correct no-data warning, zero market charts/metrics, zero application
  exceptions, and zero JavaScript page errors. This is not an iPad Safari test.
- Project 001 checkout: `git status --porcelain` was empty; its files were untouched.
- No official-data audit, fitted relationship, model score, or interpretation has
  been run. Python 3.11/3.12 CI is configured; remote results are distinct from
  this local run and must be checked independently.


## 2026-11-09 — Approved daily-data pilot: integrity investigation only

The lead approved the Plotly source and provisionally approved five sessions; D002
records those human decisions without changing D001. AI assistance wrote the
daily_study audit/target utilities, tests, evidence ledger and quality report.
The original Optiver tools are preserved and their initial README is archived;
no claim is made that the daily pilot uses Optiver microstructure observations.

Actually executed:

- Read the unchanged 619,040-row source, verifying its SHA-256 before/after.
- Cross-checked all dates against XNYS sessions (exchange-calendars 4.13.2).
- Audited fields, missing stock sessions, OHLC contradictions, repeated records,
  large returns and simple-ratio candidates; researched 24 evidence-led cases.
- Generated real-data issue registers, policy-effect counts and three SVG figures.
  No raw source CSV, credentials, or full target table was committed.
- Previewed proposed exclusions without writing corrected/cleaned prices; all
  future-target use was limited to integrity/count sensitivity, not model fitting,
  relationship discovery, regime choice or selection on forecast results.
- `python -m pytest -q`: **20 passed** in 2.45 seconds on Python 3.12.14. Five
  warnings came from exchange-calendars/NumPy timedelta compatibility; tests did
  not fail. Tests use labeled mathematical fixtures, not fabricated market evidence.
- `pip check`: no broken requirements. A separate project-local research virtual
  environment was installed; Project 001's dependencies were not changed.
- The full actual-data target panel was independently cross-checked against NumPy
  sliding six-close windows (separate from the shift-based implementation).
- SVG visual inspection via browser capture encountered a file-URL policy block,
  then a screenshot timeout over local HTTP. An equivalent PNG plot of the same
  actual case-study observations was generated for visual inspection; no browser
  screenshot success is claimed.
- Project 001 checkout remained clean at commit 05eb505; it was not modified.

The proposed mask policy, final adjustment basis, chronological fold boundaries,
context definition and model choices remain unapproved. No predictive model was
trained, no replacement price was invented, and no PR was merged. The complete
corporate-action history and all 72 unresolved general extreme moves remain open.

## 2026-11-09 — D003 provisional cleaning implementation (AI work)

D003 separately records the human approval and its conditions. AI assistance
implemented the approved masks in `daily_study/clean.py`, retaining the unchanged
source and a full aligned-original artifact. No observations were deleted or
replaced. A narrow comparison quarantines internally inconsistent records; the
conservative view adds repeated-record suspicion. Both share the verified economic
boundary guards; an error-only reference prevents those events being mislabeled
as data errors. These comparison definitions and fixed selection-audit bands are
implementation recommendations, not additional choices attributed to the lead.

Actually executed on the approved 619,040-row source:

- Persisted versioned raw/reference/narrow/conservative views in the ignored
  `artifacts/clean-D003-v1-final` run, with price/return/target reason codes, target
  end dates and OHLC-feature eligibility. No prediction model or training split.
- Produced 2,315 direct cause/review entries and exhaustive links from each of the
  153 narrow / 9,599 conservative newly unavailable targets to actual price or
  boundary causes. The first development run correctly stopped on a missing cause
  mapping in the error-only reference; that mapping was fixed and regression-tested.
  Incomplete development output is not the final verified run.
- Compared stock, origin-date, year, fixed observed market-direction/variation and
  activity-proxy bands. Raw and quality-eligible proxy definitions are both shown;
  neither uses future target values as a context indicator or fits a predictive regime.
- Verified unchanged source hashes, exact original-field equality for all recorded
  rows in the aligned artifact, no invented analysis prices, nested mask coverage,
  and all per-run artifact hashes on the actual data.
- Verified AMD/VRTX event returns and all five preceding shock-containing labels
  for each survive in both policies. This is not a claim that every genuine event
  has been adjudicated.
- `python -m pytest -q`: **24 passed** in 3.35 seconds, Python 3.12.14, after final
  implementation changes. Tests include immutable source, policy nesting, missing
  opening-price behavior, no magnitude clipping, action/origin timing, complete
  cause attribution, paired-date hindsight, and tamper detection. Eleven warnings
  are third-party NumPy/exchange-calendar timedelta deprecations, not failures.

The raw source, detailed analysis views and hash registry remain private working
artifacts; public review exports contain the full reason ledger, downstream cause
links, aggregate availability/rates, manifest and concentration chart. No API
credentials or restricted Kaggle files were used or committed. Full-day market
condition labels are descriptive audit choices, not adopted forecasting contexts.
Original feed delivery timestamps remain unknown; 1,066 first repeated records
need future-session comparisons. Point-in-time validity is not claimed.

No training or merge was performed. Project 001's checkout and dependencies were
unchanged. The next proposed no-model descriptive experiment is left for the lead
to review and choose the economic context before implementation.

## 2026-11-09 — D004 broad-decline descriptive evidence (AI implementation)

The human lead chose broad declines and supplied the reasoning and requirement
for interpretation before AI conclusions; D004 records that separately. AI
operational definitions, support guards, discovery cutoff and screen were fixed
in design.json and committed at a0977d8 before relationship results were inspected.
No claim is made that the lead separately chose those numerical parameters.

Implemented daily_study/declines.py and decline_diagnostics.py. The primary run
loads only date/stock/log_return through 2015-12-31; no future-target columns or
2016–2018 relationship results enter calculations. Integrity hash checks still
verify the existing whole clean artifacts. Stock and pair contexts exclude the
focal names and use common conservative donors; normalization excludes the current
return. Market control is descriptive unit-loading de-medianing, not a fitted
predictive model or a complete causal market-exposure adjustment.

Actually executed:

- Descriptive scan on 730 discovery sessions, 495 names with observed returns,
  489 supported profiles per policy and 119,316 supported pairs per policy.
- Retained all three mechanically selected primary examples plus three fixed
  controls, their sample counts, episode resampling, rank coefficients, matched
  dates and predeclared threshold sensitivities. No screening thresholds relaxed.
- Added explicitly post-hoc floor/transform, influential-observation, baseline
  variation, full-period signed-correlation and maximum-masking-difference checks.
  All checked variants are shown; no preferred floor chosen, no quote/zero changed,
  no new positive hypothesis candidate substituted. These checks are not falsely
  labeled as preregistered. The measurement results do not constitute an AI
  economic conclusion about the lead's hypothesis.
- Two complete primary runs reproduced the entire pair table exactly. A plotting
  shared-axis issue was corrected for the final evidence charts; no numerical
  descriptor or selected example changed. The final examples PNG was visually
  inspected, including the labeled covariance-contribution dates.
- Independent actual-data pandas deletion/median/correlation calculations agreed
  for 30 sampled policy/pair cases; final design and code hashes match the run.
- `python -m pytest -q`: **32 passed** on Python 3.12.14. Tests include exact
  leave-out medians, no future/current contamination of normalization, focal
  exclusion, fixed support screens, deterministic block resampling, filtered
  loading, zero-preserving diagnostic transforms and an end-to-end synthetic run.
  Mathematical fixtures are not market evidence. Eleven third-party timedelta
  deprecation warnings remain; they are not test failures.

Public review exports include the methods, charts, profiles, examples, every
screen-pass pair, measurement checks and manifests. The full pair scan remains an
ignored reproducible Parquet artifact. Source/cleaning policies and Project 001
were unchanged; no prediction model was trained and no PR merged. No AI assessment
of whether D001 is supported or rejected is issued before the lead interprets the
evidence. The next checkpoint is that interpretation, not automatic replication,
model training or selection of a preferred metric after looking at results.

## 2026-11-09 — D005 CVR mathematical investigation (AI assistance)

The lead supplied a cautious interpretation of D004 and the CVR objective; D005
records those human contributions separately. AI assistance drafted
`research/CVR-D005/README.md`: conditional-lift algebra, symmetry and probability
bounds, directional probability companions, historical stress definitions,
severity-mixture confounding, episode dependence, sparse-event identification,
multiple comparisons, masking/coverage and a staged later-replication proposal.
Primary methodological sources are linked. No claim of a new mathematical ratio,
confirmed reference stock or forecasting improvement is made.

Proposed history lengths, quantiles, evidence categories and uncertainty methods
are explicitly unapproved. The next recommended stage after methodology approval
is discovery-only support/precision feasibility, followed by another lead decision
before final operational gates and relationship assessment. No numerical composite
score, pair ranking or CVR production pipeline was implemented.

Actually executed (2026-11-10 UTC / 2026-11-09 America/New_York):

- Dataset-free `research/CVR-D005/verify_algebra.py` checked 45,415 synthetic
  positive-margin contingency tables for count/probability equivalence, symmetry
  and lower/upper probability bounds. All assertions passed. Both labeled
  synthetic examples passed: equal CVR but unequal directional conditional
  probabilities, and pooled CVR above one despite independence within severity
  strata. These calculations are not market evidence.
- Repeated the script and compared its JSON to the published result with `diff`;
  exact match. No full predictive/analysis test suite is newly claimed for this
  documentation-and-algebra change; the 32-test D004 run is recorded above.
- `git diff --check` passed. Project 001's separate checkout is clean and remains
  at `05eb5058a8ecde3a1aeb95e004e44c42ebe708e6`.

No market input files, future-target columns or later-period relationship data
were read for these calculations. The original source, cleaning artifacts and
all Project 001 files were not edited. No predictive training or merge. No human
approval of the proposed methodology is inferred from asking for investigation.

## 2026-11-10 UTC — D006 discovery support feasibility (AI implementation)

D006 separately records the lead's approval, objective of multiple references
with redundancy awareness/abstention, and explicit boundaries. AI assistance
committed the complete feasibility grid at 779af1e before results: four risk
measurements, 60/252-session own histories, 90th/95th quantiles, complete/80%
historical coverage, both masks, episode gap 1/5/10 and disclosed synthetic
precision cases. These are comparison settings, not lead-chosen final criteria.

Implemented daily_study/feasibility.py and tests/test_feasibility.py. Input
projection/date predicates restrict parsed observations to 2013–2015 and exclude
target columns. Market support calculations use exact two-focal-stock exclusion.
Anonymous distributions span all 122,265 pairs of discovery-observed names;
no D004 screen, observed pair CVR, candidate ranking, weighted score or predictive
model is computed. The severity-mixture ratio is a counterfactual from paired
stratum marginals, explicitly not observed pair dependence or causal adjustment.
The discovery-median severity split is retrospective diagnostic stratification,
not an as-of regime boundary. Own-stock stress baselines always end at t-1.

Actually executed:

- Full 64-case policy/definition audit on 730 discovery sessions, 495 observed
  names; stock support, matched masking/history checks, shared-calendar coverage,
  anonymous co-stress/episode counts, uncertainty feasibility and 50,000 labeled
  synthetic experiments. No relationship coefficient used to select a definition.
- Added mandatory D003 hash checks before/after the final run and software/code
  provenance, plus final PNG/SVG charts. Initial/final numerical definitions,
  coverage, masking, history, synthetic and stock-support registries match exactly.
  The final code hash matches the finalized run; three final charts visually checked.
- Final full suite: **42 passed**, Python 3.12.14, 4.59 seconds; 11 previously
  recorded third-party timedelta deprecation warnings. New tests verify timing,
  missingness, exact pair context/median, episode definitions, rare-event bootstrap
  failure, synthetic reproducibility, protected date/column loading, input tamper
  detection and an end-to-end no-model audit.
- Independent actual-data NumPy quantiles/manual histories agreed for 23,360
  stock-date/definition state cases; direct donor deletion agreed for six paired
  support-count cases. A first verification invocation failed on the working
  directory before reading input; corrected project-directory execution passed.
- Original CSV SHA256 is unchanged; four cleaning input hashes match D003 before
  and after. Public numerical exports exactly match the final run. Stock-support
  CSV contains all 31,680 profiles in policy/definition/alphabetical order and is
  losslessly compressed; no reference-stock ranking is published.

The feasibility report explains that coverage and sample concentration constrain
precision, broad severity remains a plausible common explanation, and independent
episodes cannot be certified from grouping rules. It proposes longer auditable
pre-2016 discovery history, not relaxing standards. Numerical planning examples
are explicitly hypothetical precision goals, not new thresholds. The report
separates simultaneous co-stress from future prediction and pairwise association
from incremental information after other references/own-stock/market controls.

No 2016–2018 relationship observations or target columns were parsed. Whole-file
byte hashes verify unchanged inputs without inspecting later relationships.
Source, masks and Project 001 remain unchanged. No training or merge. Final
operational definitions, evidence criteria, new sources and later-period
replication remain subject to human research decisions; no approval is inferred.

## 2026-11-10 UTC — D007 paused and D008 scope/plan (AI assistance)

The human D007 dataset-search authorization is retained, with its later paused
status explicit. Before the scope change, AI assistance probed public sources,
saved small downloads/metadata in ignored work/source-search-D007, and wrote
date-guarded source sampling helpers plus five synthetic tests (all five passed).
Some access succeeded, some requests were blocked or nonexistent. No source was
selected, no new stock relationships calculated, and no prediction model fitted.
The exploratory audit runner did not complete successfully. Its partial outputs
were not reviewed or promoted after the lead stopped the search; no test or data
finding is invented from that unfinished runner. Existing raw samples, code and
logs remain preserved rather than deleted.

D008 records the revised human priority: Daily Stock Volatility Prediction and
Model Failure Analysis on Plotly, preserving advanced reference research for
later. AI assistance prepared research/forecast-D008/PLAN.md with three explicit
comparisons, a five-session target, past-only features, 2014 tuning/2015 internal
walk-forward evaluation, label-maturity purging, both masks, metrics, failure
analysis, testing and dashboard deliverables. Specific numerical settings and
Ridge/feature choices are **proposed**, not approved human decisions.

Freeze completed D001–D006 at db4d868a46e7436afcfb41668fcf229a7860d978 under
research-d001-d006-freeze. No historical result, price or cleaning rule is changed.
Preserve paused D007 access records with temporary release signatures removed
and local artifact fingerprints; retain the preexisting sampling code/tests.
No new model implementation or training begins before plan approval. No 2016–2018
relationship outcomes/model scores are inspected. Project 001 remains unchanged;
no merge. The next checkpoint is approval of the proposed limited experiment.

## 2026-11-10 — Approved D008/D009 forecasting project (AI implementation)

D009 records the human approval and added requirement to explain metric
disagreements without hiding difficult cases. AI assistance committed design.json
at 19dfa81 before fitting: exactly M0 historical volatility, M1 per-stock Ridge,
M2 the same family with broad-market inputs; fixed features, alpha grid, support,
purging, tuning maturity, 2015 refits, both masks and diagnostics. No reference
selection, new architecture, dataset search or reserved-period evaluation.

Implemented forecast.py, forecast_analysis.py, lossless bundle/snapshot helpers,
independent verification and forecast_app.py. Original app.py/Optiver tools stay
available. Added explicit runtime dependencies and optional browser requirements
inside Project 002; Project 001's environment/files are not changed.

Actually completed before the usage interruption: training and analysis on the
approved discovery-only fields; 13,984 tuning fits and 7,712 quarterly evaluation
fits across the two Ridge families, policies and eligible stocks. These are
instances of the same approved families, not added architectures. Alpha=100 for
both families, selected on common 2014 tuning outcomes before 2015 scoring. Keep
the tested grid boundary and log-response/extrapolation limitations disclosed.

The initial full run passed 12 new integrity tests; a subsequent full suite passed
59. Audit additions then recorded fit-exclusion counts and target reason bits;
the final run preserves every original prediction column and five numerical
score/settings/failure registries exactly. No score-driven retuning. Resume work
reviewed existing outputs instead of repeating training.

Actual results: 482 pre-2015-qualified stocks, 111,428 identical headline
stock-dates under both policies. Conservative M0/M1/M2 RMSPE is
0.877403/0.568784/0.576540; MAE is 0.013722/0.011973/0.011865 volatility units.
M2's MAE/RMSE point improvement over M1 conflicts with its RMSPE deterioration.
The smallest 1% of actual targets contribute 23.68% of M2's squared percentage
loss but 1.26% of absolute loss. No positive targets are trimmed; headline zero
target count is zero. Highest-realized-volatility and quarter failures are retained,
not replaced with more favorable metrics or samples. Results are presented before
the lead's interpretation; no economic conclusion is attributed to the lead.

Verification actually executed after completing the dashboard:

- **63 tests passed**, Python 3.12.14, latest full run 24.03 seconds; 11 existing
  third-party timedelta deprecation warnings. New checks cover target/purge
  timing, tuning labels before 2015, train-only scaling, protected columns/dates,
  zero/tiny-target metrics, aggregate ranking reversal, joint-date resampling,
  end-to-end synthetic fitting, snapshot tamper/protected dates and read-only UI.
- Independently replayed all **460,486 stored evaluation Ridge forecasts** from
  coefficients/scalers with maximum absolute difference 0.0 and no refit.
  Reconstructed **242,410 targets** and **241,741 baseline forecasts**, and all
  six headline metric records to serialized precision. All fit-label end dates
  precede validation; all tuning labels finish before the first 2015 forecast.
- Exported a lossless, self-contained 2015 dashboard bundle with hashes. Only its
  derived Parquet files are allow-listed; raw/other artifact/held-out inputs stay
  ignored. The dashboard reads fixed results and never trains. It supports paths
  relative to its file, including launch from the repository root.
- Real Chromium exercised tabs, policy/metric/stock controls, failure model and
  criterion, prediction CSV and full eligibility CSV, plus a 390-pixel touch
  layout with no page overflow, application exception or JavaScript error.
  Verified the full ledger contains all 505 names / 127,260 origins per policy,
  including excluded cohort names and last-five unscored dates. Fixed native
  dark/light contrast and test selectors sensitive to Streamlit rerenders.
  This is not a physical iPad/Safari test.
- Installed only runtime requirements into a fresh virtual environment and
  loaded the dashboard with its real bundle and three metric cards, no exceptions.
  Added calendar/matplotlib explicitly because inherited development dependencies
  otherwise could have hidden a hosted-install failure.
- For failures, retained actual PWR/KMI/MDLZ/KLAC return paths and quote excerpts.
  Verified primary company announcements as retrospective context, never forecast
  inputs or proof of precise causation. KMI saved-fit replay shows out-of-training-
  range inputs; that post-hoc explanation did not change the model or cleaning.
- Source/D003 input hashes and frozen analytical/evidence directories remain
  unchanged. No 2016–2018 model observations, targets or scores enter this stage.

README/RESULTS include actual scores, both masks, coverage, uncertainty, failures,
metric weighting and limitations, reproduction, the hosted entry path and clear
human/AI authorship. D001–D006 remains frozen; advanced reference research remains
future work. PR #2 is to remain draft/unmerged. No later-period authorization or
economic interpretation is inferred from completed implementation.

### Final reader/CLI regression

After the main implementation commit, an extra short-lived snapshot CLI aborted
at interpreter teardown after successfully reading dotted ticker names. Changed
only the read-only snapshot helper to synchronous Parquet reads (threads and
prebuffer disabled), avoiding background-reader shutdown behavior. Standalone
processes and a new subprocess regression exit cleanly, including BF.B/BRK.B.
No forecasting code, model, artifact value, metric, mask or date split changed.
Final full suite: **64 passed** in 16.77 seconds, same 11 existing warnings.
The main implementation's 63-test remote workflow completed successfully; the
follow-up commit's current remote checks are checked separately. PR remains
draft/unmerged and the reserved evaluation period remains unopened.

## 2026-11-10 — Record D010 human interpretation (AI documentation assistance)

Recorded the lead's supplied interpretation verbatim in DECISIONS.md, preserving
the two proposed explanations as unproven hypotheses and the unfamiliar-condition/
baseline-reliance idea as a future question. Linked the interpretation from the
results report and README, separately from confirmed numerical comparisons.
No interpretation, cause, model improvement or new authorization is invented.

Documentation only: no source data or reserved-period observations read, no
model implementation/training, no forecast/metric/mask/artifact changes and no
merge. No model tests or analyses are rerun for this text-only change; formatting
and the documentation diff are checked. Frozen D001–D006 and Project 001 remain
unchanged. Future experiments require the lead's approval.


## 2026-12-06 — v1.1 presentation update (AI documentation assistance)

Reviewed current `main` at `ccdfb87a3d09730b0caa49c61b510ef8c7db6b06`, the merged PR #2, project READMEs, D008 design/results and saved aggregate score JSON. Inspected the existing comparison PNG and reused it unchanged. Project 001's README was inspected on its separate implementation branch without modifying it. Created an isolated `docs/stock-volatility-lab-v1.1` worktree/branch from current `main`.

Added the portfolio homepage, a pointer from the legacy `Read me.md`, a recruiter-facing Project 002 overview, live link supplied by the lead, signed-bias table and accessible metric/failure explanations. Kept research paths and artifacts intact. Updated active deployment references while preserving historical records. Added a folder migration recommendation (no rename) and a separate audit proposal (no experiments). D012 records only the lead's actual scope/constraints; audit methods and proposed settings are AI recommendations awaiting approval.

No source dataset or reserved-period observations were opened; no model was trained or refit; no saved forecast, metric, cleaning mask, application, dependency, configuration, workflow, or Project 001 file was changed. No Streamlit settings were accessed or altered. Historical test counts remain attributed to v1.0; model tests are not rerun for a documentation-only edit. Documentation checks and their actual outcome are recorded in the review PR.


## 2026-12-06 — Recruiter cleanup and repository reviews (AI documentation assistance)

Created `docs/stock-volatility-lab-recruiter-cleanup` from main `2784a8b9da3f81cfc0ec09a4522ce07ac028cd5d`. Condensed Project 002's README and retained the complete previous README byte-for-byte inside TECHNICAL_GUIDE.md, preserving relative links and compatibility heading IDs in the concise overview. Added the lead-requested bias caveat to the portfolio homepage without causal attribution. The existing audit proposal remains unchanged and linked from the technical guide.

Reviewed PR #1 metadata, changed-file scope, root integration files, test source, historical CI status and validation documentation without modifying its branch or opening its bundled CSV. A merge-tree simulation found conflicts in README.md and Read me.md; no working-tree merge or integration fix was performed. Recorded root theme/dependency/test-discovery risks and required future checks in docs/PROJECT_001_MERGE_REVIEW.md, supported by current Streamlit documentation. No compatibility failure or fresh Project 001 test result is invented.

Inventoried 18 existing remote branches using fetched refs, commit reachability, open/merged PR metadata and the explicit ingestion-branch workflow reference. Distinguished squash-published tips from exact ancestry and marked possible obsolescence as requiring owner review. No branch/tag/PR was deleted, renamed or closed; no workflow was dispatched. The new documentation branch is the only remote branch added by this task. D012's follow-up records the actual human instructions separately from these AI implementation/review recommendations.

Documentation checks verify links/anchors, full preservation of the prior README, exact old log prefixes and unchanged non-documentation Git blobs. Model suites and research analyses are not rerun locally for this edit. No app, configuration, requirement, model, mask, forecast, saved score or research artifact changes; no raw or reserved-period observations are opened; no deployment setting or audit experiment is changed. Actual check results are reported in the review PR.


## 2026-12-06 — D013 planning only (AI research assistance)

Created `research/d013-forecast-bias` from published main `3657f07a125454d159ddcb927e2a35465802bf19`. Read the fixed D008 design/manifest, existing KMI evidence and source definitions for saved predictions, fit records, feature construction and bundle export. Listed artifact paths without opening Parquet observations or calculating new diagnostics. Code inspection shows full training extrema are not persisted per fit and committed return panels cover 2015 only; no original complete training history was located in the workspace inventory.

Drafted bias-D013/PLAN.md with the five requested diagnostic questions, paired sample/metric preservation, forecast-time versus retrospective distinctions, training-range feasibility and explicitly limited standardized-distance fallback, block/offset uncertainty and milestone review. These are AI recommendations pending approval, not implementation or new research findings. The human request and approval boundary are recorded separately in D013 in DECISIONS.md.

No diagnostic implementation, model execution/refit, calibration, benchmark, new data retrieval, feature/target calculation, reserved-period observation access or app/deployment change. Existing research and v1.0 artifacts remain intact. Documentation-only scope/link/preservation checks are reported with the plan review; implementation and empirical diagnostics must wait for explicit approval.


## 2026-12-06 — Approved D013 diagnostics complete; lead interpretation pending

Implemented separate read-only bias_diagnostics.py and bias_plots.py, with no estimator imports or calls. The existing v1.0 bundle is pinned by its manifest fingerprint and all 22 file hashes. Verified 254,520 grid rows, 111,428 common rows per policy across 482 stocks, all 7,712 evaluation-fit records' maturity/identity, all six saved headline score records and exact coefficient replay (maximum difference 0.0). No complete original training-history artifact was found; universal fit extrema are not saved. Exact ranges remain unavailable and no replacement data was acquired. Used the approved, separately labeled continuous training-standardized-distance diagnostic.

Produced stock/quarter/origin-context/outcome summaries, loss partitions, per-stock evidence, six inspected figures, paired 20/60-session calendar-block intervals with joint stocks/models/policies, all five non-overlapping-origin offsets and every leave-one-calendar-block-out result. Recorded unestimable subgroup replicates and missing represented-stock cells. Independent arithmetic rebuilt 2,970 metric records, maximum difference 4.44e-16, and reconciled all grouped loss partitions. Added saved-case distance checks without claiming new exact range verification. Fourteen shared tables/charts from initial/final runs were byte-identical. These are descriptive results for the lead to interpret, not causal conclusions or calibrated reliability criteria.

Ran 21 diagnostic tests successfully on Python 3.12.14 (final local run 19.17s). Tests include integrity/tampering, sample/fit/timing guards, tiny/zero targets, metric loss accounting, block pairing/missingness and prohibited training imports/network access. Synthetic fixtures are labeled; real checks replay saved arrays only. No original model suite or empirical training run was rerun locally. Diagnostic-only dependencies are recorded separately, without changing the dashboard's requirements. Documentation and v1.0 blob preservation checks are recorded in bias-D013/CHECKS.json; independent results are in VERIFICATION.json. Remote CI status is checked separately.

All work remains on research/d013-forecast-bias and draft PR #20, with no merge. Research/models remain v1.0 and presentation v1.1. No original forecast, score, mask, cleaning policy, app/configuration or frozen D001–D006 artifact was changed. No protected-period observation was accessed. No retraining, recalibration, alpha expansion, HAR or model-change proposal. No human D013 interpretation is recorded; request it after presenting the actual evidence.


## 2026-12-07 — D014 mathematical/evidence review and proposed plan only

Created research/d014-underprediction-plan at verified D013 head 46ef78c2c8646a7f328bb087ecee03ca2c496187. PR #20 remains draft/unmerged, so the new documentation-only PR targets research/d013-forecast-bias to keep its diff limited to D014. No D013 content or results were copied, regenerated or changed; mathematical discussion links to its existing evidence.

Inspected original fit/tuning definitions and eight aggregate tuning records, verifying tuning_scores.json and selected_settings.json against their existing v1.0 hashes. Confirmed that RMSPE/MAE/RMSE select alpha 100 in both families within the saved grid, while saved pooled tuning bias becomes more negative across the grid. This is an existing 2014 comparison, not a new experiment or causal explanation of 2015 bias. Read the pinned scikit-learn 1.7.2 Ridge source through the GitHub connector for the documented objective/intercept behavior. No Parquet observations or coefficient arrays were decoded; no D013 diagnostics were rerun.

Drafted a concise D014 plan plus derivations/evidence distinguishing log/geometric/mean targets, unpenalized intercept versus shrinkage, and loss-specific point targets. Proposed minimal isolated scale/alpha probes with explicit missing-history requirements and attribution limits. Neither original tuning row predictions/fits nor full training histories were found in a new filename inventory. No scale factor, alternative coefficient/prediction or new model was computed. Human direction is separately recorded in D014; methods remain unapproved AI recommendations. No protected-period access, data replacement, runtime/app change, refit, calibration or merge. Documentation/link/evidence checks are reported in the review PR.


## 2026-12-07 — D014 available-evidence audit; all controlled probes blocked

Implemented separate underprediction_audit.py/underprediction_plots.py and a standalone verifier. Verified the pinned 22-file v1.0 bundle, forecast source/design and D013 output ledger; reused D013 verification rather than rerunning its diagnostics. Inventory inspected attached-workspace filenames and small hash-ledger schemas only. No original tuning rows/full fits, training panels/matrices or cross-products were found/authenticated; observed ledgers are later diagnostic ledgers. H1/H2/H3 are explicitly blocked, executed false, zero alternative forecasts. No replacement data or 2015 calibration substitute was used.

Completed the approved algebraic audit of existing fit intercepts and standardized slope terms, original tuning selectors/sensitivity and training-size normalization, with three inspected charts. The exp(intercept) reference is an algebraic term only: no new benchmark/forecast metrics or causal percentage is assigned to it. Same headline/quarter/offset samples and original biases reconcile with D013. New term uncertainty reuses 1,000 joint-calendar draws at lengths 20/60 and reports all five origin offsets and empty-draw counts. No empirical probe comparison/uncertainty is fabricated.

Independent arithmetic verified 40 aggregate term records with maximum difference 0.0, eight original tuning rows, six selectors, input/output hashes and blocked statuses. Thirteen audit tests passed locally on Python 3.12.14 in 0.35s. A first export failed on NumPy int64 JSON serialization; fixed scalar conversion and added a regression test before accepting the successful checked run. Six common numeric/chart outputs were byte-identical between successful runs after adding offset summaries; inventory metadata can vary with workspace contents. No original or D013 model test suite was rerun locally.

Workflow reporting: milestones 1/2/3/5 complete (80%); milestone 4 blocked. Feasibility 3/3 assessed; empirical H1/H2/H3 completion 0/3 (0%). All available work is documented, without calling blocked experiments completed. Saved scientific artifacts, D013 evidence and the live app remain unchanged; no fit, factor, calibration, alpha-grid change, HAR, protected-period access, source download or merge. D014 stays on its own research branch/PR #21, stacked on unchanged D013 head 46ef78c. Human interpretation remains pending; no production model change is proposed.


## 2026-12-07 — Separate original-record search; reproduction/smearing blocked

Created research/d014-authenticated-smearing from D014 head 687de453e493eb0a4e024d5927602ea23ac19a05. Confirmed the historical /workspace/optiver-research workspace and recorded clean-D003-v1-final location are absent. Expanded the search to attached worktrees/prior artifact locations, shared/scratch/library areas and accessible /tmp. Located only synthetic pytest lookalikes for tuning_predictions.parquet/fits.parquet and published evaluation/diagnostic artifacts; no candidate matched the three required cleaned-input SHA-256 values. Existing diagnostic output ledgers are not original run ledgers. Known frozen D006 support-summary archives were not unpacked. Git service logs/credential internals and unrelated inaccessible runtime directories were not inspected.

Verified the preserved D003 manifest against D008's recorded input hash, D003 cleaning/target/evidence fingerprints, and D008 design/forecast/analysis code fingerprints (seven matches). Recorded source CSV hashes agree across metadata but no original CSV was authenticated. No Parquet/CSV row decoder was used. The hash-only search, expected signatures, actual candidates, absent original paths and blocked status are reproducible under research/smearing-D014. Nine local provenance-gate tests passed in 0.03s; test fixtures are not real research evidence.

No unchanged-pipeline rerun, six-score/row-level reproduction comparison, per-stock factor, corrected forecast, support/fallback distribution or metric/uncertainty change was computed. Those outputs remain not measured, not zero or assumed successes. No original forecast/policy/result, D013/D014 artifact or live app was changed. No reserved-period observation was decoded and no external data source was fetched. Documentation/source preservation checks and the separate draft PR report the bounded search; no empirical or causal conclusion and no model-change recommendation is inferred from the blockage.


## 2026-12-07 — Reconstruction feasibility proposal only

Created research/d014-reconstruction-protocol from PR #22 head f3b84d9b4e6344264649776c445db5834e736d05, leaving existing branches/PRs untouched. Inspected existing source contracts and documented versions only. Used a GitHub git-tree metadata request at the recorded Plotly commit to confirm the CSV path, 29,580,549-byte size and blob ID; no CSV/blob content was fetched and no raw-source SHA verification or download-access success is claimed.

Identified the central cutoff constraint: D003 reads the full source, detects duplicate OHLC globally, derives whole-panel universe/spans and computes forward targets. A strict discovery-only reconstruction cannot be assumed byte-identical to full original artifacts; a cutoff adapter/frozen discovery-mask contract would be separately versioned. Original environment metadata does not fully pin Parquet writer/transitive/numerical-platform details. Proposed validation keeps byte equality, strict numeric equality, tolerance-level agreement and limited 2015 output equivalence distinct; none implies recovered original history.

Prepared PROTOCOL.md and TECHNICAL_NOTES.md with explicit source-handling approval gates, missing-reference limits, unchanged cutoff/OOF requirements, per-stock/model/policy Duan factors, predeclared no-support fallback, paired metrics and conditional-versus-factor uncertainty. No data acquisition, decoder/reconstruction, pipeline run, fit, factor, new numeric finding or alteration to prior evidence. Human authorization remains separate in the decision log. The proposal stays in a separate draft PR with no merge; documentation/metadata/preservation checks are reported there.
