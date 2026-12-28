#!/usr/bin/env python3
"""Replay exact successful finite guards using a pinned official Lean toolchain.
No repository edits, no historical CI claims. Run with Lean 4.33.1 on PATH.
"""
import argparse,json,hashlib,subprocess,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
AX={'propext','Classical.choice','Quot.sound'}
def check(x,msg):
 if not x:raise RuntimeError(msg)
def axiom_events(s):
 return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--timeout',type=int,default=60);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 r=json.loads((HERE/'kernel-guard-batch-receipt.json').read_text());head=r['baseline'];git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args]);check(git('rev-parse',head+'^{tree}').decode().strip()==r['tree'],'baseline tree mismatch');check(SHA((HERE/'kernel-guard-batch.patch').read_bytes())==r['patch_sha256'],'patch drift');v=subprocess.check_output(['lean','--version'],text=True).strip();check('version 4.33.1,' in v and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in v,'compiler identity mismatch')
 counts={'none':0,'ordinary':0}
 for f in r['files']:
  src=HERE/'candidates'/Path(f['path']).name;old=git('show',head+':'+f['path']);check(SHA(old)==f['old_sha256'],'old source drift');b=src.read_bytes();check(SHA(b)==f['new_sha256'],'candidate drift');
  for cl in f['linked_claims']:check(SHA(git('show',head+':'+cl['source']))==cl['source_sha256'],'mathematical source drift: '+cl['id'])
  for d in f['declarations']:
   q=d['statement'].encode();check(SHA(q)==d['statement_sha256'] and q in old and q in b,'theorem statement drift')
  exe=subprocess.run(['lean','-t','0',str(src)],capture_output=True,text=True,timeout=a.timeout);s=exe.stdout+exe.stderr;(a.output/(src.stem+'.log')).write_text(s);check(exe.returncode==0 and 'error:' not in s,'compiler failed: '+src.name);ev=axiom_events(s)
  for d in f['declarations']:
   aa=ev.get(d['name']);check(aa is not None and set(aa)==set(d['actual_axioms']) and set(aa)<=AX,'disclosure mismatch '+d['name']);counts['none' if not aa else 'ordinary']+=1
  print('PASS',src.name,len(f['declarations']),flush=True)
 check(counts==r['axiom_counts'],'aggregate count mismatch');print('PASS',len(r['files']),counts)
if __name__=='__main__':main()
