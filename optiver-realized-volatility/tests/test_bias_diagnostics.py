"""D013 fixtures are synthetic; real bundle tests only read/replay saved forecasts."""
import ast
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from daily_study import bias_diagnostics as bd


def test_loss_accounting_and_zero_target_denominators():
    y = np.array([0., .001, .02])
    p = np.array([.01, .002, .01])
    r = bd.summary(y, p)
    e = p-y
    assert r["n"] == 3 and r["positive_targets"] == 2 and r["zero_targets"] == 1
    assert r["bias"] == pytest.approx(r["over_mean"]-r["under_mean"])
    assert r["mae"] == pytest.approx(r["over_mean"]+r["under_mean"])
    assert r["rmse"] ** 2 == pytest.approx(np.mean(e**2))
    assert r["rmspe"] ** 2 == pytest.approx(np.mean((e[1:]/y[1:])**2))
    assert r["under_frequency"] == pytest.approx(1/3)


def test_small_positive_observations_are_not_trimmed():
    r = bd.summary([1e-12, 1.], [2e-12, 1.])
    assert r["positive_targets"] == 2
    assert r["rmspe"] == pytest.approx(np.sqrt(.5))


@pytest.mark.parametrize("y,p", [([np.nan], [1.]), ([-1.], [1.]), ([1.], [-.1]), ([1.], [np.inf])])
def test_invalid_records_raise_instead_of_silent_exclusion(y, p):
    with pytest.raises(ValueError):
        bd.summary(y, p)


def test_metric_ranking_can_disagree_without_changed_predictions():
    y = [.001, 1.]
    a = bd.summary(y, [.001, .5])
    b = bd.summary(y, [.01, .99])
    assert b["mae"] < a["mae"] and b["rmse"] < a["rmse"]
    assert b["rmspe"] > a["rmspe"]


def test_group_contributions_reconcile_on_full_denominators():
    f = pd.DataFrame(dict(actual=[.001, .1, .2, .5], M1=[.002, .05, .1, .6],
                          stock=["A", "A", "B", "B"], policy="narrow",
                          date=pd.date_range("2015-01-02", periods=4), _block20=[0]*4, _block60=[0]*4))
    total = bd.summary(f.actual, f.M1)
    rows = bd.group_records(f, "M1", f.stock, "stock", total)
    for field, expected in [("bias_contribution", total["bias"]), ("mae_contribution", total["mae"]),
                            ("mse_contribution", total["rmse"]**2), ("mspe_contribution", total["rmspe"]**2),
                            ("under_total_share", 1.), ("row_share", 1.)]:
        assert sum(r[field] for r in rows) == pytest.approx(expected)


def test_joint_calendar_block_weights_retain_pairs_and_short_final_block():
    w, n = bd.block_weights(47, 20, repetitions=100)
    w2, _ = bd.block_weights(47, 20, repetitions=100)
    assert n == 3 and w.shape == (100, 47)
    assert np.array_equal(w, w2)
    assert (w[:, :20] == w[:, :1]).all()
    assert (w[:, 20:40] == w[:, 20:21]).all()
    assert (w[:, 40:] == w[:, 40:41]).all()
    # Same draw applied to model/stock arrays preserves a constant paired difference.
    a = w @ np.ones(47)
    b = w @ np.full(47, 2.)
    np.testing.assert_allclose(b/a, 2.)


def test_unestimable_bootstrap_replicates_are_counted():
    r = bd.interval([1., np.nan, np.inf, 2.])
    assert r["valid_replicates"] == 2 and r["unestimable_replicates"] == 2


def test_group_with_sparse_dates_can_have_empty_bootstrap_replicates():
    f = pd.DataFrame(dict(actual=[1., 1.], M1=[.5, .5], policy="narrow",
                          date=pd.to_datetime(["2015-01-01", "2015-01-03"])))
    dates = pd.date_range("2015-01-01", periods=4)
    # First draw samples only the block containing no "rare" observations.
    w = np.array([[0, 0, 2, 2], [2, 2, 0, 0]])
    rows = bd.bootstrap_summaries(f, "M1", pd.Series(["rare", "other"]), dates, w, 2)
    r = next(r for r in rows if r["group"] == "rare" and r["metric"] == "bias")
    assert r["valid_replicates"] == 1 and r["unestimable_replicates"] == 1


@pytest.fixture(scope="module")
def real_bundle():
    return bd.load_bundle()


