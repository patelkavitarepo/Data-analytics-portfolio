"""D014 saved-record audit. No fitting, factors, alternate forecasts or network."""
import argparse
import hashlib
import json
import os
import platform
from pathlib import Path

import numpy as np
import pandas as pd

from daily_study.bias_diagnostics import block_weights, interval

PROJECT = Path(__file__).resolve().parents[1]
BUNDLE = PROJECT / "research/forecast-D008/results"
D013 = PROJECT / "research/bias-D013"
D014 = PROJECT / "research/underprediction-D014"
ANCHOR = "40aee76a9fdd5a159e891d87903d25da0a495ae966864049f37db85f60f2893c"
MODELS = ("M1", "M2")
POLICIES = ("narrow", "conservative")
ORIGINAL_NAMES = {
    "tuning_predictions.parquet", "tuning_fits.parquet", "fits.parquet",
    "narrow_discovery_returns.parquet", "conservative_discovery_returns.parquet",
    "narrow.parquet", "conservative.parquet", "training_features.parquet",
    "training_targets.parquet", "training_cross_products.npz",
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, obj):
    def scalar(value):
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(f"Unsupported evidence type: {type(value).__name__}")
    Path(path).write_text(json.dumps(obj, indent=2, allow_nan=False, default=scalar) + "\n")


def verify_inputs():
    if digest(BUNDLE / "bundle_hashes.json") != ANCHOR:
        raise ValueError("Unrecognized v1.0 manifest")
    files = {}
    for root, ledger in [(BUNDLE, "bundle_hashes.json"), (D013 / "results", "output_hashes.json")]:
        files[str(root.relative_to(PROJECT) / ledger)] = digest(root / ledger)
        for name, expected in json.loads((root / ledger).read_text()).items():
            if Path(name).name != name or (root / name).resolve().parent != root.resolve():
                raise ValueError("Unsafe manifest path")
            if digest(root / name) != expected:
                raise ValueError("Input mutation: " + name)
            files[str((root / name).relative_to(PROJECT))] = expected
    manifest = json.loads((BUNDLE / "manifest.json").read_text())
    for relative, expected in [
        ("research/forecast-D008/design.json", manifest["design_sha256"]),
        ("daily_study/forecast.py", manifest["code_sha256"]),
        ("daily_study/bias_diagnostics.py", json.loads((D013 / "results/manifest.json").read_text())["code_sha256"]),
    ]:
        if digest(PROJECT / relative) != expected:
            raise ValueError("Source/design changed: " + relative)
        files[relative] = expected
    for path in [D013 / "VERIFICATION.json", D013 / "CHECKS.json"]:
        files[str(path.relative_to(PROJECT))] = digest(path)
    if manifest["discovery_end"] != "2015-12-31" or manifest["protected_period_observations_loaded"]:
        raise ValueError("Unexpected discovery boundary")
    return files


def inventory_files(root):
    """Paths/ledger schema only; never open potential training or archive bodies."""
    root = Path(root).resolve()
    candidates, ledgers, archives = [], [], []
    for parent, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in {".git", "node_modules", "__pycache__", "site-packages"}
                         and "venv" not in d.lower())
        for name in sorted(names):
            path = Path(parent) / name
            relative = str(path.relative_to(root))
            if name in ORIGINAL_NAMES:
                candidates.append(dict(path=relative, name=name, authenticated=False))
            elif name == "output_hashes.json":
                keys = []
                # Hash ledgers are metadata. Do not follow symlinks or open data.
                if not path.is_symlink() and path.stat().st_size < 1_000_000:
                    try:
                        value = json.loads(path.read_text())
                        if isinstance(value, dict):
                            keys = sorted(value.keys())
                    except (OSError, ValueError):
                        pass
                ledgers.append(dict(path=relative, lists_original_tuning_predictions="tuning_predictions.parquet" in keys,
                                    lists_original_fits="fits.parquet" in keys, authenticated_original_run=False))
            elif path.suffix in {".zip", ".7z", ".npz"}:
                archives.append(dict(path=relative, inspected=False, authenticated=False))
    return dict(scope="attached workspace filenames and small hash-ledger schemas; no external storage",
                skipped="Git internals, dependency environments, node_modules, symlink traversal",
                candidate_original_records=candidates, observed_output_ledgers=ledgers,
                uninspected_archives=archives, training_or_archive_bodies_opened=False)


