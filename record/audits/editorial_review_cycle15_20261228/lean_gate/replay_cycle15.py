#!/usr/bin/env python3
"""Verify source-bound exact artifacts and optionally re-run pinned Lean. No repo writes."""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def statements(s):
    return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem (\w+)\s*[^:]*?:.*?(?=:= by)',s,re.M|re.S)}
def axioms(s):
    return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')]
            for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--lean',default='lean')
    p.add_argument('--static-only',action='store_true')
    a=p.parse_args()
    a.output.mkdir(exist_ok=True,parents=True)
    git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args])
    r=json.loads((H/'pell-key-buckets-kernel-receipt.json').read_text())
    h=r['baseline'];req(git('rev-parse',h+'^{tree}').decode().strip()==r['tree'],'baseline tree')
    show=lambda f:git('show',h+':'+f)
    old=show(r['path']);src=H/'PellCoboundary.lean';new=src.read_bytes()
    req(SHA(old)==r['old_sha256'] and SHA(new)==r['new_sha256'],'source bytes')
    req(new.startswith(old.split(b'theorem distinctCount')[0]),'original definitions')
    req(statements(old.decode())==statements(new.decode())==r['unchanged_public_theorem_statements'],'theorem statement drift')
    for f,k in [('pell-key-buckets-kernel.patch','patch_sha256'),('PellFinal.log','compiler_log_sha256'),
                ('pell_key_replay.py','independent_replay_script_sha256'),('pell-replay.log','independent_replay_log_sha256')]:
        req(SHA((H/f).read_bytes())==r[k],f+' bytes')
    claims={c['id']:c for c in json.loads(show('record/claims.json'))['claims']}
    for c in r['claims']:
        req(SHA(show(c['math_source']))==c['math_source_sha256'],'math source drift '+c['id'])
        req(SHA(json.dumps(claims[c['id']],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==c['entry_sha256'],'claim entry drift '+c['id'])
    for flags in ([],['-O']):
        log=subprocess.check_output([sys.executable,*flags,str(H/'pell_key_replay.py'),str(src)])
        req(SHA(log)==r['independent_replay_log_sha256'],'independent replay mismatch')
    if not a.static_only:
        ver=subprocess.check_output([a.lean,'--version'],text=True)
        req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong Lean')
        q=subprocess.run([a.lean,'-t','0','-M','2700','-j','1',str(src)],capture_output=True,text=True,timeout=240)
        log=q.stdout+q.stderr;(a.output/'PellCoboundary.log').write_text(log)
        req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'compiler failure')
        req(axioms(log)==axioms((H/'PellFinal.log').read_text()),'axiom disclosures drift')
    print('PASS source-bound exact 8 propositions, all artifact hashes, independent replay normal/-O'+(' (static only)' if a.static_only else ', full Lean and axiom replay'))
if __name__=='__main__':main()
