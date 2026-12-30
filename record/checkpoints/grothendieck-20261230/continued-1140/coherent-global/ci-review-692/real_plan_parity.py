"""Capture OLD actual dispatch arguments without executing scientific checks; compare new plan."""
from pathlib import Path
import sys, subprocess, tempfile, importlib.util, json, hashlib, collections, contextlib, io
from unittest.mock import patch
BASE='080d942c834322ea67446297c01374b32a553055'
POC='267798f1597e7d7e01f0d7ead50cb49ff204704d'
repo=Path(__file__).resolve().parents[2]/'dimension-global/ci-reconcile-692/candidate'
actual=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
assert actual==POC,actual
sys.path.insert(0,str(repo/'computations/maintenance'))
import verify_workspace as new

def load(name,p):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);m.ROOT=repo;return m

def normalize(cmd, anchors):
    out=[]
    for arg in cmd:
        if arg==anchors['PYTHON']:out.append('$PYTHON');continue
        p=Path(arg)
        found=None
        if p.is_absolute():
            for k,v in sorted(((k,Path(v))for k,v in anchors.items() if k!='PYTHON'),key=lambda kv:-len(str(kv[1]))):
                if p==v or p.is_relative_to(v):
                    rel=p.relative_to(v)
                    found='$'+k+('' if str(rel)=='.' else '/'+rel.as_posix());break
        out.append(found if found is not None else arg)
    return out

def entry(item,producer,anchors):
    name,cmd,source=item
    return {'name':name,'source':source.relative_to(repo).as_posix(),'command':normalize(cmd,anchors),'producer':producer}

with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp);oldfile=tmp/'baseline_verify_workspace.py'
    oldfile.write_bytes(subprocess.check_output(['git','-C',str(repo),'show',BASE+':computations/maintenance/verify_workspace.py']))
    old=load('baseline',oldfile);primary=[];deps=[]
    def capture_primary(items,*_):primary.extend(items);return []
    def capture_dependent(item,producer,artifact,*_):deps.append((item,producer,artifact));return {'name':item[0],'exit_code':0}
    oldlogs=tmp/'oldlogs';oldbuild=tmp/'old-build';oldreceipt=tmp/'old-workspace.json'
    argv=['old','--build',str(oldbuild),'--logs',str(oldlogs),'--output',str(oldreceipt)]
    with patch.object(sys,'argv',argv),patch.object(old,'collect_checks',capture_primary),patch.object(old,'dependent_replay',capture_dependent),patch.object(old,'validate_versions',return_value=[]),contextlib.redirect_stdout(io.StringIO()):old.main()
    oldcert=Path(json.loads(oldreceipt.read_text())['certificate_directory'])
    anchors={'ROOT':str(repo),'BUILD':str(oldbuild),'LOGS':str(oldlogs),'CERTIFICATES':str(oldcert),'PYTHON':sys.executable}
    expected=[entry(i,None,anchors)for i in primary]+[entry(i,p,anchors)for i,p,a in deps]
    for n in (1,2):
        newlogs=tmp/f'newlogs{n}';newbuild=tmp/f'new-build{n}';newplan=tmp/f'new-plan{n}.json'
        argv=['new','--build',str(newbuild),'--logs',str(newlogs),'--output',str(newplan),'--plan-only']
        with patch.object(sys,'argv',argv),contextlib.redirect_stdout(io.StringIO()):new.main()
        plan=json.loads(newplan.read_text())
        assert plan['plan']==expected
        assert plan['complete_plan_sha256']==hashlib.sha256(json.dumps(expected,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    from workspace_sharding import owner
    names=[e['name'] for e in expected];assert len(names)==len(set(names))
    counts=collections.Counter(owner(e['name'],8,e['producer']) for e in expected)
    for e in expected:
        if e['producer']:
            assert owner(e['name'],8,e['producer'])==owner(e['producer'],8)
    print('Old actual dispatcher calls captured:',len(primary),'primary +',len(deps),'dependencies; new plan exact match across two different absolute path anchor sets.')
    print('Plan hash',plan['complete_plan_sha256'],'counts',dict(sorted(counts.items())))
    print('Independent old command capture did NOT execute scientific commands.')
