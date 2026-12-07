# D014 follow-up — exact reproduction and per-stock Duan smearing

**Experiment blocked by missing authentic training inputs.** Search and fingerprint checks are complete; no forecasting-pipeline reproduction or smearing experiment has run. This is a separate follow-up to [D014](../underprediction-D014/README.md), not a replacement for its evidence.

## What was searched

- The recorded original workspace `/workspace/optiver-research`, including its `work/` and `artifacts/` locations and the recorded `artifacts/clean-D003-v1-final` run. **Those locations are absent** from this attached environment.
- All currently attached repository worktrees and their prior `work/`/`artifacts/` outputs, `/workspace/shared/downloads`, scratch/library locations and accessible `/tmp` research/test directories.
- Candidate Parquet files by **content hash**, including renamed files, rather than trusting their filenames. Small hash-ledger schemas were inspected; no Parquet/CSV rows were decoded.

The recorded snapshot contains **47 candidate files**, including **nine pytest-fixture candidates**, and **zero matches** to the original cleaned-input fingerprints. Temporary files named `tuning_predictions.parquet` and `fits.parquet` are tiny synthetic test fixtures and were rejected. Diagnostic `output_hashes.json` files do not substitute for the original forecast-run ledger. The only non-test archives located were copies of the existing frozen D006 `stock_support.csv.gz` summary; they were not unpacked or treated as training histories.

Git/credential/dependency internals, symlink traversal, Git service logs and unrelated inaccessible runtime directories were excluded. Search scope is the attached accessible storage, not all possible external backups. The result does not establish that original files no longer exist elsewhere. [Search evidence](search-results/search.json) · [Recorded original locations](search-results/recorded_locations.json).

## What authenticates — and what does not

| Evidence | Verified status |
| --- | --- |
| Preserved D003 cleaning manifest | Exact match to the input-manifest hash recorded by D008 |
| D003 cleaning code, target code and evidence file | Match the preserved D003 manifest's fingerprints |
| D008 design, forecasting code and analysis code | Match the published run manifest's fingerprints |
| Original source CSV | Its recorded SHA-256 agrees across manifests; the original CSV itself was not located or verified here |
| Original cleaned `narrow.parquet` | **Not located by expected content hash** |
| Original cleaned `conservative.parquet` | **Not located by expected content hash** |
| Original `aligned_raw.parquet` | **Not located by expected content hash** |
| Original D003 artifact ledger / D008 full run ledger | No authenticated original ledger located |
| Original row-level tuning predictions and full training fits | No authenticated files located |

[Seven verified code/metadata fingerprints](search-results/fingerprints.json) · [Required input hashes](search-results/expected_inputs.json).

Matching metadata and source code cannot replace the missing training tables. With authentic cleaned inputs, an unchanged pipeline rerun could regenerate tuning records, subject to matching the six original scores **and row-level 2015 forecasts**. Their present absence blocks that route. We did not rebuild the cleaned tables from another download or reconstruct training history from the evaluation bundle.

## Experiment status — not measured

The unchanged pipeline requires the original cleaned artifacts, including its input-ledger verification. It was **not rerun**. Consequently:

- Six-score reproduction comparison: **not performed**.
- Row-level reproduction comparison: **not performed**.
- Per-stock smearing factors and calibration-support distributions: **not calculated**.
- Fallback usage: **not measured**, rather than reported as zero.
- Corrected forecasts, bias/MAE/RMSE/RMSPE changes and uncertainty: **not measured**.

The proposed per-stock factor would use only authenticated, matured pre-2015 out-of-fold records. No factor was inferred from 2015 residuals, aggregate tuning scores, an intercept or an assumed residual distribution. Neither an RMSE improvement nor an RMSPE deterioration is presumed. Earlier saved-coefficient replay in D013 is not a rerun of the training pipeline and is not relabeled an exact reproduction. [Machine-readable blocked status](search-results/status.json).

## Checks and reproduction of the search

**Nine provenance-gate tests passed** locally on Python 3.12.14. Synthetic fixtures test wrong-byte lookalikes, partial inputs, untrusted ledgers, fixture rejection, symlink handling, protected output paths and absence of data decoders/training/network calls. They are not calibration records or substitute experiments. [Checks](CHECKS.json).

From the repository root, using a new output directory:

```bash
python optiver-realized-volatility/research/smearing-D014/locate_originals.py --output optiver-realized-volatility/artifacts/smearing-record-search
```

The search uses only the standard library. Paths/counts can change as workspace files and test fixtures change; recorded hashes and classifications identify this snapshot. Output paths must be fresh and inside the new follow-up area or ignored artifacts. To run tests in the existing project test environment:

```bash
cd optiver-realized-volatility
python -m pytest -q tests/test_smearing_record_search.py
```

All v1.0 forecasts, models, cleaning policies, results, D013/D014 evidence, production README/runtime files and the live app remain unchanged. No reserved 2016–2018 observations were decoded, no replacement data was downloaded, no model was refitted/recalibrated and no PR was merged. Human scientific interpretation remains pending; this report establishes an access/provenance limitation, not a financial result or rejection of the hypothesis.
