#!/usr/bin/env python3
"""Exact candidate/statement SHA and pinned compiler replay. No repository edits."""
import argparse,hashlib,json,re,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(x,msg):
 if not x:raise RuntimeError(msg)
def axioms(s):return {m[1]:[] if m[3] is None else [v.strip() for v in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",s)}
def statements(s):return {m[1]:SHA(m[0].encode()) for m in re.finditer(r'^theorem\s+(\w+)[\s\S]*?(?=:= by)',s,re.M)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True);git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args]);ver=subprocess.check_output(['lean','--version'],text=True);req('version 4.33.1,' in ver and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in ver,'wrong compiler')
 specs=[('magnetic-histogram',2800,240,{'Bgs.MagneticTraceSmall.trace4':['propext']}),('cayley-count-block',2600,210,{'Bgs.CayleyEnergy.k23_energy':['propext','Quot.sound'],'Bgs.CayleyEnergy.k23_has_excess':['propext','Quot.sound']})]
 for tag,mem,seconds,expected in specs:
  rec=json.loads((H/(tag+'-kernel-receipt.json')).read_text());head=rec['baseline'];req(git('rev-parse',head+'^{tree}').decode().strip()==rec['tree'],'baseline tree mismatch');req(SHA((H/(tag+'-kernel.patch')).read_bytes())==rec['patch_sha256'],'patch drift');old=git('show',head+':'+rec['path']);src=H/Path(rec['path']).name;new=src.read_bytes();req(SHA(old)==rec['old_sha256'] and SHA(new)==rec['new_sha256'],'candidate bytes drift');req(SHA(git('show',head+':'+rec['math_source']))==rec['math_source_sha256'],'math source drift');
  if 'unchanged_public_theorem_statements' in rec:req(statements(old.decode())==statements(new.decode())==rec['unchanged_public_theorem_statements'],'statement drift')
  else:
   st=rec['statement'].encode();req(SHA(st)==rec['statement_sha256'] and st in old and st in new,'statement drift')
  q=subprocess.run(['lean','-t','0','-M',str(mem),'-j','1',str(src)],capture_output=True,text=True,timeout=seconds);log=q.stdout+q.stderr;(a.output/(src.stem+'.log')).write_text(log);req(q.returncode==0 and 'error:' not in log and 'warning:' not in log,'compiler failed '+tag);got=axioms(log)
  for name,ax in expected.items():req(name in got and set(got[name])==set(ax),'axiom drift '+name)
  print('PASS',tag,len(expected),'named proofs',flush=True)
if __name__=='__main__':main()
