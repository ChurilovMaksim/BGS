#!/usr/bin/env python3
"""Exact source/patch/claim verification, independent Leibniz replay, optional pinned build."""
import argparse,gzip,hashlib,json,re,subprocess,sys,tempfile,os
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def stmts(s):
    return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem (\w+)\s*[\s\S]*?(?=:= by)',s,re.M)}
def axioms(s):
    return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def artifact_bytes(path):
    return path.read_bytes() if path.is_file() else gzip.decompress(path.with_name(path.name+".gz").read_bytes())
def patched_bytes(src_bytes,path):
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);out=root/'formalization/Bgs/EdgeFunctionalCalculusArithmetic.lean';out.parent.mkdir(parents=True);out.write_bytes(src_bytes)
        q=subprocess.run(['patch','--batch','--forward','-p1'],cwd=root,input=artifact_bytes(path),capture_output=True)
        req(q.returncode==0,'patch failed: '+(q.stdout+q.stderr).decode(errors='replace'))
        return out.read_bytes()
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--lean',default='lean');p.add_argument('--static-only',action='store_true');p.add_argument('--baseline-equivalent',default=None,help='Alternative commit with exactly the receipt baseline tree (e.g. public merge)');a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True);a.output=a.output.resolve()
    r=json.loads((H/'edge-exterior-kernel-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=a.baseline_equivalent or r['baseline'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    src=H/'EdgeFunctionalCalculusArithmetic.lean';old=show(r['path']);new=src.read_bytes()
    req(SHA(old)==r['old_sha256'] and SHA(new)==r['new_sha256'],'source bytes')
    req(new==patched_bytes(old,H/'edge-exterior-kernel.patch'),'patch application drift')
    req(stmts(old.decode())==stmts(new.decode())==r['unchanged_public_theorem_statements'],'public propositions')
    old_no=old.replace(b'theorem scaled_exterior : exterior = (detNum,0) := by native_decide\n',b'')
    before,after=new.split(b'-- Staged signed-subset determinant certificate;',1)
    req(before+after[after.index(b'#print axioms pell_norm'):]==old_no,'original definitions or other proofs drift')
    req(SHA(show(r['math_source']))==r['math_source_sha256'],'math source')
    c=next(c for c in json.loads(show('record/claims.json'))['claims'] if c['id']==r['claim'])
    req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==r['claim_entry_sha256'],'claim drift')
    dep=r['imported_project_dependency'];dbytes=show(dep['path'])
    req(SHA(dbytes)==dep['source_sha256'],'project dependency drift')
    for f,k in [('edge-exterior-kernel.patch','patch_sha256'),('EdgeExteriorFinal.log','compiler_log_sha256'),('independent.py','independent_replay_script_sha256'),('independent.log','independent_replay_log_sha256')]:
        req(SHA(artifact_bytes(H/f))==r[k],f+' drift')
    req(axioms((H/'EdgeExteriorFinal.log').read_text())==r['actual_axioms_by_declaration'],'archived axiom disclosures')
    orig=a.output/'EdgeFunctionalCalculusArithmetic.orig.lean';orig.write_bytes(old)
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'independent.py'),str(orig),str(src)])
        req(SHA(got)==r['independent_replay_log_sha256'],'independent exact replay')
    if not a.static_only:
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong compiler')
        deps=a.output/'deps';dpath=deps/'Bgs/PrimitiveEdgeFourierVariance.lean';dpath.parent.mkdir(parents=True,exist_ok=True);dpath.write_bytes(dbytes)
        q=subprocess.run([a.lean,'-t','0','-M','2400','-j','1','-o','Bgs/PrimitiveEdgeFourierVariance.olean','Bgs/PrimitiveEdgeFourierVariance.lean'],cwd=deps,capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'PrimitiveEdgeFourierVariance.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'dependency Lean failure')
        env=os.environ.copy();env['LEAN_PATH']=str(deps)
        q=subprocess.run([a.lean,'-t','0','-M','3400','-j','1',str(src)],env=env,capture_output=True,text=True,timeout=420)
        log=q.stdout+q.stderr;(a.output/'EdgeFunctionalCalculusArithmetic.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'Lean failure')
        req(axioms(log)==r['actual_axioms_by_declaration'],'axiom disclosures drift')
    print('PASS exact 5 statements, all other definitions/proofs byte-identical, source/claim/dependency/artifact hashes and all 256 independent Leibniz minors normal/-O'+(' (static only)' if a.static_only else ', complete Lean and axiom replay'))
if __name__=='__main__':main()
