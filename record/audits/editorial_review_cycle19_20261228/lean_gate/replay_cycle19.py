#!/usr/bin/env python3
"""Verify chained exact source artifacts and optionally replay pinned compiler."""
import argparse,hashlib,json,re,subprocess,sys,tempfile
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def stmts(s):
    return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem (\w+)\s*[\s\S]*?(?=:= by)',s,re.M)}
def axioms(s):
    return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def apply_patch(src_bytes,path):
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);f=root/'formalization/Bgs/TorusLevelSets.lean';f.parent.mkdir(parents=True);f.write_bytes(src_bytes)
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(path)],cwd=root,capture_output=True,text=True)
        req(q.returncode==0,'patch failed '+q.stdout+q.stderr)
        return f.read_bytes()
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--lean',default='lean');p.add_argument('--static-only',action='store_true');p.add_argument('--preimage-ref');a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    r=json.loads((H/'torus-orbit-count-kernel-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=r['baseline_anchor'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['anchor_tree'],'anchor tree')
    chain=r['preimage_chain'];anchor=show(r['path'])
    req(SHA(anchor)==chain['anchor_file_sha256'],'anchor bytes')
    pp=H/'preimage/torus-level-count-kernel.patch';pr=H/'preimage/torus-level-count-kernel-receipt.json'
    req(SHA(pp.read_bytes())==chain['prior_patch_sha256'] and SHA(pr.read_bytes())==chain['prior_receipt_sha256'],'prior artifact chain')
    old=(H/'preimage/TorusLevelSets.lean').read_bytes()
    req(old==apply_patch(anchor,pp) and SHA(old)==chain['approved_preimage_sha256']==r['old_sha256'],'approved preimage')
    req(git('rev-parse',r['baseline']+'^{tree}').decode().strip()==r['tree'],'integrated baseline tree')
    req(git('show',r['baseline']+':'+r['path'])==old,'integrated exact Git preimage mismatch')
    if a.preimage_ref:
        req(git('show',a.preimage_ref+':'+r['path'])==old,'provided exact Git preimage mismatch')
    src=H/'TorusLevelSets.lean';new=src.read_bytes()
    req(SHA(new)==r['new_sha256'] and new==apply_patch(old,H/'torus-orbit-count-kernel.patch'),'candidate bytes/patch')
    oldp=old.decode().replace('  here. Large finite evaluations use native_decide.','  here. The finite certificates combine kernel-checked arithmetic\n  with structural proofs of the level-set bijection and orbit partition.').replace('theorem nonzero_level_orbit_count : nonzeroOrbitCountUniform = true := by\n  native_decide\n\n','').split('#print axioms nonzero_level_cardinality')[0]
    newp=new.decode().split('private theorem iter_add')[0]
    req(oldp==newp,'original declarations/proof drift')
    req(stmts(old.decode())==stmts(new.decode())==r['unchanged_public_theorem_statements'],'public propositions')
    show_baseline=lambda f:git('show',r['baseline']+':'+f)
    req(SHA(show_baseline(r['math_source']))==r['math_source_sha256'],'math source')
    c=next(c for c in json.loads(show_baseline('record/claims.json'))['claims'] if c['id']==r['claim'])
    req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==r['claim_entry_sha256'],'claim drift')
    for f,k in [('torus-orbit-count-kernel.patch','patch_sha256'),('TorusOrbitFinal.log','compiler_log_sha256'),('torus_orbit_replay.py','independent_replay_script_sha256'),('torus-orbit-replay.log','independent_replay_log_sha256')]:
        req(SHA((H/f).read_bytes())==r[k],f+' drift')
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'torus_orbit_replay.py')])
        req(SHA(got)==r['independent_replay_log_sha256'],'independent exact replay')
    if not a.static_only:
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong compiler')
        q=subprocess.run([a.lean,'-t','0','-M','3500','-j','1',str(src)],capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'TorusLevelSets.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'Lean failure')
        req(axioms(log)==r['actual_axioms_by_declaration'],'axiom disclosures drift')
    print('PASS exact chained preimage, six propositions, source/claim/artifact hashes and independent orbit partition replay normal/-O'+(' (static only)' if a.static_only else ', complete Lean and axiom replay'))
if __name__=='__main__':main()
