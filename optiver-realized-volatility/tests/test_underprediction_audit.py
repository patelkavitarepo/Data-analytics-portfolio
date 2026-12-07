"""Synthetic fixtures exercise audit safeguards, not empirical D014 probes."""
import ast
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from daily_study import underprediction_audit as ua


def test_writer_handles_numpy_counts_but_rejects_nonfinite_evidence(tmp_path):
    path = tmp_path/"counts.json"
    ua.write_json(path, {"blocks": np.int64(13), "value": np.float64(.25)})
    assert json.loads(path.read_text()) == {"blocks": 13, "value": .25}
    with pytest.raises(ValueError):
        ua.write_json(tmp_path/"bad.json", {"value": float("nan")})


def test_filename_discovery_does_not_authenticate_or_execute_probe(tmp_path):
    (tmp_path/"tuning_predictions.parquet").write_bytes(b"synthetic untrusted fixture")
    (tmp_path/"training_cross_products.npz").write_bytes(b"synthetic untrusted fixture")
    (tmp_path/"output_hashes.json").write_text(json.dumps({"tuning_predictions.parquet": "not-an-original-hash"}))
    found = ua.inventory_files(tmp_path)
    assert len(found["candidate_original_records"]) == 2
    assert found["observed_output_ledgers"][0]["lists_original_tuning_predictions"]
    statuses = ua.probe_dispositions(found)
    assert len(statuses) == 3
    assert all(s["status"] == "blocked" and not s["executed"] for s in statuses)
    assert all(s["alternative_forecasts"] == 0 for s in statuses)
    assert not found["training_or_archive_bodies_opened"]


def test_inventory_does_not_open_training_or_archive_bodies(tmp_path, monkeypatch):
    (tmp_path/"fits.parquet").write_bytes(b"synthetic fixture")
    (tmp_path/"private.zip").write_bytes(b"synthetic fixture")
    monkeypatch.setattr(Path, "read_bytes", lambda *a: pytest.fail("Training body opened"))
    monkeypatch.setattr(Path, "read_text", lambda *a: pytest.fail("Training body opened"))
    found = ua.inventory_files(tmp_path)
    assert len(found["candidate_original_records"]) == 1
    assert len(found["uninspected_archives"]) == 1


def test_inventory_skips_dependency_environments(tmp_path):
    (tmp_path/".venv").mkdir()
    (tmp_path/".venv"/"fits.parquet").write_bytes(b"dependency fixture")
    assert not ua.inventory_files(tmp_path)["candidate_original_records"]


def test_original_tuning_selector_result_and_bias_direction():
    rows = json.loads((ua.BUNDLE/"tuning_scores.json").read_text())
    audit = ua.audit_tuning(rows)
    assert len(audit["selectors"]) == 6
    assert all(r["selected_alpha"] == 100 for r in audit["selectors"])
    assert all(r["bias_difference_high_minus_low"] < 0 for r in audit["endpoint_changes"])
    assert all(r["causal_fraction_of_2015_bias"] is None for r in audit["endpoint_changes"])


def test_tuning_sample_count_drift_rejected():
    rows = json.loads((ua.BUNDLE/"tuning_scores.json").read_text())
    rows[0]["n"] += 1
    with pytest.raises(ValueError, match="grid/sample"):
        ua.audit_tuning(rows)


def test_latent_terms_are_an_identity_not_a_new_fitted_model():
    block = pd.DataFrame({"a": [1., 3.], "b": [3., 1.]})
    fit = pd.Series(dict(features=json.dumps(["a", "b"]), means="[2,2]", scales="[1,2]",
                         coefficients="[0.2,-0.4]"))
    cols, terms = ua.latent_terms(block, fit)
    assert cols == ["a", "b"]
    np.testing.assert_allclose(terms, [[-.2, -.2], [.2, .2]])
    intercept = np.log(.02)
    original = np.exp(intercept+terms.sum(axis=1))
    reference = np.exp(intercept)
    actual = np.array([.018, .035])
    np.testing.assert_allclose((reference-actual)+(original-reference), original-actual)


def test_invalid_scaler_rejected():
    block = pd.DataFrame({"a": [1.]})
    fit = pd.Series(dict(features='["a"]', means="[0]", scales="[0]", coefficients="[1]"))
    with pytest.raises(ValueError, match="coefficient schema"):
        ua.latent_terms(block, fit)


def test_protected_date_rejected_before_any_audit():
    frame = pd.DataFrame(dict(date=pd.to_datetime(["2016-01-04"]), target_end=pd.to_datetime(["2016-01-11"]),
                              stock=["X"], policy=["narrow"]))
    fits = pd.DataFrame({"fit_id": ["fixture"]})
    with pytest.raises(ValueError, match="Protected"):
        ua.validate_records(frame, fits)


def test_no_v1_or_D013_output_write(monkeypatch):
    monkeypatch.setattr(ua, "verify_inputs", lambda: pytest.fail("Read after bad output request"))
    with pytest.raises(ValueError):
        ua.run(ua.BUNDLE)
    with pytest.raises(ValueError, match="D014 evidence"):
        ua.run(ua.D013/"not-a-new-D014-folder")


def test_verified_input_hashes_without_training_or_network(monkeypatch):
    import builtins
    import socket
    original = builtins.__import__
    def guarded(name, *a, **k):
        if name.startswith("sklearn") or name == "daily_study.forecast":
            raise AssertionError("Training import prohibited")
        return original(name, *a, **k)
    monkeypatch.setattr(builtins, "__import__", guarded)
    monkeypatch.setattr(socket, "create_connection", lambda *a, **k: pytest.fail("Network prohibited"))
    files = ua.verify_inputs()
    assert "research/forecast-D008/results/tuning_scores.json" in files
    assert "research/bias-D013/VERIFICATION.json" in files


def test_audit_has_no_fit_prediction_or_network_calls():
    for name in ["underprediction_audit.py", "underprediction_plots.py"]:
        tree = ast.parse(Path(ua.__file__).with_name(name).read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                assert not any(n.name.startswith(("sklearn", "requests", "urllib", "socket")) for n in node.names)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                assert node.func.attr not in {"fit", "fit_transform", "predict", "partial_fit", "urlopen"}


def test_all_origin_offsets_partition_saved_headline_counts_and_bias():
    # Reuse D013's verified offset ledger; no D013 analysis or alternate forecast.
    rows = json.loads((ua.D013/"results/nonoverlap.json").read_text())
    points = json.loads((ua.D013/"results/metrics.json").read_text())
    for policy in ua.POLICIES:
        for model in ua.MODELS:
            b = [r for r in rows if r["policy"] == policy and r["model"] == model]
            assert sorted(r["offset"] for r in b) == list(range(5))
            original = next(r for r in points if r["scope"] == "headline" and r["policy"] == policy and r["model"] == model)
            assert sum(r["n"] for r in b) == original["n"]
            assert sum(r["n"]*r["bias"] for r in b)/original["n"] == pytest.approx(original["bias"])
