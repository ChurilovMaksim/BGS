"""Independent fixture probes against exact PoC; no repository changes."""
from pathlib import Path
import sys, json, importlib.util, copy
ROOT=Path(__file__).resolve().parents[2]/'dimension-global/ci-reconcile-692/candidate'
TEST=ROOT/'computations/maintenance/tests/test_workspace_sharding.py'
spec=importlib.util.spec_from_file_location('fixture',TEST)
t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
f=t.ShardedWorkspaceTest('test_complete_plan_and_real_dispatcher_shards');f.setUp()
try:
    dirs=f.run_shards();f.verify(dirs)
    i,j=next((i,j)for i,d in enumerate(dirs)for j,row in enumerate(json.loads((d/'workspace.json').read_text())['checks'])if row['name'].startswith('check_'))
    p=dirs[i]/'workspace.json';original=p.read_bytes();data=json.loads(original)
    progress=dirs[i]/'checks'/Path(data['progress_receipt']).relative_to(Path(data['path_anchors']['logs']))
    orig_prog=progress.read_bytes()
    plan=next(e for e in f.plan if e['name']==data['checks'][j]['name'])
    def mutate(name, fn, expected_reject):
        d=json.loads(original);e=[json.loads(line)for line in orig_prog.decode().splitlines()]
        fn(d['checks'][j]);next(rec for rec in e if rec.get('event')=='check_completed' and rec.get('index')==j)['row']=d['checks'][j]
        progress.write_text(''.join(json.dumps(x)+'\n'for x in e));d['progress_receipt_sha256']=t.sharding.file_hash(progress);p.write_text(json.dumps(d))
        try:
            try:f.verify(dirs)
            except (ValueError,SystemExit,KeyError,TypeError) as err:
                print(f'{name}: REJECTED ({type(err).__name__}: {err})')
                accepted=False
            else:
                print(f'{name}: ACCEPTED')
                accepted=True
            if expected_reject is not None:assert accepted != expected_reject
        finally:p.write_bytes(original);progress.write_bytes(orig_prog)
    mutate('matched progress row + actual --skip',lambda row:row['command'].append('--skip'),True)
    mutate('matched progress row + unprocessed portable tokens',lambda row:row.update(command=plan['command']),True)
    mutate('matched progress row + arbitrary all-zero executable hash',lambda row:row.update(executable_sha256='0'*64),True
    )
    mutate('matched progress row + arbitrary nonzero executable hash on repeated Python binary',lambda row:row.update(executable_sha256='1'*64),True)
    mutate('matched progress row + bad time limit',lambda row:row.update(declared_wall_timeout_seconds=1),True)
    mutate('matched progress row + incorrect source sha',lambda row:row.update(sha256='0'*64),True)
    mutate('matched progress row + explicit failure',lambda row:row.update(exit_code=3,execution_status='failed'),True)
    # change a declared certificate hash but not the dependent checker or file
    prod=next(row for row in json.loads((dirs[0]/'workspace.json').read_text())['checks'] if row['name']=='extremal_resonance')
    rec=json.loads((dirs[0]/'workspace.json').read_text());cert=dirs[0]/'checks'/Path(prod['declared_output_artifacts'][-1]['path']).relative_to(Path(rec['path_anchors']['logs']))
    orig=cert.read_bytes();cert.write_bytes(b'changed')
    try:
        try:f.verify(dirs)
        except ValueError as err:print('producer cert changed: REJECTED',err)
        else:raise AssertionError('changed producer cert passed')
    finally:cert.write_bytes(orig)
    # prove fixture restored and ordinary success
    f.verify(dirs);print('baseline fixtures restored; PASS')
finally:f.doCleanups()
