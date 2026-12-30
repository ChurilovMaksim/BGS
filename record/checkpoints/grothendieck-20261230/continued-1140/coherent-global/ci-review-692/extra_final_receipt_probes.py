"""Independent exact post-hardening checks for preflight, momentum and explicit replay gates."""
from pathlib import Path
import sys,json,importlib.util,contextlib,io
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[2]/'dimension-global/ci-reconcile-692/candidate'
TEST=ROOT/'computations/maintenance/tests/test_workspace_sharding.py'
spec=importlib.util.spec_from_file_location('fixture',TEST)
t=importlib.util.module_from_spec(spec);spec.loader.exec_module(t)
f=t.ShardedWorkspaceTest('test_complete_plan_and_real_dispatcher_shards');f.setUp()

def rejects(name,fn):
    try:fn()
    except (ValueError,SystemExit,KeyError,TypeError) as err:print(f'{name}: REJECTED ({type(err).__name__}: {err})')
    else:raise AssertionError(name+' accepted')

def explicit_call(argv):
    with patch.object(t.runner,'ROOT',f.root),patch.object(sys,'argv',argv):t.explicit.main()

def assemble_call(argv):
    with patch.object(t.runner,'ROOT',f.root),patch.object(sys,'argv',argv),contextlib.redirect_stdout(io.StringIO()):t.assemble.main()

try:
    start=f.external/'preflight.json'
    explicit_call(['explicit','--start',str(start)])
    check=['explicit','--start',str(start),'--check-source'];explicit_call(check)
    q=f.root/'requirements.txt';orig=q.read_bytes();q.write_bytes(orig+b'bad')
    try:rejects('preflight tracked change',lambda:explicit_call(check))
    finally:q.write_bytes(orig)
    q=f.root/'unexpected';q.write_text('bad')
    try:rejects('preflight unexpected untracked file',lambda:explicit_call(check))
    finally:q.unlink()
    explicit_call(check)
    dirs=f.run_shards();f.verify(dirs)
    si,j=next((i,j)for i,d in enumerate(dirs)for j,row in enumerate(json.loads((d/'workspace.json').read_text())['checks'])if row['name']==t.runner.MOMENTUM_REPLAY)
    p=dirs[si]/'workspace.json';orig=p.read_bytes();rec=json.loads(orig);anchors=rec['path_anchors']
    progress=dirs[si]/'checks'/Path(rec['progress_receipt']).relative_to(Path(anchors['logs']));origprog=progress.read_bytes()
    row=rec['checks'][j];row['output_artifact']=str(Path(anchors['logs'])/(row['name']+'.log'));row['output_artifact_sha256']=t.sharding.file_hash(dirs[si]/'checks'/(row['name']+'.log'))
    row['declared_output_artifacts'][-1]={'path':row['output_artifact'],'sha256':row['output_artifact_sha256'],'bytes':(dirs[si]/'checks'/(row['name']+'.log')).stat().st_size}
    events=[json.loads(line)for line in origprog.decode().splitlines()];next(e for e in events if e.get('event')=='check_completed' and e.get('index')==j)['row']=row
    progress.write_text(''.join(json.dumps(e)+'\n'for e in events));rec['progress_receipt_sha256']=t.sharding.file_hash(progress);p.write_text(json.dumps(rec))
    try:rejects('momentum substituted output path with internally matching receipt/hash',lambda:f.verify(dirs))
    finally:p.write_bytes(orig);progress.write_bytes(origprog)
    f.verify(dirs)
    download=f.external/'explicit-download';download.mkdir();logs=download/'checks';logs.mkdir();emitted=logs/'one.txt';emitted.write_text('ok')
    supplement=download/'fixed-map-replay'/'verification.json';supplement.parent.mkdir();supplement.write_text('fixture supplement')
    before=f.external/'before.json';finish=download/'explicit-replay-receipt.json'
    explicit_call(['explicit','--start',str(before)])
    explicit_call(['explicit','--start',str(before),'--finish',str(finish),'--logs',str(logs),'--supplement',str(supplement)])
    with patch.object(t.runner,'ROOT',f.root):manifest=t.runner.source_manifest()
    merged=f.external/'merged';merged.mkdir();workspace=f.external/'incoming-workspace.json';workspace.write_text(json.dumps({'input_commit':f.commit,'source_manifest':manifest,'selection':'complete Python/C++ surface','total':1,'passed':1,'artifact_file_sha256':{}}));finalsup=f.external/'fixed-map-replay'/'verification.json'
    argv=['assemble','--download',str(download),'--logs',str(merged),'--supplement',str(finalsup),'--workspace',str(workspace),'--expected-commit',f.commit]
    orig=finish.read_bytes();data=json.loads(orig);data['logs']={};old=emitted.read_bytes();emitted.unlink();finish.write_text(json.dumps(data))
    try:rejects('self-consistent empty explicit logs',lambda:assemble_call(argv))
    finally:emitted.write_bytes(old);finish.write_bytes(orig)
    data=json.loads(orig);old=supplement.read_bytes();supplement.write_bytes(b'');data['supplement_sha256']=t.sharding.file_hash(supplement);finish.write_text(json.dumps(data))
    try:rejects('self-consistent empty supplement',lambda:assemble_call(argv))
    finally:supplement.write_bytes(old);finish.write_bytes(orig)
    assemble_call(argv);assert (merged/'_explicit_replays/one.txt').read_text()=='ok';print('restored explicit artifact PASS')
finally:f.doCleanups()
