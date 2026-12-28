#!/usr/bin/env python3
"""Replay exact census plus mutation checks and wrapped-log parser controls."""
import argparse,contextlib,copy,gzip,io,json,runpy,subprocess,sys,tempfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[4]);a=p.parse_args()
HERE=Path(__file__).parent
P=HERE/'axiom_receipt.json.gz'
args=[sys.executable,str(HERE/'census.py'),'--root',str(a.root),'--check']
out=subprocess.run(args+['--output',str(P)],capture_output=True,text=True)
if out.returncode:raise ValueError(out.stderr)
print('PASS exact archive/tree/census replay')
data=json.loads(gzip.decompress(P.read_bytes()))
for name,modify in [
 ('forged_axiom',lambda d:d['prints'][0]['axioms_raw'].append('sorryAx')),
 ('forged_log_line',lambda d:d['prints'][0].update(log_start=0)),
 ('forged_source_hash',lambda d:d['prints'][0].update(source_sha256='0'*64))]:
 d=copy.deepcopy(data);modify(d)
 with tempfile.TemporaryDirectory() as t:
  f=Path(t)/'receipt.json.gz'
  f.write_bytes(gzip.compress(json.dumps(d,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode(),mtime=0))
  o=subprocess.run(args+['--output',str(f)],capture_output=True,text=True)
  if o.returncode==0 or 'receipt content mismatch' not in o.stderr:raise ValueError(name+o.stdout+o.stderr)
  print('PASS rejected',name)
# Load parser only after verifying actual receipt; no extra output clutter.
save=sys.argv[:]
try:
 sys.argv=[str(HERE/'census.py'),'--root',str(a.root),'--output',str(P),'--check']
 with contextlib.redirect_stdout(io.StringIO()): m=runpy.run_path(str(HERE/'census.py'))
finally:sys.argv=save
parse=m['parse_log']; cls=m['classify']
stamp='2026-12-28T05:00:00.000000Z '
case=[stamp+"info: Bgs/Test.lean:14:0: 'Bgs.Test.foo'' depends on axioms: [propext,",stamp+' Classical.choice,',stamp+' Quot.sound]']
z,_=parse(case)
if len(z)!=1 or z[0]['name']!="Bgs.Test.foo'" or z[0]['log_end']!=3 or z[0]['trust_class']!='ordinary_foundations':raise ValueError('multiline apostrophe parser')
print('PASS apostrophe plus wrapped list parsed')
if cls(['sorryAx'])!='unexpected_ax_name' or cls(['Bgs.Bad.assumeFalse'])!='unexpected_ax_name' or cls(['f._native.native_decide.ax_1_1'])!='native_decide_trust':raise ValueError('axiom classification')
print('PASS unknown axiom versus native trust classification')
try:parse(case[:1]+[stamp+'error: bad elaboration'])
except ValueError:print('PASS rejected truncated/malformed continuation')
else:raise ValueError('malformed continuation accepted')