def probe_dispositions(inventory):
    """Discovery by filename can never authorize a controlled empirical probe."""
    common = dict(status="blocked", executed=False, alternative_forecasts=0,
                  reason="Required original records cannot be authenticated in this audit",
                  may_substitute_2015_calibration=False, may_download_replacement_data=False)
    return [
        dict(probe="H1", required=["original pre-2015 row-level alpha-100 OOF predictions/targets",
                                  "original output-hash ledger, dates, maturity and sample provenance"], **common),
        dict(probe="H2", required=["exact original Q1 training matrices or sufficient cross-products",
                                  "row identities/maturity, scalers, source/design/run provenance"], **common),
        dict(probe="H3", required=["same original pre-2015 OOF records and ledger as H1"], **common),
    ]


def audit_tuning(rows):
    required = {"model", "alpha", "n", "rmspe", "mae", "rmse", "bias"}
    if len(rows) != 8 or any(not required <= r.keys() for r in rows):
        raise ValueError("Unexpected original tuning table")
    selectors, changes = [], []
    for model in MODELS:
        part = sorted([r for r in rows if r["model"] == model], key=lambda r: r["alpha"])
        if [r["alpha"] for r in part] != [.1, 1., 10., 100.] or len({r["n"] for r in part}) != 1:
            raise ValueError("Changed grid/sample counts")
        for metric in ("rmspe", "mae", "rmse"):
            selected = min(part, key=lambda r: (r[metric], -r["alpha"]))
            selectors.append(dict(model=model, metric=metric, selected_alpha=selected["alpha"],
                                  scope="original pooled 2014 tuning; descriptive selector audit"))
        changes.append(dict(model=model, alpha_low=.1, alpha_high=100.,
                            bias_difference_high_minus_low=part[-1]["bias"] - part[0]["bias"],
                            rmspe_difference_high_minus_low=part[-1]["rmspe"] - part[0]["rmspe"],
                            per_fold_or_stock_uncertainty="unavailable from aggregate table",
                            causal_fraction_of_2015_bias=None))
    return dict(original_rows=rows, selectors=selectors, endpoint_changes=changes,
                row_level_tuning_data_available=False, no_grid_expansion=True)


def validate_records(pred, fits):
    if pred.duplicated(["date", "stock", "policy"]).any() or fits.fit_id.duplicated().any():
        raise ValueError("Duplicate identities")
    if (pred.date < "2015-01-01").any() or (pred.date > "2015-12-31").any() or (pred.target_end.dropna() > "2015-12-31").any():
        raise ValueError("Protected dates")
    if pred.date.isna().any():
        raise ValueError("Missing origin")
    for col in ("train_origin_min", "train_origin_max", "train_target_end_max", "validation_start"):
        fits[col] = pd.to_datetime(fits[col])
        if fits[col].isna().any() or (fits[col] < "2013-01-01").any() or (fits[col] > "2015-12-31").any():
            raise ValueError("Protected training dates")
    if (fits.train_target_end_max >= fits.validation_start).any() or (fits.train_origin_max >= fits.validation_start).any():
        raise ValueError("Immature training record")
    if not fits.alpha.eq(100).all() or not fits.stage.eq("evaluation").all():
        raise ValueError("Changed original evaluation fits")
    head = pred[pred.headline]
    if len(head) != 222856 or head.stock.nunique() != 482 or not np.isfinite(head[["actual", *MODELS]]).to_numpy().all():
        raise ValueError("Changed headline sample")
    if (head.actual <= 0).any() or (head[list(MODELS)] <= 0).any().any():
        raise ValueError("Log audit requires the unchanged positive v1.0 headline sample")
    a, b = [head[head.policy == p].sort_values(["date", "stock"]).reset_index(drop=True) for p in POLICIES]
    if not a[["date", "stock"]].equals(b[["date", "stock"]]):
        raise ValueError("Policy sample mismatch")
    np.testing.assert_allclose(a.actual, b.actual, rtol=0, atol=1e-14)


