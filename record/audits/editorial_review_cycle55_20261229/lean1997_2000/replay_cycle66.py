#!/usr/bin/env python3
"""Exact finite theorem/source-bound replay. Native analytic scope remains separate."""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
ORDINARY={'propext','Classical.choice','Quot.sound'}

def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def stmts(b):
    s=b.decode() if isinstance(b,bytes) else b
    return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem (\w+)\s*[\s\S]*?(?=:=)',s,re.M)}
def axioms(s):
    return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--formalization',type=Path,default=None)
    p.add_argument('--reviewed-root',type=Path,default=None,
        help='Optional exact working tree after current reviewed sources, to confirm current revised source hashes.')
    p.add_argument('--lean',default='lean');p.add_argument('--lake',default='lake')
    p.add_argument('--static-only',action='store_true')
    p.add_argument('--baseline-equivalent',default=None)
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);a.output=a.output.resolve()
    r=json.loads((H/'congruence-cubic-weighted-echo-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=a.baseline_equivalent or r['baseline'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    for field in ('math_sources','additional_baseline_sources','baseline_project_config'):
        for f,v in r[field].items():req(SHA(show(f))==v,f+' baseline source drift')
    req(SHA(show(r['baseline_root_import_path']))==r['baseline_root_import_sha256'],'root baseline')
    req(r['required_root_import'].encode() not in show(r['baseline_root_import_path']).splitlines(),'new import already present')
    req(r['new_path'] not in git('ls-tree','-r','--name-only',h,'formalization/Bgs').decode().splitlines(),'new module collision')
    for claim,digest in r['claim_entries'].items():
        c=next(c for c in json.loads(show('record/claims.json'))['claims'] if c['id']==claim)
        req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==digest,claim+' drift')
    if a.reviewed_root:
        for f,v in r['reviewed_current_sources'].items():
            actual=SHA((a.reviewed_root/f).read_bytes())
            req(actual in {v,r['allowed_pending_source_baselines'].get(f,v)},f+' reviewed source drift')
    prov=json.loads((H/'review-provenance.json').read_text())
    observed={f:v for x in prov['reviews'].values() for f,v in x['matching_reviewed_primary_sources'].items()}
    companions=json.loads((H/'companion-reviewed-scope.json').read_text())
    req(companions['baseline']==r['baseline'],'companion baseline')
    req(SHA((H/'companion-reviewed-source.patch').read_bytes())==companions['patch_sha256'],'companion patch')
    with tempfile.TemporaryDirectory() as d:
        for f,v in companions['source_hashes'].items():
            req(SHA(show(f))==v['baseline'],'companion baseline source drift')
            pp=Path(d)/f;pp.parent.mkdir(parents=True,exist_ok=True);pp.write_bytes(show(f))
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(H/'companion-reviewed-source.patch')],cwd=d,capture_output=True,text=True)
        req(q.returncode==0,'companion reviewed patch')
        for f,v in companions['source_hashes'].items():
            req(SHA((Path(d)/f).read_bytes())==v['reviewed_target'],'companion reviewed target drift')
            req(v['observed_current'] in {v['baseline'],v['reviewed_target']},'companion observed target or pending baseline')
            observed[f]=v['reviewed_target']
    req(observed==r['reviewed_current_sources'],'reviewed primary and companion sources provenance')
    src=(H/'CongruenceCubicWeightedEchoConstituents.lean').read_bytes()
    req(SHA(src)==r['new_sha256'] and len(src)==r['new_bytes'],'source drift')
    req(stmts(src)==r['theorem_statement_sha256'],'exact theorem statements')
    req(not re.search(rb'\b(native_decide|sorry|admit)\b',src),'unexpected trust token')
    req(re.findall(r'^import (\S+)$',src.decode(),re.M)==list(r['mathlib_direct_imports']),'direct imports')
    for f,v in r['artifact_sha256'].items():req(SHA((H/f).read_bytes())==v,f+' artifact drift')
    with tempfile.TemporaryDirectory() as d:
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(H/'congruence-cubic-weighted-echo.patch')],cwd=d,capture_output=True,text=True)
        req(q.returncode==0 and (Path(d)/r['new_path']).read_bytes()==src,'source-only patch')
    archived=(H/'Module.log').read_text();ilog=(H/'ImportCheck.log').read_text()
    req('LEAN_EXIT=0' in archived and 'warning:' not in archived and 'error:' not in archived,'archived module')
    ax=axioms(archived)
    req(len(ax)==25 and ax==r['actual_axioms_by_declaration'] and all(set(v)<=ORDINARY for v in ax.values()),'ordinary axioms')
    mapping=json.loads((H/'named_constituents.json').read_text())
    req(len(mapping)==len(ax) and {v['declaration'] for v in mapping}==set(ax),'named mapping coverage')
    for v in mapping:
        req(v['claim'] in r['claim_entries'] and v['source'] in r['math_sources'] and v['source_statement_sha256']==r['theorem_statement_sha256'][v['declaration'].rsplit('.',1)[1]] and v['axioms']==ax[v['declaration']],'named mapping drift')
    req('LEAN_EXIT=0' in ilog and 'error:' not in ilog and 'warning:' not in ilog and axioms(ilog)==r['import_axioms'],'archived import')
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'independent_congruence_cubic_weighted_echo.py')])
        req(SHA(got)==r['artifact_sha256']['independent.log'],'independent exact replay')
    if not a.static_only:
        work=(a.formalization or a.repo/'formalization').resolve()
        for f,v in r['baseline_project_config'].items():req(SHA((work/Path(f).name).read_bytes())==v,f+' work config drift')
        ml=work/'.lake/packages/mathlib'
        req(subprocess.check_output(['git','-C',str(ml),'rev-parse','HEAD'],text=True).strip()==r['mathlib_rev'],'Mathlib revision')
        for mod,v in r['mathlib_direct_imports'].items():req(SHA((ml/v['source_path']).read_bytes())==v['source_sha256'],mod+' Mathlib source')
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and r['lean_commit'] in ver,'wrong Lean version')
        lv=subprocess.check_output([a.lake,'--version'],text=True);req('5.0.0-src+819816b' in lv,'wrong Lake version')
        lp=shutil.which(a.lean);req(lp is not None,'Lean path')
        env=os.environ.copy();env['PATH']=str(Path(lp).resolve().parent)+os.pathsep+env.get('PATH','')
        modroot=a.output/'module';modpath=modroot/'Bgs/CongruenceCubicWeightedEchoConstituents.lean';modpath.parent.mkdir(parents=True,exist_ok=True);modpath.write_bytes(src)
        q=subprocess.run([a.lake,'env','lean','--root='+str(modroot),'-o',str(modpath.with_suffix('.olean')),str(modpath)],cwd=work,env=env,capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'Module.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log and axioms(log)==ax,'fresh module/axioms')
        ic=a.output/'ImportCheck.lean';ic.write_bytes((H/'ImportCheck.lean').read_bytes())
        q=subprocess.run([a.lake,'env','sh','-c','LEAN_PATH="$1:$LEAN_PATH" lean "$2"','sh',str(modroot),str(ic)],cwd=work,env=env,capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'ImportCheck.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log and axioms(log)==axioms(ilog),'fresh module import')
    print('PASS exact TRACE1997–2000 source/claim baseline, 25 named finite declarations, ordinary axioms, exact normal/-O'+(' (static only)' if a.static_only else ', fresh pinned module/import')+(', reviewed source revisions' if a.reviewed_root else ''))
if __name__=='__main__':main()
