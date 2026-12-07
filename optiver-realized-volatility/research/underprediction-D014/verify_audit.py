"""Independent checks of saved-record identities; no controlled probe execution."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
BUNDLE = HERE.parent / "forecast-D008/results"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(results):
    results = Path(results)
    assert sha(BUNDLE/"bundle_hashes.json") == "40aee76a9fdd5a159e891d87903d25da0a495ae966864049f37db85f60f2893c"
    for name, expected in json.loads((results/"provenance.json").read_text()).items():
        assert (PROJECT/name).resolve().is_relative_to(PROJECT.resolve())
        assert sha(PROJECT/name) == expected, name
    for name, expected in json.loads((results/"output_hashes.json").read_text()).items():
        assert Path(name).name == name
        assert sha(results/name) == expected, name
    pred = pd.read_parquet(BUNDLE/"predictions.parquet",
                          columns=["date", "target_end", "policy", "quarter", "headline", "actual",
                                   "M1", "M2", "fit_M1", "fit_M2"], use_threads=False, pre_buffer=False)
    assert pred.date.min() >= pd.Timestamp("2015-01-01")
    assert pred.date.max() <= pd.Timestamp("2015-12-31")
    assert pred.target_end.dropna().max() <= pd.Timestamp("2015-12-31")
    fits = pd.read_parquet(BUNDLE/"evaluation_fits.parquet", use_threads=False, pre_buffer=False).set_index("fit_id")
    summaries = json.loads((results/"saved_fit_terms.json").read_text())
    calendar = pd.Index(sorted(pred.date.unique()))
    maximum = 0.
    for row in summaries:
        b = pred[pred.headline & pred.policy.eq(row["policy"])]
        if row["scope"] == "quarter":
            b = b[b.quarter.eq(row["group"])]
        elif row["scope"] == "origin_offset":
            b = b.loc[calendar.get_indexer(b.date) % 5 == int(row["group"])]
        assert len(b) == row["n"]
        intercepts = b["fit_"+row["model"]].map(fits.intercept).to_numpy()
        reference = np.exp(intercepts)
        p, y = b[row["model"]].to_numpy(), b.actual.to_numpy()
        expected = dict(mean_saved_intercept_log=intercepts.mean(), mean_intercept_reference=reference.mean(),
                        mean_saved_forecast=p.mean(), mean_actual=y.mean(),
                        reference_gap=(reference-y).mean(), slope_lift=(p-reference).mean(),
                        existing_bias=(p-y).mean(), mean_log_slope_term=(np.log(p)-intercepts).mean())
        for name, value in expected.items():
            maximum = max(maximum, abs(value-row[name]))
            np.testing.assert_allclose(value, row[name], rtol=1e-12, atol=1e-14)
        np.testing.assert_allclose(sum(row["feature_log_terms"].values()), row["mean_log_slope_term"], rtol=1e-12, atol=1e-14)
    original = json.loads((BUNDLE/"tuning_scores.json").read_text())
    tuning = json.loads((results/"tuning_audit.json").read_text())
    assert tuning["original_rows"] == original
    for selection in tuning["selectors"]:
        group = [r for r in original if r["model"] == selection["model"]]
        assert min(group, key=lambda r:r[selection["metric"]])["alpha"] == selection["selected_alpha"]
    statuses = json.loads((results/"probe_status.json").read_text())
    assert len(statuses) == 3
    assert all(r["status"] == "blocked" and not r["executed"] and r["alternative_forecasts"] == 0 for r in statuses)
    return dict(saved_fit_summary_records_independently_verified=len(summaries), maximum_scalar_difference=maximum,
                original_tuning_rows_verified=len(original), selector_results_verified=6,
                original_input_and_output_hashes_verified=True, empirical_probes_completed=0,
                authenticated_new_training_histories=0, training_or_calibration_performed=False,
                protected_period_loaded=False, causal_fraction_estimated=False, verifier_sha256=sha(Path(__file__)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=HERE/"results")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    value = verify(args.results)
    if args.output:
        if args.output.exists() or not args.output.resolve().is_relative_to(HERE) and \
                not args.output.resolve().is_relative_to(PROJECT/"artifacts"):
            raise ValueError("Fresh D014 verification output required")
        args.output.write_text(json.dumps(value, indent=2)+"\n")
    print(json.dumps(value, indent=2))