def latent_terms(block, fit):
    columns = json.loads(fit.features)
    means, scales, beta = [np.array(json.loads(fit[k]), float) for k in ("means", "scales", "coefficients")]
    if not (len(columns) == len(means) == len(scales) == len(beta)) or (scales <= 0).any():
        raise ValueError("Invalid coefficient schema")
    x = block[columns].to_numpy(float)
    if not np.isfinite(x).all() or not all(np.isfinite(a).all() for a in [means, scales, beta]):
        raise ValueError("Invalid feature/scaler values")
    return columns, (x-means)/scales * beta


def audit_saved_fits(pred, fits):
    validate_records(pred, fits)
    reference_d013 = json.loads((D013 / "results/metrics.json").read_text())
    reference_d013 += [dict(scope="origin_offset", group=str(r["offset"]), **r)
                       for r in json.loads((D013 / "results/nonoverlap.json").read_text())]
    tables, uncertainty, profiles = [], [], []
    calendar = pd.Index(sorted(pred.date.unique()))
    fit_lookup = fits.set_index("fit_id")
    for policy in POLICIES:
        for model in MODELS:
            f = pred[pred.headline & pred.policy.eq(policy)].copy()
            f["saved_intercept"] = np.nan
            f["intercept_reference"] = np.nan
            feature_terms = {}
            for fit_id, b in f.groupby("fit_" + model, sort=True):
                fit = fit_lookup.loc[fit_id]
                if fit.policy != policy or fit.model != model or not b.stock.eq(fit.stock).all():
                    raise ValueError("Wrong fit identity")
                if (b.date < fit.validation_start).any() or not b.date.dt.to_period("Q").eq(fit.validation_start.to_period("Q")).all():
                    raise ValueError("Wrong quarterly fit")
                columns, terms = latent_terms(b, fit)
                eta = fit.intercept + terms.sum(axis=1)
                np.testing.assert_allclose(eta, np.log(b[model]), rtol=1e-11, atol=1e-12)
                f.loc[b.index, "saved_intercept"] = fit.intercept
                f.loc[b.index, "intercept_reference"] = np.exp(fit.intercept)
                for j, col in enumerate(columns):
                    if col not in feature_terms:
                        feature_terms[col] = pd.Series(np.nan, index=f.index)
                    feature_terms[col].loc[b.index] = terms[:, j]
            f["log_slope_term"] = np.log(f[model]) - f.saved_intercept
            f["reference_gap"] = f.intercept_reference-f.actual
            f["slope_lift"] = f[model]-f.intercept_reference
            f["existing_error"] = f[model]-f.actual
            np.testing.assert_allclose(f.reference_gap+f.slope_lift, f.existing_error, rtol=1e-12, atol=1e-14)
            origin_position = calendar.get_indexer(f.date)
            groups = ([("headline", "all", f)] +
                      [("quarter", str(q), b) for q, b in f.groupby("quarter")] +
                      [("origin_offset", str(offset), f.loc[origin_position % 5 == offset]) for offset in range(5)])
            for scope, group, b in groups:
                original = next(r for r in reference_d013 if r["policy"] == policy and r["model"] == model and
                                r["scope"] == scope and r["group"] == group)
                if len(b) != original["n"] or not np.isclose(b.existing_error.mean(), original["bias"], atol=1e-14):
                    raise ValueError("D013 sample/bias changed")
                row = dict(policy=policy, model=model, scope=scope, group=group, n=len(b), stocks=b.stock.nunique(),
                           fits=b["fit_"+model].nunique(), dates=b.date.nunique(),
                           mean_saved_intercept_log=float(b.saved_intercept.mean()),
                           mean_log_slope_term=float(b.log_slope_term.mean()),
                           positive_log_slope_fraction=float((b.log_slope_term > 0).mean()),
                           mean_saved_forecast=float(b[model].mean()), mean_actual=float(b.actual.mean()),
                           mean_intercept_reference=float(b.intercept_reference.mean()),
                           reference_gap=float(b.reference_gap.mean()), slope_lift=float(b.slope_lift.mean()),
                           existing_bias=float(b.existing_error.mean()),
                           feature_log_terms={c: float(v.loc[b.index].mean()) for c, v in feature_terms.items()},
                           intercept_reference_is_new_forecast=False, causal_feature_effects=False)
                tables.append(row)
                if scope == "origin_offset":
                    # All offsets retained as sensitivities; no favorable-offset selection.
                    continue
                daily = b.groupby("date")[["reference_gap", "slope_lift", "existing_error"]].sum().reindex(calendar, fill_value=0)
                counts = b.groupby("date").size().reindex(calendar, fill_value=0).to_numpy()
                for length in (20, 60):
                    w, nblocks = block_weights(len(calendar), length)
                    denominator = w @ counts
                    sums = w @ daily.to_numpy()
                    with np.errstate(invalid="ignore", divide="ignore"):
                        means = sums/denominator[:, None]
                    for j, metric in enumerate(daily.columns):
                        uncertainty.append(dict(policy=policy, model=model, scope=scope, group=group,
                                                metric=metric, block_length=length, calendar_blocks=nblocks,
                                                **interval(means[:, j])))
            part = fits[fits.policy.eq(policy) & fits.model.eq(model)]
            n = part.train_rows.to_numpy(float)
            profiles.append(dict(policy=policy, model=model, fit_records=len(part),
                                 train_rows_min=int(n.min()), train_rows_median=float(np.median(n)), train_rows_max=int(n.max()),
                                 alpha=100, alpha_over_n_min=float((100/n).min()),
                                 alpha_over_n_median=float(np.median(100/n)), alpha_over_n_max=float((100/n).max()),
                                 alpha_alternative_fit_performed=False))
    return tables, uncertainty, profiles


