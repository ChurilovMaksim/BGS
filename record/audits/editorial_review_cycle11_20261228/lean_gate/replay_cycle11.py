#!/usr/bin/env python3
"""Portable statement/hash and actual compiler replay for both cycle11 files.
Official pinned Lean 4.33.1 required on PATH. No repo edits or Mathlib cache needed.
"""
import argparse,hashlib,json,re,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
SHA=lambda b:hashlib.sha256(b).hexdigest()
def req(condition,msg):
 if not condition:raise RuntimeError(msg)
def events(log):
 return {m[1]:[] if m[3] is None else [s.strip() for s in m[3].split(',')] for m in re.finditer(r"'([^']+)' (does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 git=lambda *args:subprocess.check_output(['git','-C',str(a.repo),*args]);v=subprocess.check_output(['lean','--version'],text=True);req('version 4.33.1,' in v and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in v,'wrong compiler')
 specs=[('ordered-coarse',2200,60,{'Bgs.NativeOrderedCoarsePacketGuard.isolatedModes':['propext','Classical.choice','Quot.sound'],'Bgs.NativeOrderedCoarsePacketGuard.errorBudget':[],'Bgs.NativeOrderedCoarsePacketGuard.geometricTailGuard':[]}),('fibonacci',2600,180,{'Bgs.FibonacciRatioSmall.bounded_energy':['propext','Classical.choice','Quot.sound'],'Bgs.FibonacciRatioSmall.bounded_high_collisions_are_local':['propext','Classical.choice','Quot.sound'],'Bgs.FibonacciRatioSmall.difference_one_multiplicity':[],'Bgs.FibonacciRatioSmall.difference_two_multiplicity':[],'Bgs.FibonacciRatioSmall.difference_four_multiplicity':[]})]
 for tag,mem,timeout,expected in specs:
  rec=json.loads((H/(tag+'-structured-kernel-receipt.json')).read_text());head=rec['baseline'];req(git('rev-parse',head+'^{tree}').decode().strip()==rec['tree'],'wrong baseline tree');req(SHA((H/(tag+'-structured-kernel.patch')).read_bytes())==rec['patch_sha256'],'patch drift');old=git('show',head+':'+rec['path']);src=H/Path(rec['path']).name;new=src.read_bytes();req(SHA(old)==rec['old_sha256'] and SHA(new)==rec['new_sha256'],'source hash drift');req(SHA(git('show',head+':'+rec['math_source']))==rec['math_source_sha256'],'math source drift');ss=rec.get('exact_statements') or [{'text':rec.get('exact_statement'),'sha256':rec.get('statement_sha256')}]
  for st in ss:
   b=st['text'].encode();req(SHA(b)==st['sha256'] and b in old and b in new,'statement drift')
  cmd=['lean','-t','0','-M',str(mem),'-j','1',str(src)];proc=subprocess.run(cmd,capture_output=True,text=True,timeout=timeout);log=proc.stdout+proc.stderr;(a.output/(tag+'.log')).write_text(log);req(proc.returncode==0 and 'error:' not in log and 'warning:' not in log,'compiler failed '+tag);got=events(log)
  for name,axs in expected.items():req(name in got and set(got[name])==set(axs),'axiom footprint drift '+name)
  print('PASS',tag,len(expected),'public declarations',flush=True)
if __name__=='__main__':main()
