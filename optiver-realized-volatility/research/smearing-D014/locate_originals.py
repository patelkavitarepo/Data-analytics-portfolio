"""Hash-only search for authentic v1.0 inputs; no data decoder or experiment."""
import argparse
import hashlib
import json
import os
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
BUNDLE = PROJECT/'research/forecast-D008/results'
ANCHOR = '40aee76a9fdd5a159e891d87903d25da0a495ae966864049f37db85f60f2893c'
NAMES = {'narrow.parquet','conservative.parquet','aligned_raw.parquet','tuning_predictions.parquet',
         'fits.parquet','tuning_fits.parquet','artifact_hashes.json','output_hashes.json','all_stocks_5yr.csv'}
SKIP = {'.git','.aws','.codex','.agents','node_modules','site-packages','__pycache__'}


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()


def references():
    if sha(BUNDLE/'bundle_hashes.json') != ANCHOR:raise ValueError('Unrecognized v1.0 bundle ledger')
    bundle=json.loads((BUNDLE/'bundle_hashes.json').read_text())
    if sha(BUNDLE/'manifest.json') != bundle['manifest.json']:raise ValueError('Changed forecast manifest')
    forecast=json.loads((BUNDLE/'manifest.json').read_text())
    clean=PROJECT/'research/cleaning-D003/manifest.json'
    if sha(clean) != forecast['input_hashes']['manifest.json']:raise ValueError('Unrecognized original D003 manifest')
    cleaning=json.loads(clean.read_text())
    expected={
        'research/cleaning-D003/manifest.json':forecast['input_hashes']['manifest.json'],
        'research/forecast-D008/design.json':forecast['design_sha256'],
        'daily_study/forecast.py':forecast['code_sha256'],
        'daily_study/forecast_analysis.py':forecast['analysis_code_sha256'],
        'daily_study/clean.py':cleaning['code_sha256'],
        'daily_study/targets.py':cleaning['target_code_sha256'],
        'research/daily-quality/evidence.json':cleaning['evidence_sha256'],
    }
    verified=[]
    for name,digest in expected.items():
        actual=sha(PROJECT/name)
        if actual != digest:raise ValueError('Source/reference mismatch: '+name)
        verified.append(dict(path=name,expected=digest,observed=actual,matches=True))
    return forecast,cleaning,verified


def classify_ledger(keys):
    keys=set(keys)
    if {'manifest.json','narrow.parquet','conservative.parquet','aligned_raw.parquet'} <= keys:
        return 'candidate cleaning ledger; not authenticated merely by schema'
    if {'tuning_predictions.parquet','fits.parquet','predictions.parquet','manifest.json'} <= keys:
        return 'candidate original forecast ledger; not authenticated merely by schema'
    return 'not the required original cleaning/forecast ledger'


