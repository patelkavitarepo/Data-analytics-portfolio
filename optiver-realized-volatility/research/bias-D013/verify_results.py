"""Independent arithmetic audit; reads only fixed 2015 bundle and D013 summaries."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BUNDLE = HERE.parent / "forecast-D008/results"


def verify(results=HERE / "results"):
    results = Path(results)
    assert hashlib.sha256((BUNDLE / "bundle_hashes.json").read_bytes()).hexdigest() == \
        "40aee76a9fdd5a159e891d87903d25da0a495ae966864049f37db85f60f2893c"
    for root, manifest in [(BUNDLE, "bundle_hashes.json"), (results, "output_hashes.json")]:
        for name, expected in json.loads((root / manifest).read_text()).items():
            assert Path(name).name == name
            assert hashlib.sha256((root / name).read_bytes()).hexdigest() == expected, name
    pred = pd.read_parquet(BUNDLE / "predictions.parquet", use_threads=False, pre_buffer=False)
    assert pred.date.min() >= pd.Timestamp("2015-01-01")
    assert pred.date.max() <= pd.Timestamp("2015-12-31")
    assert pred.target_end.dropna().max() <= pd.Timestamp("2015-12-31")
    metrics = json.loads((results / "metrics.json").read_text())
    stock_summaries = json.loads((results / "stocks.json").read_text())
    cuts = json.loads((BUNDLE / "selected_settings.json").read_text())["target_band_cuts_from_2014"]
    policy_frames = {p: pred[pred.headline & pred.policy.eq(p)] for p in ["narrow", "conservative"]}
    stock_frames = {(p, stock): f for p, frame in policy_frames.items()
                    for stock, f in frame.groupby("stock")}
    checked = 0
    maximum = 0.
    for row in metrics + stock_summaries:
        f = policy_frames[row["policy"]]
        if row["scope"] == "quarter":
            f = f[f.quarter.eq(row["group"])]
        elif row["scope"] == "context":
            f = f[f.origin_market_decline.eq(row["group"] == "origin_broad_decline")]
        elif row["scope"] == "stock":
            f = stock_frames[(row["policy"], row["group"])]
        elif row["scope"] == "outcome":
            bins = [-np.inf, *sorted(cuts.values()), np.inf]
            labels = ["<=2014q10", "q10-q25", "q25-q50", "q50-q75", "q75-q90", ">2014q90"]
            f = f[pd.cut(f.actual, bins, labels=labels).eq(row["group"])]
        e = f[row["model"]].to_numpy() - f.actual.to_numpy()
        y = f.actual.to_numpy()
        expected = dict(bias=np.mean(e), mae=np.mean(np.abs(e)), rmse=np.sqrt(np.mean(e**2)),
                        rmspe=np.sqrt(np.mean((e[y > 0] / y[y > 0])**2)))
        assert row["n"] == len(f)
        for metric, value in expected.items():
            maximum = max(maximum, abs(value-row[metric]))
            np.testing.assert_allclose(value, row[metric], rtol=1e-12, atol=1e-14)
        checked += 1
    # Independent partition check: squared losses add before their square root.
    for policy in ["narrow", "conservative"]:
        for model in ["M0", "M1", "M2"]:
            total = next(r for r in metrics if r["scope"] == "headline" and r["policy"] == policy and r["model"] == model)
            for scope in ["quarter", "context", "outcome"]:
                rows = [r for r in metrics if r["scope"] == scope and r["policy"] == policy and r["model"] == model]
                for key, value in [("bias_contribution", total["bias"]), ("mae_contribution", total["mae"]),
                                   ("mse_contribution", total["rmse"]**2), ("mspe_contribution", total["rmspe"]**2)]:
                    np.testing.assert_allclose(sum(r[key] for r in rows), value, rtol=1e-12, atol=1e-14)
    fits = pd.read_parquet(BUNDLE / "evaluation_fits.parquet", use_threads=False, pre_buffer=False).set_index("fit_id")
    cases = []
    for stock, date, model in [("PWR", "2015-10-09", "M2"), ("KMI", "2015-12-04", "M1"),
                               ("MDLZ", "2015-06-19", "M2")]:
        row = policy_frames["conservative"].loc[lambda f: f.stock.eq(stock) & f.date.eq(date)].iloc[0]
        fit = fits.loc[row["fit_" + model]]
        cols = json.loads(fit.features)
        z = np.abs((row[cols].to_numpy(float) - np.array(json.loads(fit.means))) /
                   np.array(json.loads(fit.scales)))
        cases.append(dict(stock=stock, origin=date, model=model, forecast=float(row[model]),
                          actual=float(row.actual), signed_error=float(row[model]-row.actual),
                          own7_distance=float(z[:7].max()), all_input_distance=float(z.max()),
                          training_rows=int(fit.train_rows), exact_range_breach_reverified=False))
    return dict(independently_rebuilt_metric_records=checked, maximum_metric_difference=maximum,
                all_group_loss_partitions_reconcile=True, input_and_output_hashes_verified=True,
                existing_D008_case_distance_checks=cases, verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                models_refitted=False, protected_period_loaded=False)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=HERE / "results")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    evidence = verify(args.results)
    if args.output:
        if args.output.exists() or args.output.resolve().is_relative_to(BUNDLE.resolve()):
            raise ValueError("Fresh verification path outside v1.0 required")
        args.output.write_text(json.dumps(evidence, indent=2) + "\n")
    print(json.dumps(evidence, indent=2))
