"""Synthetic file fixtures test provenance gates; no calibration/training data."""
import ast
import importlib.util
from pathlib import Path

import pytest

PATH = Path(__file__).resolve().parents[1]/"research/smearing-D014/locate_originals.py"
SPEC = importlib.util.spec_from_file_location("record_search", PATH)
search = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(search)


def test_known_source_and_design_fingerprints_match():
    forecast, cleaning, verified = search.references()
    assert len(verified) == 7 and all(x["matches"] for x in verified)
    assert forecast["source_sha256"] == cleaning["source_sha256"]
    assert set(forecast["input_hashes"]) == {"manifest.json","narrow.parquet","conservative.parquet","aligned_raw.parquet"}


def test_same_filename_with_wrong_bytes_cannot_authenticate(tmp_path):
    p=tmp_path/"narrow.parquet"
    p.write_bytes(b"synthetic unrelated bytes")
    required={"narrow.parquet":"0"*64}
    found=search.scan([tmp_path],required)
    assert len(found["candidates"]) == 1
    assert found["candidates"][0]["matches_cleaned_input_role"] is None
    status=search.assess(found,required)
    assert status["experiment_status"] == "blocked" and not status["pipeline_rerun"]


def test_partial_clean_inputs_do_not_unlock_reproduction():
    inventory={"candidates":[dict(path="/fixture/a",matches_cleaned_input_role="narrow.parquet",is_test_fixture_path=False)]}
    status=search.assess(inventory,{"narrow.parquet":"a","conservative.parquet":"b"})
    assert status["missing_cleaned_input_roles"] == ["conservative.parquet"]
    assert not status["may_start_reproduction"] and status["metric_changes"] is None


def test_even_matching_test_fixtures_are_not_original_records():
    inventory={"candidates":[dict(path="/tmp/pytest-of-agent/x/narrow.parquet",
                                 matches_cleaned_input_role="narrow.parquet",is_test_fixture_path=True)]}
    status=search.assess(inventory,{"narrow.parquet":"fixture"})
    assert status["missing_cleaned_input_roles"] == ["narrow.parquet"]
    assert not status["smearing_factors_calculated"] and status["fallback_usage"] is None


def test_full_byte_matches_still_require_directory_ledger_authentication():
    inventory={"candidates":[dict(path="/fixture/a",matches_cleaned_input_role="narrow.parquet",is_test_fixture_path=False)]}
    status=search.assess(inventory,{"narrow.parquet":"fixture"})
    assert status["missing_cleaned_input_roles"] == []
    assert status["experiment_status"] == "requires original directory/ledger authentication"
    assert not status["may_start_reproduction"]


def test_later_diagnostic_ledger_is_not_original_run_ledger():
    assert search.classify_ledger(["metrics.json","stocks.json","manifest.json"]).startswith("not the required")
    label=search.classify_ledger(["tuning_predictions.parquet","fits.parquet","predictions.parquet","manifest.json"])
    assert "not authenticated" in label


def test_search_does_not_follow_symlinks(tmp_path):
    original=tmp_path/"outside"
    original.mkdir()
    (original/"fits.parquet").write_bytes(b"synthetic")
    root=tmp_path/"searched"
    root.mkdir()
    (root/"linked").symlink_to(original,target_is_directory=True)
    assert not search.scan([root],{})["candidates"]


def test_old_evidence_cannot_be_output_target(monkeypatch):
    monkeypatch.setattr(search,"references",lambda:pytest.fail("Old evidence path accepted"))
    with pytest.raises(ValueError):
        search.run(search.PROJECT/"research/forecast-D008/fake-recovery",[])


def test_search_source_has_no_data_decoder_fitting_or_network_imports():
    tree=ast.parse(PATH.read_text())
    imports=[node.module for node in ast.walk(tree) if isinstance(node,ast.ImportFrom)]
    imports += [a.name for node in ast.walk(tree) if isinstance(node,ast.Import) for a in node.names]
    assert not any((n or "").startswith(("pandas","pyarrow","sklearn","requests","urllib","socket")) for n in imports)
    for node in ast.walk(tree):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute):
            assert node.func.attr not in {"fit","predict","read_parquet","read_csv","extractall","urlopen"}