def scan(roots, required, output_folder=None):
    """Read only candidate file hashes/small ledger metadata; never row values."""
    candidates=[];errors=[];archives=[];seen=set();excluded=[]
    output_folder=Path(output_folder).resolve() if output_folder else None
    by_hash={value:name for name,value in required.items()}
    for root in roots:
        root=Path(root)
        if not root.exists():
            errors.append(dict(path=str(root),status='not_present'));continue
        def denied(error):
            errors.append(dict(path=str(error.filename),status='unreadable',reason=type(error).__name__))
        for parent,dirs,files in os.walk(root,followlinks=False,onerror=denied):
            kept=[]
            for d in sorted(dirs):
                p=Path(parent)/d
                if d in SKIP or 'venv' in d.lower() or p.is_symlink() or (output_folder and p.resolve()==output_folder):
                    continue
                # Git-operation scratch contains service logs/status/locks, not research outputs.
                if d.startswith('codex-github-operations-'):
                    excluded.append(dict(path=str(p),reason='Git service scratch; top-level metadata only'));continue
                if d.startswith('codex-daemon-') or d.startswith('crssync-'):
                    excluded.append(dict(path=str(p),reason='unrelated inaccessible runtime directory'));continue
                kept.append(d)
            dirs[:]=kept
            for name in sorted(files):
                p=Path(parent)/name
                if p.is_symlink():continue
                if p.suffix in {'.zip','.7z','.tar','.gz','.npz'} and 'pytest' not in str(p):
                    archives.append(dict(path=str(p),body_opened=False))
                if not (name in NAMES or p.suffix=='.parquet'):continue
                key=str(p)
                if key in seen:continue
                seen.add(key)
                try:
                    digest=sha(p)
                    record=dict(path=key,basename=name,bytes=p.stat().st_size,sha256=digest,
                                matches_cleaned_input_role=by_hash.get(digest),
                                is_test_fixture_path='pytest-of-' in str(p),row_values_decoded=False)
                    if name in {'artifact_hashes.json','output_hashes.json'}:
                        value=json.loads(p.read_text()) if p.stat().st_size<1_000_000 else {}
                        record['ledger_classification']=classify_ledger(value.keys() if isinstance(value,dict) else [])
                    candidates.append(record)
                except (OSError,ValueError) as e:
                    errors.append(dict(path=key,status='not_verified',reason=type(e).__name__))
    return dict(roots=[str(p) for p in roots],candidates=candidates,search_errors=errors,
                deliberately_excluded=excluded,uninspected_archive_paths=archives,
                parquet_or_csv_observations_decoded=False,network_used=False)


def assess(search,required):
    matches={name:[r['path'] for r in search['candidates'] if r['matches_cleaned_input_role']==name and not r['is_test_fixture_path']]
             for name in required}
    missing=[name for name,paths in matches.items() if not paths]
    # A complete authenticated byte match is necessary, not sufficient: directory
    # ledger, unchanged pipeline and discovery-only maturity still require checks.
    return dict(authenticated_cleaned_input_matches=matches,missing_cleaned_input_roles=missing,
                may_start_reproduction=False,experiment_status='blocked' if missing else 'requires original directory/ledger authentication',
                original_tuning_fits_authenticated=False,original_tuning_predictions_authenticated=False,
                pipeline_rerun=False,row_level_reproduction_match=None,six_score_reproduction_match=None,
                smearing_factors_calculated=False,metric_changes=None,fallback_usage=None,
                cause_or_score_direction_assumed=False)


def run(output,roots):
    output=Path(output).resolve()
    if output.exists():raise ValueError('Fresh recovery-report output required')
    if not (output.is_relative_to(PROJECT/'research/smearing-D014') or output.is_relative_to(PROJECT/'artifacts')):
        raise ValueError('Output must remain in the new research area or ignored artifacts')
    forecast,cleaning,verified=references()
    required={k:v for k,v in forecast['input_hashes'].items() if k!='manifest.json'}
    search=scan(roots,required,output)
    status=assess(search,required)
    output.mkdir(parents=True)
    values={'fingerprints':verified,'search':search,'status':status,
            'expected_inputs':dict(cleaned_inputs=required,original_source_sha256=forecast['source_sha256'],
              original_cleaning_source_sha256=cleaning['source_sha256'],source_csv_not_decoded=True),
            'recorded_locations':[dict(path=p,exists=Path(p).exists()) for p in
                ['/workspace/optiver-research','/workspace/optiver-research/work',
                 '/workspace/optiver-research/artifacts','/workspace/optiver-research/artifacts/clean-D003-v1-final']]}
    for name,value in values.items():(output/(name+'.json')).write_text(json.dumps(value,indent=2)+'\n')
    hashes={p.name:sha(p) for p in output.iterdir()}
    (output/'output_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n')
    return status


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',required=True)
    p.add_argument('--root',action='append',dest='roots')
    a=p.parse_args()
    print(json.dumps(run(a.output,a.roots or ['/workspace','/tmp']),indent=2))