def run(output, inventory_root=None):
    output = Path(output).resolve()
    if output.exists():
        raise ValueError("Fresh D014 output directory required")
    if not (output.is_relative_to(D014) or output.is_relative_to(PROJECT / "artifacts")):
        raise ValueError("Output must be new D014 evidence or ignored artifacts")
    inputs = verify_inputs()
    inventory = inventory_files(inventory_root or PROJECT.parent.parent)
    probes = probe_dispositions(inventory)
    rows = json.loads((BUNDLE / "tuning_scores.json").read_text())
    tuning = audit_tuning(rows)
    pred = pd.read_parquet(BUNDLE / "predictions.parquet", use_threads=False, pre_buffer=False)
    fits = pd.read_parquet(BUNDLE / "evaluation_fits.parquet", use_threads=False, pre_buffer=False)
    saved, uncertainty, profiles = audit_saved_fits(pred, fits)
    output.mkdir(parents=True)
    for name, value in [("provenance", inputs), ("inventory", inventory), ("probe_status", probes),
                        ("tuning_audit", tuning), ("saved_fit_terms", saved),
                        ("term_uncertainty", uncertainty), ("training_profile", profiles)]:
        write_json(output / (name+".json"), value)
    from daily_study.underprediction_plots import plot_audit
    plot_audit(saved, rows, output)
    if inputs != verify_inputs():
        raise ValueError("Original inputs changed")
    manifest = dict(stage="D014 available-evidence audit; controlled empirical probes blocked",
                    code_sha256=digest(__file__), plot_code_sha256=digest(Path(__file__).with_name("underprediction_plots.py")),
                    python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                    bundle_fingerprint=ANCHOR, D013_verification_reused=True,
                    training_or_calibration_performed=False, alternative_predictions_created=0,
                    empirical_probes_completed=0, empirical_probes_planned=3,
                    block_replicates=1000, block_lengths=[20, 60], seed=8009,
                    protected_period_loaded=False, original_inputs_unchanged=True)
    write_json(output / "manifest.json", manifest)
    write_json(output / "output_hashes.json", {p.name: digest(p) for p in sorted(output.iterdir())})
    return manifest


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    print(json.dumps(run(args.output), indent=2))