@pytest.fixture
def small_frames(real_bundle):
    pred, fits, _, _ = real_bundle
    stock = pred.loc[pred.headline, "stock"].iloc[0]
    return pred[(pred.stock == stock) & pred.headline].copy(), fits[fits.stock == stock].copy()


def test_real_integrity_and_no_training_import_or_network(monkeypatch):
    import builtins
    import socket
    def prohibited(*args, **kwargs):
        raise AssertionError("No fitting/network permitted")
    original = builtins.__import__
    def no_training(name, *args, **kwargs):
        if name.startswith("sklearn") or name == "daily_study.forecast":
            raise AssertionError("Training module prohibited")
        return original(name, *args, **kwargs)
    monkeypatch.setattr(builtins, "__import__", no_training)
    monkeypatch.setattr(socket, "create_connection", prohibited)
    _, _, _, integrity = bd.load_bundle()
    assert integrity["headline_rows_per_policy"] == 111428
    assert integrity["maximum_saved_forecast_replay_difference"] < 1e-12
    assert integrity["exact_training_ranges"].startswith("unavailable")
    assert not integrity["models_refitted"] and not integrity["protected_period_loaded"]


def test_protected_prediction_date_rejected(small_frames):
    pred, fits = small_frames
    pred.loc[pred.index[0], "date"] = pd.Timestamp("2016-01-04")
    with pytest.raises(ValueError, match="Protected"):
        bd.validate_frames(pred, fits)


def test_immature_training_record_rejected(small_frames):
    pred, fits = small_frames
    fits.loc[fits.index[0], "train_target_end_max"] = fits.validation_start.iloc[0]
    with pytest.raises(ValueError, match="mature"):
        bd.validate_frames(pred, fits)


def test_wrong_fit_stock_identity_rejected(small_frames):
    pred, fits = small_frames
    fits.loc[fits.index[0], "stock"] = "WRONG"
    with pytest.raises(ValueError, match="fit join"):
        bd.validate_frames(pred, fits)


def test_headline_membership_cannot_be_changed(small_frames):
    pred, fits = small_frames
    pred.loc[pred.index[0], "headline"] = False
    with pytest.raises(ValueError, match="sample drift"):
        bd.validate_frames(pred, fits)


def test_unknown_bundle_manifest_rejected_before_data_read(tmp_path, monkeypatch):
    (tmp_path/"bundle_hashes.json").write_text("{}")
    monkeypatch.setattr(pd, "read_parquet", lambda *a, **k: pytest.fail("Data opened before fingerprint check"))
    with pytest.raises(ValueError, match="Unrecognized"):
        bd.load_bundle(tmp_path)


def test_artifact_tampering_is_detected_before_observation_read(tmp_path, monkeypatch):
    import hashlib
    (tmp_path/"predictions.parquet").write_bytes(b"tampered")
    manifest = tmp_path/"bundle_hashes.json"
    manifest.write_text(json.dumps({"predictions.parquet": hashlib.sha256(b"original").hexdigest()}))
    monkeypatch.setattr(bd, "BUNDLE_HASH", hashlib.sha256(manifest.read_bytes()).hexdigest())
    monkeypatch.setattr(pd, "read_parquet", lambda *a, **k: pytest.fail("Read before integrity check"))
    with pytest.raises(ValueError, match="integrity mismatch"):
        bd.load_bundle(tmp_path)


def test_common_own_feature_distances_match_across_model_families(real_bundle):
    pred, _, _, _ = real_bundle
    h = pred[pred.headline]
    np.testing.assert_allclose(h.own_distance_M1, h.own_distance_M2, rtol=0, atol=0)
    assert np.isfinite(h[["distance_M1", "distance_M2"]]).all().all()


def test_output_cannot_overwrite_v1_evidence(tmp_path):
    with pytest.raises(ValueError):
        bd.run(bd.DEFAULT_BUNDLE)
    with pytest.raises(ValueError, match="Cannot write"):
        bd.run(bd.ROOT/"research/forecast-D008/not-a-new-artifact")


def test_diagnostic_modules_have_no_training_or_network_calls():
    for name in ["bias_diagnostics.py", "bias_plots.py"]:
        tree = ast.parse(Path(bd.__file__).with_name(name).read_text())
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                names = [n.name for n in node.names] if isinstance(node, ast.Import) else [node.module or ""]
                assert not any(n.startswith(("sklearn", "requests", "urllib", "socket")) for n in names)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                assert node.func.attr not in {"fit", "fit_transform", "partial_fit", "urlopen"}
