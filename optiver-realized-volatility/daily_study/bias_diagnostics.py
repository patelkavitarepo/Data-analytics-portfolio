"""D013: read-only diagnostics of pinned v1.0 forecasts. No estimator imports."""
import argparse
import hashlib
import json
import platform
from pathlib import Path

import numpy as np
import pandas as pd


BUNDLE_HASH = "40aee76a9fdd5a159e891d87903d25da0a495ae966864049f37db85f60f2893c"
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BUNDLE = ROOT / "research/forecast-D008/results"
MODELS = ("M0", "M1", "M2")
POLICIES = ("narrow", "conservative")
OWN = ("rv5", "rv20", "rv60", "return1", "return5", "return20", "downside_share20")
MARKET = ("market_return", "market_abs_return", "market_down_breadth", "market_rv20")
SEED = 8009


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    def clean(x):
        if isinstance(x, dict):
            return {str(k): clean(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return [clean(v) for v in x]
        if isinstance(x, (np.integer,)):
            return int(x)
        if isinstance(x, (np.floating, float)):
            return float(x) if np.isfinite(x) else None
        if isinstance(x, np.bool_):
            return bool(x)
        return x
    Path(path).write_text(json.dumps(clean(value), indent=2, allow_nan=False) + "\n")


def verify_hashes(root):
    root = Path(root).resolve()
    if sha(root / "bundle_hashes.json") != BUNDLE_HASH:
        raise ValueError("Unrecognized v1.0 bundle manifest")
    hashes = json.loads((root / "bundle_hashes.json").read_text())
    for name, expected in hashes.items():
        path = root / name
        if Path(name).name != name or path.resolve().parent != root:
            raise ValueError("Unsafe bundle path")
        if sha(path) != expected:
            raise ValueError(f"Artifact integrity mismatch: {name}")
    return hashes


def validate_frames(pred, fits):
    """Fail before analysis on date, eligibility, fit identity or feature errors."""
    if pred.duplicated(["date", "stock", "policy"]).any() or fits.fit_id.duplicated().any():
        raise ValueError("Duplicate prediction or fit keys")
    if set(pred.policy) != set(POLICIES) or set(fits.model) != {"M1", "M2"}:
        raise ValueError("Unexpected model/policy identity")
    for col in ("date", "target_end"):
        values = pd.to_datetime(pred[col])
        if ((values < "2015-01-01") | (values > "2015-12-31")).any():
            raise ValueError("Protected or unexpected prediction dates")
    if pred.date.isna().any() or (pred.target_end.dropna() <= pred.loc[pred.target_end.notna(), "date"]).any():
        raise ValueError("Invalid target timing")
    for col in ("train_origin_min", "train_origin_max", "train_target_end_max", "validation_start"):
        fits[col] = pd.to_datetime(fits[col])
        if fits[col].isna().any() or (fits[col] < "2013-01-01").any() or (fits[col] > "2015-12-31").any():
            raise ValueError("Protected or invalid training record dates")
    if (fits.train_target_end_max >= fits.validation_start).any() or (fits.train_origin_max >= fits.validation_start).any():
        raise ValueError("Training label/origin not mature")
    if not fits.stage.eq("evaluation").all() or not fits.alpha.eq(100).all() or (fits.train_rows < 126).any():
        raise ValueError("Changed v1.0 evaluation fit contract")
    # Validate every model forecast, including wider non-headline availability.
    replay_max = 0.
    indexed = fits.set_index("fit_id")
    distances = {}
    for model in ("M1", "M2"):
        all_distance = pd.Series(np.nan, index=pred.index)
        own_distance = pd.Series(np.nan, index=pred.index)
        for fit_id, block in pred.loc[pred[model].notna()].groupby("fit_" + model, sort=True):
            if fit_id not in indexed.index:
                raise ValueError("Unmatched fit")
            fit = indexed.loc[fit_id]
            if not block.stock.eq(fit.stock).all() or not block.policy.eq(fit.policy).all() or fit.model != model:
                raise ValueError("Wrong stock/policy/model fit join")
            start = fit.validation_start
            if (block.date < start).any() or not block.date.dt.to_period("Q").eq(start.to_period("Q")).all():
                raise ValueError("Wrong quarterly fit")
            columns = json.loads(fit.features)
            expected = list(OWN) + (list(MARKET) if model == "M2" else [])
            means, scales, coefficients = [np.asarray(json.loads(fit[c]), float) for c in ("means", "scales", "coefficients")]
            if columns != expected or any(a.shape != (len(columns),) for a in (means, scales, coefficients)):
                raise ValueError("Invalid feature/scaler schema")
            if not all(np.isfinite(a).all() for a in (means, scales, coefficients)) or (scales <= 0).any() or not np.isfinite(fit.intercept):
                raise ValueError("Invalid scaler/coefficient values")
            x = block[columns].to_numpy(float)
            if not np.isfinite(x).all():
                raise ValueError("Missing model inputs")
            z = (x - means) / scales
            replay = np.exp(z @ coefficients + fit.intercept)
            np.testing.assert_allclose(replay, block[model], rtol=1e-11, atol=1e-13)
            replay_max = max(replay_max, float(np.max(np.abs(replay - block[model]))))
            all_distance.loc[block.index] = np.abs(z).max(axis=1)
            own_distance.loc[block.index] = np.abs(z[:, :len(OWN)]).max(axis=1)
        distances[model] = (all_distance, own_distance)
    # Headline membership must equal the exact intersection of policy-common rows.
    common = pred.loc[pred.policy_common].groupby(["date", "stock"]).size()
    keys = common[common == 2].index
    expected_headline = pred.set_index(["date", "stock"]).index.isin(keys) & pred.policy_common
    if not np.array_equal(expected_headline, pred.headline):
        raise ValueError("Headline sample drift")
    h = pred.loc[pred.headline]
    if h.actual.isna().any() or not np.isfinite(h[["actual", *MODELS]]).to_numpy().all() or (h.actual < 0).any():
        raise ValueError("Invalid headline values")
    if (h[list(MODELS)] < 0).any().any() or (h.market_donors < 250).any():
        raise ValueError("Invalid forecast/donor coverage")
    a, b = (h[h.policy == p].sort_values(["date", "stock"]).reset_index(drop=True) for p in POLICIES)
    if not a[["date", "stock"]].equals(b[["date", "stock"]]):
        raise ValueError("Policy sample mismatch")
    np.testing.assert_allclose(a.actual, b.actual, rtol=0, atol=1e-14)
    for column in MARKET:
        np.testing.assert_allclose(a[column], b[column], rtol=0, atol=0)
    if not h.origin_market_decline.eq(h.market_down_breadth >= .6).all():
        raise ValueError("Changed origin condition")
    return distances, replay_max


def load_bundle(root=DEFAULT_BUNDLE):
    root = Path(root)
    hashes = verify_hashes(root)
    manifest = json.loads((root / "manifest.json").read_text())
    if manifest["protected_period_observations_loaded"] is not False or manifest["discovery_end"] != "2015-12-31":
        raise ValueError("Invalid discovery provenance")
    pred = pd.read_parquet(root / "predictions.parquet", use_threads=False, pre_buffer=False)
    fits = pd.read_parquet(root / "evaluation_fits.parquet", use_threads=False, pre_buffer=False)
    distances, replay_max = validate_frames(pred, fits)
    for model, (all_distance, own_distance) in distances.items():
        pred["distance_" + model] = all_distance
        pred["own_distance_" + model] = own_distance
    h = pred[pred.headline]
    if len(h) != 2 * 111428 or h.stock.nunique() != 482 or len(fits) != 7712:
        raise ValueError("Pinned sample/fit count drift")
    # All headline scores must reconcile with v1.0, not just a preferred metric.
    scores = json.loads((root / "scores.json").read_text())
    for row in scores:
        if row["scope"] == "headline":
            b = h[h.policy == row["policy"]]
            actual = summary(b.actual, b[row["model"]])
            for metric in ("bias", "mae", "rmse", "rmspe"):
                if not np.isclose(actual[metric], row[metric], rtol=0, atol=1e-9):
                    raise ValueError("Saved score mismatch: " + metric)
    settings = json.loads((root / "selected_settings.json").read_text())
    integrity = dict(bundle_manifest_sha256=BUNDLE_HASH, verified_files=len(hashes),
                     prediction_grid_rows=len(pred), headline_rows_per_policy=111428,
                     stocks=482, evaluation_fit_records=len(fits),
                     headline_origin_min=str(h.date.min().date()), headline_origin_max=str(h.date.max().date()),
                     target_end_max=str(h.target_end.max().date()), zero_headline_targets=int((h.actual == 0).sum()),
                     maximum_saved_forecast_replay_difference=replay_max,
                     sample_alignment=True, all_fit_labels_mature=True, all_six_headline_scores_reconciled=True,
                     models_refitted=False, protected_period_loaded=False,
                     exact_training_ranges="unavailable in this bundle-only run: no verified full training histories supplied; saved fits lack extrema",
                     standardized_distance="max absolute saved training-scaled feature; not an exact range/OOD classification")
    return pred, fits, settings, integrity


def loss_arrays(y, forecast):
    y, forecast = np.asarray(y, float), np.asarray(forecast, float)
    if y.shape != forecast.shape or not np.isfinite(y).all() or not np.isfinite(forecast).all() or (y < 0).any() or (forecast < 0).any():
        raise ValueError("Invalid values; never silently filter metrics")
    error = forecast - y
    under, over = np.maximum(-error, 0), np.maximum(error, 0)
    positive = y > 0
    spe_under, spe_over = np.zeros_like(y), np.zeros_like(y)
    np.divide(under, y, out=spe_under, where=positive)
    np.divide(over, y, out=spe_over, where=positive)
    return dict(n=np.ones(len(y)), positive=positive.astype(float), error=error, under=under, over=over,
                under2=under ** 2, over2=over ** 2, under_spe=spe_under ** 2, over_spe=spe_over ** 2,
                under_count=(error < 0).astype(float), over_count=(error > 0).astype(float))


def from_sums(s):
    n, positive = s["n"], s["positive"]
    def div(a, b):
        return float(a / b) if b else None
    mse, mspe = div(s["under2"] + s["over2"], n), div(s["under_spe"] + s["over_spe"], positive)
    return dict(n=int(n), positive_targets=int(positive), zero_targets=int(n - positive),
                bias=div(s["error"], n), mae=div(s["under"] + s["over"], n),
                rmse=float(np.sqrt(mse)) if mse is not None else None,
                rmspe=float(np.sqrt(mspe)) if mspe is not None else None,
                under_mean=div(s["under"], n), over_mean=div(s["over"], n),
                under_frequency=div(s["under_count"], n), over_frequency=div(s["over_count"], n),
                under_absolute_loss_share=div(s["under"], s["under"] + s["over"]),
                under_squared_loss_share=div(s["under2"], s["under2"] + s["over2"]),
                under_squared_percentage_loss_share=div(s["under_spe"], s["under_spe"] + s["over_spe"]),
                sums={k: float(v) for k, v in s.items()})


def summary(y, forecast):
    return from_sums({k: v.sum() for k, v in loss_arrays(y, forecast).items()})


def group_records(frame, model, labels, scope, total):
    rows = []
    arrays = loss_arrays(frame.actual, frame[model])
    for label in sorted(pd.unique(labels)):
        mask = np.asarray(labels == label)
        b = frame.loc[mask]
        s = {k: a[mask].sum() for k, a in arrays.items()}
        record = from_sums(s)
        record.update(scope=scope, group=str(label), policy=str(frame.policy.iloc[0]), model=model,
                      stocks=b.stock.nunique(), dates=b.date.nunique(),
                      blocks20=b["_block20"].nunique(), blocks60=b["_block60"].nunique(),
                      row_share=len(b) / len(frame),
                      under_total_share=s["under"] / total["sums"]["under"] if total["sums"]["under"] else None,
                      over_total_share=s["over"] / total["sums"]["over"] if total["sums"]["over"] else None,
                      absolute_loss_share=(s["under"] + s["over"]) / (total["sums"]["under"] + total["sums"]["over"]),
                      squared_loss_share=(s["under2"] + s["over2"]) / (total["sums"]["under2"] + total["sums"]["over2"]),
                      squared_percentage_loss_share=(s["under_spe"] + s["over_spe"]) / (total["sums"]["under_spe"] + total["sums"]["over_spe"]),
                      bias_contribution=s["error"] / len(frame),
                      mae_contribution=(s["under"] + s["over"]) / len(frame),
                      mse_contribution=(s["under2"] + s["over2"]) / len(frame),
                      mspe_contribution=(s["under_spe"] + s["over_spe"]) / total["positive_targets"])
        rows.append(record)
    return rows


def block_weights(n_dates, length, repetitions=1000, seed=SEED):
    """Resample fixed consecutive calendar blocks jointly, including short last block."""
    blocks = np.arange(n_dates) // length
    count = blocks.max() + 1
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, count, size=(repetitions, count))
    multiplicity = np.zeros((repetitions, count), int)
    for i in range(repetitions):
        np.add.at(multiplicity[i], draws[i], 1)
    return multiplicity[:, blocks], count


def interval(values):
    values = np.asarray(values, float)
    good = np.isfinite(values)
    return dict(lower=float(np.quantile(values[good], .025)) if good.any() else None,
                upper=float(np.quantile(values[good], .975)) if good.any() else None,
                valid_replicates=int(good.sum()), unestimable_replicates=int((~good).sum()))


def bootstrap_summaries(frame, model, labels, dates, weights, length):
    arrays = loss_arrays(frame.actual, frame[model])
    rows = []
    for group in sorted(pd.unique(labels)):
        mask = np.asarray(labels == group)
        data = pd.DataFrame({k: v[mask] for k, v in arrays.items()})
        data["date"] = frame.loc[mask, "date"].to_numpy()
        daily = data.groupby("date").sum().reindex(dates, fill_value=0)
        b = weights @ daily.to_numpy()
        sums = dict(zip(daily.columns, b.T))
        with np.errstate(invalid="ignore", divide="ignore"):
            measures = dict(bias=sums["error"] / sums["n"],
                            mae=(sums["under"] + sums["over"]) / sums["n"],
                            rmse=np.sqrt((sums["under2"] + sums["over2"]) / sums["n"]),
                            rmspe=np.sqrt((sums["under_spe"] + sums["over_spe"]) / sums["positive"]))
        for metric, values in measures.items():
            rows.append(dict(policy=frame.policy.iloc[0], model=model, group=str(group), block_length=length,
                             metric=metric, _replicates=values, **interval(values)))
    return rows


def stock_bootstrap(frame, model, dates, weights, length):
    f = frame[["date", "stock"]].copy()
    f["error"] = frame[model].to_numpy() - frame.actual.to_numpy()
    e = f.pivot(index="date", columns="stock", values="error").reindex(dates)
    count = weights @ e.notna().to_numpy(float)
    sums = weights @ e.fillna(0).to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        biases = sums / count
    finite = np.isfinite(biases)
    with np.errstate(invalid="ignore", divide="ignore"):
        fraction = ((biases < 0) & finite).sum(axis=1) / finite.sum(axis=1)
        balanced = np.nansum(biases, axis=1) / finite.sum(axis=1)
    return [dict(policy=frame.policy.iloc[0], model=model, block_length=length,
                 represented_stocks_min=int(finite.sum(axis=1).min()),
                 represented_stocks_max=int(finite.sum(axis=1).max()),
                 missing_stock_replicate_cells=int((~finite).sum()),
                 metric=name, **interval(value)) for name, value in
            [("fraction_stocks_negative_bias", fraction), ("equal_stock_bias", balanced)]]


def analyze(pred, settings):
    origin_grid = pd.Index(sorted(pred.date.unique()))
    cuts = sorted(float(x) for x in settings["target_band_cuts_from_2014"].values())
    labels_outcome = ["<=2014q10", "q10-q25", "q25-q50", "q50-q75", "q75-q90", ">2014q90"]
    tables, stock_rows, distributions, offsets, leaveout, uncertainty = [], [], [], [], [], []
    grid_map = {date: i for i, date in enumerate(origin_grid)}
    for policy in POLICIES:
        f = pred[(pred.policy == policy) & pred.headline].copy()
        pos = f.date.map(grid_map).to_numpy()
        f["_block20"], f["_block60"] = pos // 20, pos // 60
        f["outcome_band"] = pd.cut(f.actual, [-np.inf, *cuts, np.inf], labels=labels_outcome).astype(str)
        f["context"] = np.where(f.origin_market_decline, "origin_broad_decline", "ordinary")
        groupings = dict(headline=pd.Series("all", index=f.index), quarter=f.quarter,
                         context=f.context, outcome=f.outcome_band)
        for model in MODELS:
            total = summary(f.actual, f[model])
            for scope, labels in groupings.items():
                tables.extend(group_records(f, model, labels, scope, total))
            stocks = group_records(f, model, f.stock, "stock", total)
            stock_rows.extend(stocks)
            biases = np.array([r["bias"] for r in stocks])
            under = np.sort([r["sums"]["under"] for r in stocks])[::-1]
            cumulative = np.cumsum(under) / under.sum()
            distributions.append(dict(policy=policy, model=model, stocks=len(stocks),
                                      negative_bias_stocks=int((biases < 0).sum()), negative_bias_fraction=float((biases < 0).mean()),
                                      median_stock_bias=float(np.median(biases)), equal_stock_bias=float(biases.mean()),
                                      stock_bias_q10=float(np.quantile(biases, .1)), stock_bias_q90=float(np.quantile(biases, .9)),
                                      fraction_stocks_accounting_for_half_underprediction=float((np.searchsorted(cumulative, .5) + 1) / len(stocks))))
            for offset in range(5):
                b = f.loc[pos % 5 == offset]
                offsets.append(dict(policy=policy, model=model, offset=offset, dates=b.date.nunique(),
                                    **summary(b.actual, b[model])))
            for length in (20, 60):
                weights, nblocks = block_weights(len(origin_grid), length)
                for scope, labels in groupings.items():
                    rows = bootstrap_summaries(f, model, labels, origin_grid, weights, length)
                    for row in rows:
                        row.update(scope=scope, total_calendar_blocks=nblocks)
                    uncertainty.extend(rows)
                uncertainty.extend(dict(scope="stock_distribution", group="all", total_calendar_blocks=nblocks, **r)
                                   for r in stock_bootstrap(f, model, origin_grid, weights, length))
                for block in range(nblocks):
                    b = f.loc[pos // length != block]
                    leaveout.append(dict(policy=policy, model=model, block_length=length,
                                         omitted_block=block, omitted_start=str(pd.Timestamp(origin_grid[block * length]).date()),
                                         omitted_end=str(pd.Timestamp(origin_grid[min((block + 1) * length, len(origin_grid)) - 1]).date()),
                                         **summary(b.actual, b[model])))
    paired, contexts = [], []
    lookup = {(r["policy"], r["scope"], r["group"], r["block_length"], r["metric"], r["model"]): r
              for r in uncertainty if "_replicates" in r}
    for (policy, scope, group, length, metric, model), row in lookup.items():
        if scope == "context" and group == "origin_broad_decline":
            ordinary = lookup[(policy, scope, "ordinary", length, metric, model)]
            point = next(t[metric] for t in tables if t["policy"] == policy and t["scope"] == scope and
                         t["group"] == group and t["model"] == model)
            refpoint = next(t[metric] for t in tables if t["policy"] == policy and t["scope"] == scope and
                            t["group"] == "ordinary" and t["model"] == model)
            contexts.append(dict(policy=policy, model=model, metric=metric, block_length=length,
                                 contrast="origin broad decline minus ordinary", difference=point-refpoint,
                                 **interval(row["_replicates"] - ordinary["_replicates"])))
        if model not in ("M1", "M2"):
            continue
        for reference in (["M0"] if model == "M1" else ["M0", "M1"]):
            comparator = lookup[(policy, scope, group, length, metric, reference)]
            point = next(t[metric] for t in tables if t["policy"] == policy and t["scope"] == scope and
                         t["group"] == group and t["model"] == model)
            refpoint = next(t[metric] for t in tables if t["policy"] == policy and t["scope"] == scope and
                            t["group"] == group and t["model"] == reference)
            paired.append(dict(policy=policy, scope=scope, group=group, model=model, reference=reference,
                               block_length=length, metric=metric, difference=point-refpoint,
                               **interval(row["_replicates"] - comparator["_replicates"])))
    for row in uncertainty:
        row.pop("_replicates", None)
    return dict(metrics=tables, stocks=stock_rows, stock_distribution=distributions,
                nonoverlap=offsets, leave_one_block_out=leaveout, uncertainty=uncertainty,
                paired_differences=paired, context_contrasts=contexts)


def run(output, bundle=DEFAULT_BUNDLE):
    output, bundle = Path(output), Path(bundle)
    if output.exists():
        raise ValueError("Fresh D013 output directory required; never overwrite existing results")
    if output.resolve().is_relative_to(bundle.resolve()) or output.resolve().is_relative_to(ROOT / "research/forecast-D008"):
        raise ValueError("Cannot write to v1.0 evidence")
    pred, fits, settings, integrity = load_bundle(bundle)
    tables = analyze(pred, settings)
    output.mkdir(parents=True)
    write_json(output / "integrity.json", integrity)
    for name, rows in tables.items():
        write_json(output / (name + ".json"), rows)
    from daily_study.bias_plots import make_plots, distance_evidence
    write_json(output / "distance.json", distance_evidence(pred))
    make_plots(pred, tables, output)
    if verify_hashes(bundle) != json.loads((bundle / "bundle_hashes.json").read_text()):
        raise ValueError("Input mutation")
    manifest = dict(stage="D013 diagnostic-only; human approval recorded separately", code_sha256=sha(__file__),
                    plots_code_sha256=sha(Path(__file__).with_name("bias_plots.py")),
                    input_bundle_sha256=BUNDLE_HASH, python=platform.python_version(),
                    numpy=np.__version__, pandas=pd.__version__, seed=SEED, bootstrap_replicates=1000,
                    block_lengths=[20, 60], all_stocks_resampled_jointly=True,
                    model_training_or_calibration=False, protected_period_loaded=False,
                    exact_ranges_available=False, unchanged_v1_inputs_reverified=True)
    write_json(output / "manifest.json", manifest)
    write_json(output / "output_hashes.json", {p.name: sha(p) for p in sorted(output.iterdir())})
    return integrity


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    print(json.dumps(run(args.output), indent=2))
