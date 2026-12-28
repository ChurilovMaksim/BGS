#!/usr/bin/env python3
"""Exact source/claim/semantic receipt and optional pinned Mathlib compiler replay."""
import argparse,hashlib,json,re,subprocess,sys,tempfile,os,shutil
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
ORDINARY={'propext','Classical.choice','Quot.sound'}
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def stmts(s):
    if isinstance(s,bytes):s=s.decode()
    return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem (\w+)\s*[\s\S]*?(?=:= by)',s,re.M)}
def axioms(s):
    return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--formalization',type=Path,default=None,help='Workspace with exact pinned project config and cached Mathlib; defaults to repo/formalization')
    p.add_argument('--lean',default='lean');p.add_argument('--lake',default='lake')
    p.add_argument('--static-only',action='store_true')
    p.add_argument('--baseline-equivalent',default=None,help='Alternative commit with exact receipt baseline tree')
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);a.output=a.output.resolve()
    r=json.loads((H/'directional-compression-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=a.baseline_equivalent or r['baseline'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    for f,v in r['math_sources'].items():req(SHA(show(f))==v,f+' source theorem text drift')
    for f,v in r['additional_baseline_sources'].items():req(SHA(show(f))==v,f+' source drift')
    req(SHA(show(r['baseline_root_import_path']))==r['baseline_root_import_sha256'],'root import baseline')
    req(r['required_root_import'].encode() not in show(r['baseline_root_import_path']),'claimed new root import already present')
    req(r['new_path'] not in git('ls-tree','-r','--name-only',h,'formalization/Bgs').decode().splitlines(),'new module collides with baseline')
    for f,v in r['baseline_project_config'].items():req(SHA(show(f))==v,f+' baseline config drift')
    for claim,digest in r['claim_entries'].items():
        c=next(c for c in json.loads(show('record/claims.json'))['claims'] if c['id']==claim)
        req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==digest,claim+' drift')
    src=(H/'DirectionalCompression.lean').read_bytes()
    req(SHA(src)==r['new_sha256'] and len(src)==r['new_bytes'],'new source drift')
    req(stmts(src)==r['theorem_statement_sha256'],'exact theorem headers drift')
    req(not re.search(rb'\b(native_decide|sorry|admit)\b',src),'unexpected trust token')
    req(re.findall(r'^import (\S+)$',src.decode(),re.M)==list(r['mathlib_direct_imports']),'direct import list')
    for f,k in [('directional-compression.patch','source_addition_patch_sha256'),('Module.log','compiler_log_sha256'),('ImportCheck.lean','import_check_source_sha256'),('ImportCheck.log','import_check_log_sha256'),('named_constituents.json','named_constituent_mapping_sha256'),('independent_directional.py','independent_replay_script_sha256'),('independent_directional.log','independent_replay_log_sha256')]:
        req(SHA((H/f).read_bytes())==r[k],f+' artifact drift')
    with tempfile.TemporaryDirectory() as d:
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(H/'directional-compression.patch')],cwd=d,capture_output=True,text=True)
        req(q.returncode==0 and (Path(d)/r['new_path']).read_bytes()==src,'source-only patch drift')
    archived=(H/'Module.log').read_text()
    req('LEAN_EXIT=0' in archived and 'warning:' not in archived and 'error:' not in archived,'archived compile status')
    ax=axioms(archived);req(ax==r['actual_axioms_by_declaration'] and all(set(v)<=ORDINARY for v in ax.values()),'archived compiler axiom disclosures')
    mapping=json.loads((H/'named_constituents.json').read_text())
    req(len(mapping)==len(ax) and {v['declaration'] for v in mapping}==set(ax),'constituent coverage')
    for v in mapping:
        req(v['claim'] in r['claim_entries'] and set(v['claims'])<=set(r['claim_entries']) and v['source_statement_sha256']==r['theorem_statement_sha256'][v['declaration'].rsplit('.',1)[1]] and v['axioms']==ax[v['declaration']],'constituent drift')
    ilog=(H/'ImportCheck.log').read_text()
    req('LEAN_EXIT=0' in ilog and 'error:' not in ilog and 'warning:' not in ilog and axioms(ilog)==r['import_axioms'],'archived import check')
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'independent_directional.py')])
        req(SHA(got)==r['independent_replay_log_sha256'],'independent exact/diagnostic replay')
    if not a.static_only:
        work=(a.formalization or (a.repo/'formalization')).resolve()
        for f,v in r['baseline_project_config'].items():
            req(SHA((work/Path(f).name).read_bytes())==v,f+' work config drift')
        mathlib=work/'.lake/packages/mathlib'
        req(subprocess.check_output(['git','-C',str(mathlib),'rev-parse','HEAD'],text=True).strip()==r['mathlib_rev'],'Mathlib revision')
        for mod,v in r['mathlib_direct_imports'].items():
            req(SHA((mathlib/v['source_path']).read_bytes())==v['source_sha256'],mod+' Mathlib source drift')
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong Lean version')
        lv=subprocess.check_output([a.lake,'--version'],text=True)
        req('5.0.0-src+819816b' in lv and '4.33.1' in lv,'wrong Lake')
        lp=shutil.which(a.lean);req(lp is not None,'Lean path')
        env=os.environ.copy();env['PATH']=str(Path(lp).resolve().parent)+os.pathsep+env.get('PATH','')
        modroot=a.output/'module';modpath=modroot/'Bgs/DirectionalCompression.lean';modpath.parent.mkdir(parents=True,exist_ok=True);modpath.write_bytes(src)
        q=subprocess.run([a.lake,'env','lean','--root='+str(modroot),'-o',str(modpath.with_suffix('.olean')),str(modpath)],cwd=work,env=env,capture_output=True,text=True,timeout=180)
        log=q.stdout+q.stderr;(a.output/'Module.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log and axioms(log)==ax,'fresh module compilation/axioms')
        ic=a.output/'ImportCheck.lean';ic.write_bytes((H/'ImportCheck.lean').read_bytes())
        q=subprocess.run([a.lake,'env','sh','-c','LEAN_PATH="$1:$LEAN_PATH" lean "$2"','sh',str(modroot),str(ic)],cwd=work,env=env,capture_output=True,text=True,timeout=180)
        log=q.stdout+q.stderr;(a.output/'ImportCheck.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log and axioms(log)==axioms(ilog),'fresh module import')
    print('PASS exact TRACE1839/1840 baseline/sources/claims and 49 named directional-compression constituent statements, Mathlib config binding, ordinary axiom receipts, independent exact/diagnostic normal/-O'+(' (static only; new root import required for integration)' if a.static_only else ', actual pinned Mathlib module and import replay'))
if __name__=='__main__':main()
