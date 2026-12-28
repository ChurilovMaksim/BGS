if not __debug__:raise RuntimeError('nonoptimized only')
import rest_dyadic as r
from pathlib import Path
from flint import arb,ctx
import json
ctx.prec=160
D=Path('/tmp/legacy-spectrum-fast')
S=Path('/tmp/bgs-audit-main/computations/verification/lineJ/logs/cert')
out={}
for p in sorted(D.glob('actual_trace223_*rest.json')):
 d=json.loads(p.read_text())
 if not d['certified']:continue
 key=p.stem.removeprefix('actual_trace223_')
 old=json.loads((S/f'{key}.json').read_text())
 anchors={x['k']:arb(x['anchor']).upper() for x in d['logs']};N=r.inferred(anchors,max(anchors))
 X=arb(d['Xnorm']).upper();pert=arb(d['pert']).upper()
 def check(R):
  for j in range(1,len(N)):
   v=r.full_bound(N,j,R,X,pert)
   if v is not None and v[0]<arb('.95'):return v[0],j
  return None
 hi=12470 if key.startswith('V') else 4500;lo=1
 if check(arb(hi)/10000) is None:raise RuntimeError('common margin .95 unexpectedly missing')
 while hi-lo>1:
  m=(hi+lo)//2
  if check(arb(m)/10000):hi=m
  else:lo=m
 R=arb(hi)/10000;v=check(R)
 out[key]={'R':f'{hi//10000}.{hi%10000:04d}','p':v[1],'F_str':v[0].str(25,radius=True),'original_R':old['R']}
(D/'tightened_existing.json').write_text(json.dumps(out,indent=2))
print(len(out),'fresh tighter rest radii; original or smaller',sum(arb(v['R'])<=arb(v['original_R']) for v in out.values()))
