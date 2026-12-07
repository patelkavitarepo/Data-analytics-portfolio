# Technical feasibility notes — no execution

## Verified now

A metadata-only GitHub tree request confirmed the pinned file path, size and blob ID `2a1f02e3675ad8bb6f3a8e536e15f601cfe32fbf`. No blob/raw-file endpoint was fetched. This confirms a current metadata reference, not a successful dataset retrieval or raw SHA-256 verification. Future acquisition must pin the commit and reject any mismatch with the recorded raw digest; never use an unverified `master` replacement.

The earlier [PR #22 search](../smearing-D014/README.md) authenticated code/metadata but did not recover the cleaned input tables. This proposal does not change that result or the original provenance standard.

Pin the proposal's baseline to repository commit `f3b84d9b4e6344264649776c445db5834e736d05`. The [seven original fingerprint checks](../smearing-D014/search-results/fingerprints.json) identify the D003 manifest, cleaning/target/evidence files and D008 design/forecast/analysis files. Verify them again before any approved execution; hash the remaining imported code, ledger, extraction adapter and full environment separately. A newly computed fingerprint records provenance, not historical authentication where no original reference exists.

## Why unmodified full D003 is unsafe under the current cutoff

[quality.py](../../daily_study/quality.py) reads the whole CSV before filtering and marks both copies of repeated OHLC records with `duplicated(..., keep=False)` over the full stock panel. A later duplicate can therefore change an earlier mask. [clean.py](../../daily_study/clean.py) derives the universe and active spans from all source dates, creates the full calendar, applies all evidence events, and computes forward targets. Its evidence helper also rejects events outside the supplied panel. Calling it unchanged on a truncated source is not guaranteed to preserve policy behavior.

The [frozen cleaning ledger](../cleaning-D003/ledger.jsonl) may supply original discovery-date decisions without newly reading later prices. It must not be silently replaced by duplicate detection on the extract. Retain the original universe using authenticated published metadata and require authoritative pre-cutoff absence/span states. Frozen flags may themselves depend on later observations; reusing them preserves retrospective cleaning, not point-in-time validity. Do not inspect later financial rows to repair gaps. If required metadata cannot be recovered completely, exact discovery-input equivalence is not established.

The original full-file digests refer to a different date domain:

| Original artifact | Recorded SHA-256 |
| --- | --- |
| D003 manifest | `2fc35138f88880be93e2ef75df3493c3770715b5218b5c70ce2d83221670358a` |
| narrow.parquet | `4e08ad4915f8807e40a7fb778293065e976ae161a4421e6d47e5e7e23fde980a` |
| conservative.parquet | `9b27d4cf7d05ea95b5f209f5397207946267d07cba2ea596fddbce7208d503c9` |
| aligned_raw.parquet | `b66c58eebca3fdf1cae1c0ac6cbbe131376cc988ffc82a0f1d1461e7a1e3adde` |

Do not rebuild full-panel files, provisional targets extending into 2016 or full-period quality summaries to force these hashes. D008 uses discovery-filtered date/stock/log_return/price_reason_codes/return_reason_codes, recomputes its own targets and stops at 2015. A controlled adapter can target that explicit input contract, with separate provenance. Its manifest must truthfully describe truncated/reconstructed contents, not copy the original full-panel manifest as if it described new tables. Preserve unchanged D008-generated files alongside an external reconstruction manifest that explains their independent input provenance.

D008's input verifier checks `manifest.json`, both policy tables and `aligned_raw.parquet` against a local `artifact_hashes.json`. Any reconstruction therefore needs a separately named input directory and its own newly generated integrity ledger, including a discovery-only aligned-raw table. Never overwrite or reinterpret the original expected-hash ledger. Passing this new self-consistency check does not authenticate reconstructed inputs against the original references.

## Environment sufficiency

Documented D003 versions: Python 3.12.14, NumPy 2.5.4, pandas 2.3.3, exchange-calendars 4.13.2 with XNYS. D008 additionally records scikit-learn 1.7.2; repository requirements pin SciPy 1.16.3. These are necessary reproduction references, not proof that the complete historical environment is recoverable.

The D003 manifest does not pin PyArrow/Parquet-writer versions; the requirements allow a range. A later installed PyArrow version must not be asserted to be the original cleaning writer without provenance. Wheel availability, complete transitive versions, BLAS/LAPACK/platform behavior and byte-identical Parquet serialization remain unverified. No installation was attempted. A different serializer can change file hashes without changing logical cells; a different numerical environment can change fitted values. Neither discrepancy can be silently ignored under an exactness claim.

## Validation matrix and strict labels

1. **Recovered-original artifact:** raw bytes match the original digest. A newly generated file is reconstruction even if it happens to be byte-identical; record both origin and equality.
2. **Discovery-input numeric equivalence:** compare canonical stock/date-sorted rows, schema, null masks, finite values and reason bits over the declared 2013–2015 columns, against a trusted original projection. Its reference digest is currently unavailable. Original whole-file digests and aggregate counts do not supply this projection.
3. **Published output equivalence:** compare all 254,520 policy-grid rows, availability/NaN masks, original 482-stock cohort, 7,712 evaluation-fit and 13,984 tuning-fit records where documented, training cutoffs and support; then compare every published 2015 target/M0/M1/M2 value, feature/scaler/coefficient field available, and the original common-sample six metric records. Date/stock/policy key sets must match exactly; all original missingness remains explicit.
4. **Strict versus tolerance-level numeric agreement:** strict finite-value equality uses no tolerance, with NaN masks compared separately. Any nonzero forecast discrepancy prevents a strict-exact output claim. If a separately approved tolerance-level test is used, predeclare it (the earlier replay check used rtol=1e-11, atol=1e-13); never describe a tolerance pass as exact. Headline JSON scores are checked at their recorded serialization precision, not taken as proof of unknown unrounded scores or identical row forecasts.
5. **No inference beyond the checked domain:** even exact 2015 predictions plus matching moments/counts need not uniquely identify the full original training matrix. If a trusted 2013–2015 reference is absent, call that input claim unverified. Do not tune cleaning, dependencies, calibration or hyperparameters to erase evaluation discrepancies.

## Calibration/output contract after all applicable gates pass

Register separate `reconstruction_manifest`, `input_comparison`, `output_comparison`, `OOF_records_manifest`, `smearing_factors`, `factor_support`, `paired_metrics`, `uncertainty` and `preservation_checks` outputs. Each has code/input hashes, declared date domain and immutable run ID. No original path is overwritten.

OOF keys are stock/policy/model/alpha/fold/origin/target-end; record training-label maximum and validation start. Require `train_target_end < fold_start <= calibration_origin` and `calibration_target_end < first_2015_origin`. Use the original positive-target common tuning cohort and alpha-100 records, counting any zero/invalid cases rather than silently changing the cohort. Calibration record count is not an independent sample count.

Factor keys are stock/model/policy. Preserve counts, distinct dates and calendar-block coverage, factor values and an explicit fallback flag. An estimated factor numerically equal to one is not automatically a fallback. The no-support fallback is one; no pooling across stocks, future borrowing, metric-selected support cutoff or factor cap is introduced. Very small nonempty calibration samples remain disclosed as unstable, not promoted to reliable calibration. Overflow/nonfinite data aborts rather than creating a favorable subset. No factor or calibration-support distribution has been estimated for this proposal.

The factor estimates a training-period average multiplicative residual for that stock/model/policy. Transporting it to 2015 assumes relevant residual behavior persists; it does not establish the conditional mean, guarantee any metric improves, or identify log transformation as the cause of observed bias.

Primary paired metric intervals condition on the one frozen pre-2015 factor table. Training-period block resampling separately describes factor uncertainty, with fallback/missing counts in each draw; it does not supply independent market episodes or complete model uncertainty. A joint two-stage or nested-fitting uncertainty claim would require its own registered procedure. New scores, whatever their direction, remain evidence for the lead to interpret rather than proof of mechanism or production readiness.
