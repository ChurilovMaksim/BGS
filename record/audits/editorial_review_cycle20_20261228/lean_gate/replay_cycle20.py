#!/usr/bin/env python3
"""Verify exact source-bound finite theorem and optional pinned compiler."""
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
def patched_bytes(src_bytes,path):
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);out=root/'formalization/Bgs/PairKeyFourthMoment.lean';out.parent.mkdir(parents=True);out.write_bytes(src_bytes)
        q=subprocess.run(['patch','--batch','--forward','-p1','-i',str(path)],cwd=root,capture_output=True,text=True)
        req(q.returncode==0,'patch failed: '+q.stdout+q.stderr)
        return out.read_bytes()
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--lean',default='lean');p.add_argument('--static-only',action='store_true');a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    r=json.loads((H/'pair-count-coset-kernel-receipt.json').read_text())
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    h=r['baseline'];show=lambda f:git('show',h+':'+f)
    req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    src=H/'PairKeyFourthMoment.lean';old=show(r['path']);new=src.read_bytes()
    req(SHA(old)==r['old_sha256'] and SHA(new)==r['new_sha256'],'source bytes')
    req(new==patched_bytes(old,H/'pair-count-coset-kernel.patch'),'patch application drift')
    req(new.startswith(old.split(b'theorem coupled_constraint_count')[0]),'prior definitions/proof drift')
    req(stmts(old.decode())==stmts(new.decode())==r['unchanged_public_theorem_statements'],'public propositions')
    req(SHA(show(r['math_source']))==r['math_source_sha256'],'math source')
    c=next(c for c in json.loads(show('record/claims.json'))['claims'] if c['id']==r['claim'])
    req(SHA(json.dumps(c,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==r['claim_entry_sha256'],'claim drift')
    for f,k in [('pair-count-coset-kernel.patch','patch_sha256'),('PairCountFinal.log','compiler_log_sha256'),('pair_count_replay.py','independent_replay_script_sha256'),('pair-count-replay.log','independent_replay_log_sha256')]:
        req(SHA((H/f).read_bytes())==r[k],f+' drift')
    for flags in ([],['-O']):
        got=subprocess.check_output([sys.executable,*flags,str(H/'pair_count_replay.py'),str(src)])
        req(SHA(got)==r['independent_replay_log_sha256'],'independent exact replay')
    if not a.static_only:
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong compiler')
        q=subprocess.run([a.lean,'-t','0','-M','3500','-j','1',str(src)],capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'PairKeyFourthMoment.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'Lean failure')
        req(axioms(log)==r['actual_axioms_by_declaration'],'axiom disclosures drift')
    print('PASS exact 3 statements, source/claim/artifact hashes and independent original-pair/class replay normal/-O'+(' (static only)' if a.static_only else ', complete Lean and axiom replay'))
if __name__=='__main__':main()
