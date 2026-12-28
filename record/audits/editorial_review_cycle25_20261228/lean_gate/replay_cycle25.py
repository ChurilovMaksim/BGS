#!/usr/bin/env python3
"""Exact modular FourCut proof replay: source graph, hashes, independent arithmetic, Lean and optional Lake."""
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
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--lean',default='lean');p.add_argument('--lake',default='lake');p.add_argument('--static-only',action='store_true');p.add_argument('--lake-build',action='store_true');p.add_argument('--baseline-equivalent',default=None,help='Alternative commit with exact receipt baseline tree');a=p.parse_args()
    req(not(a.static_only and a.lake_build),'choose static only or actual Lake build')
    a.output.mkdir(parents=True,exist_ok=True);a.output=a.output.resolve()
    r=json.loads((H/'four-pair-modular-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=a.baseline_equivalent or r['baseline'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    old=show(r['old_path']);req(SHA(old)==r['old_sha256'],'old source bytes')
    for f,k in [('four-pair-modular.patch','patch_sha256'),('source_manifest.json','source_manifest_sha256'),('modules.json','modules_json_sha256'),('direct_replay.py','direct_replay_script_sha256'),('direct_replay.log','direct_replay_log_sha256'),('reduced_modular_replay.py','reduced_replay_script_sha256'),('reduced_modular_replay.log','reduced_replay_log_sha256')]:
        req(SHA((H/f).read_bytes())==r[k],f+' drift')
    req(SHA(show(r['math_source']))==r['math_source_sha256'],'math source drift')
    c=next(c for c in json.loads(show('record/claims.json'))['claims'] if c['id']==r['claim'])
    req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==r['claim_entry_sha256'],'claim drift')
    m=json.loads((H/'modules.json').read_text());sm=json.loads((H/'source_manifest.json').read_text());names=[m['core']]+m['certificates']+[m['root']]
    req(len(names)==r['compiler_module_count']==len(sm['modules'])==len(set(names)),'module count')
    root_source=show('formalization/Bgs.lean')
    req(SHA(root_source)==sm['baseline_root_import_sha256'] and b'import Bgs.FourCutKernel\n' in root_source,'baseline root import')
    old_files=set(git('ls-tree','-r','--name-only',h,'formalization/Bgs').decode().splitlines())
    seen=set()
    def visit(mod):
        if mod in seen:return
        seen.add(mod)
        for dep in sm['modules'][mod]['imports']:
            if dep.startswith('Bgs.'):visit(dep[4:])
    visit(m['root']);req(seen==set(names)==set(sm['reachable']),'active graph closure')
    with tempfile.TemporaryDirectory() as d:
        t=Path(d);out=t/r['old_path'];out.parent.mkdir(parents=True);out.write_bytes(old)
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(H/'four-pair-modular.patch')],cwd=t,capture_output=True,text=True)
        req(q.returncode==0,'patch failed: '+q.stdout+q.stderr)
        for mod in names:
            v=sm['modules'][mod];file=H/'Bgs'/(mod+'.lean');b=file.read_bytes()
            req(SHA(b)==v['sha256'] and len(b)==v['bytes'] and b==(t/v['path']).read_bytes(),mod+' source/patch drift')
            req((v['path'] in old_files)==v['preexisting']==(mod==m['root']),mod+' baseline path conflict')
            req(re.findall(r'^import (\S+)$',b.decode(),re.M)==v['imports'],mod+' import drift')
            req(not re.search(rb'\b(native_decide|sorry|admit)\b',b),mod+' unexpected trust token')
            dep=r['module_builds'][mod];log=(H/dep['log_path']).read_text()
            req(SHA(log.encode())==dep['sha256'] and 'LEAN_EXIT=0' in log and 'warning:' not in log and 'error:' not in log,mod+' archived compile failure')
            ax=axioms(log);req(ax==dep['actual_axioms'] and all(set(v)<=ORDINARY for v in ax.values()),mod+' archived axiom drift')
    core=(H/'Bgs/FourCutKernelCore.lean').read_bytes();root=(H/'Bgs/FourCutKernel.lean').read_bytes()
    new=stmts(core)|stmts(root)
    req(stmts(old)==r['unchanged_public_theorem_statements'] and all(new[k]==v for k,v in stmts(old).items()),'original public propositions')
    pair='/-- Exhaustive compressed two-transposition domain: 5 ≤ m ≤ 12. -/\ntheorem pairs_through_12 : through 12 false = ⟨3858, 560, true⟩ := by native_decide\n'.encode()
    req(core.split(b'-- Structural local fixed-point option certificate for the complete pair range.')[0]+root[root.index(b'#print axioms pairs_through_12'):]==old.replace(pair,b''),'original definitions/other proofs')
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'direct_replay.py')])
        req(SHA(got)==r['direct_replay_log_sha256'],'independent exact direct replay')
        got=subprocess.check_output([sys.executable,*flags,str(H/'reduced_modular_replay.py'),str(H/'Bgs'),str(H/'modules.json')])
        req(SHA(got)==r['reduced_replay_log_sha256'],'independent exact reduced replay')
    if 'minimal_lake' in r:
        lk=r['minimal_lake'];expected={}
        req(SHA((H/'lake-progress.log').read_bytes())==lk['serial_progress_log_sha256'],'Lake progress log drift')
        for mod in names:expected.update(r['module_builds'][mod]['actual_axioms'])
        for f,k in [('lakefile.toml','lakefile_sha256'),('lean-toolchain','lean_toolchain_sha256'),('Bgs.lean','minimal_root_sha256')]:
            req(SHA((H/'minimal_lake'/f).read_bytes())==lk[k],f+' minimal Lake source drift')
        for n,rec in lk['log_receipts'].items():
            log=(H/rec['log_path']).read_text()
            req(SHA(log.encode())==rec['sha256'] and 'LAKE_EXIT=0' in log and 'warning:' not in log and 'error:' not in log,n+' archived Lake failure')
            ax=axioms(log)
            req(all(k in expected and v==expected[k] for k,v in ax.items()),n+' archived Lake trust drift')
            needed=expected if n=='FULL_DEFAULT' else r['module_builds'][n]['actual_axioms']
            req(all(ax.get(k)==v for k,v in needed.items()),n+' missing Lake axiom disclosure')
    if not a.static_only:
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong compiler')
        work=a.output/'lean';work.mkdir(exist_ok=True)
        shutil.copytree(H/'Bgs',work/'Bgs',dirs_exist_ok=True)
        env=os.environ.copy();env['LEAN_PATH']=str(work)
        for mod in names:
            q=subprocess.run([a.lean,'-t','0','-M','3400','-j','1','-o','Bgs/'+mod+'.olean','Bgs/'+mod+'.lean'],cwd=work,env=env,capture_output=True,text=True,timeout=180)
            log=q.stdout+q.stderr;(a.output/(mod+'.log')).write_text(log)
            req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,mod+' Lean failure')
            req(axioms(log)==r['module_builds'][mod]['actual_axioms'],mod+' fresh axiom disclosures drift')
        if a.lake_build:
            req('minimal_lake' in r,'minimal Lake archive not available')
            lv=subprocess.check_output([a.lake,'--version'],text=True)
            req('5.0.0-src+819816b' in lv and '4.33.1' in lv,'wrong Lake')
            work=a.output/'lake';work.mkdir(exist_ok=True)
            shutil.copytree(H/'Bgs',work/'Bgs',dirs_exist_ok=True)
            for f in ['lakefile.toml','lean-toolchain','Bgs.lean']:shutil.copyfile(H/'minimal_lake'/f,work/f)
            env=os.environ.copy();env.pop('LEAN_PATH',None)
            lp=shutil.which(a.lean);req(lp is not None,'Lean path')
            env['PATH']=str(Path(lp).resolve().parent)+os.pathsep+env.get('PATH','')
            for mod in names+['FULL_DEFAULT']:
                q=subprocess.run([a.lake,'--wfail','build']+(['+Bgs.'+mod] if mod!='FULL_DEFAULT' else []),cwd=work,env=env,capture_output=True,text=True,timeout=240)
                log=q.stdout+q.stderr;(a.output/('lake-'+mod+'.log')).write_text(log)
                req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,mod+' fresh Lake failure')
                ax=axioms(log)
                req(all(k in expected and v==expected[k] for k,v in ax.items()),mod+' fresh Lake trust drift')
                needed=expected if mod=='FULL_DEFAULT' else r['module_builds'][mod]['actual_axioms']
                req(all(ax.get(k)==v for k,v in needed.items()),mod+' missing fresh Lake disclosure')
    print('PASS all 21 exact reachable modules, 4 unchanged original theorem statements/other proofs, patch/source/claim/artifact hashes, independent direct/reduced normal/-O'+(' (static only)' if a.static_only else ', complete pinned Lean'+(' and serial minimal Lake' if a.lake_build else '')+' ordinary-axiom replay'))
if __name__=='__main__':main()
