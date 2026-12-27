#!/usr/bin/env python3
"""Independent exact rational strict-rest recurrence from freshly authenticated pilot.
No archive power norms; checks all addition-chain and receipt SHA fields.
Does not rerun actual matrix products: those belong to fresh guarded pilot.
"""
if not __debug__:raise RuntimeError('optimized interpreter forbidden')
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
from flint import arb,ctx
ctx.prec=160
HERE=Path(__file__).resolve().parent

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while x:=f.read(1<<20):h.update(x)
 return h.hexdigest()
def up(s):
 x=arb(s).upper()
 if not x.is_exact():raise RuntimeError('not exact outward dyadic end')
 m,e=x.man_exp();return Q(int(m))*Q(2)**int(e)
def main():
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);p.add_argument('--sector',type=int,choices=[2,4,6],required=True);a=p.parse_args();w=a.work.resolve();b=a.sector
 m=json.loads((w/'pilot_manifest.json').read_text());out=w/f'V{b}_fresh.json';d=json.loads(out.read_text());pre=Path(d['prefix']);D=d['D']
 if d['version']!='rest-addition-chain-v1' or not d.get('certified') or d['sector']!=b or D!=6762 or d['R']!='1.45':raise RuntimeError('invalid scope')
 assert sha(out)==m['result_sha256']
 specs={'.json':'build_hash',f'_b{b}_mid.npy':'source_hash',f'_b{b}_rad.npy':'radius_hash'}
 prehash=w/'pre_certificate_input_hashes.json';assert sha(prehash)==m['pre_certificate_input_hashes_sha256'];before=json.loads(prehash.read_text())
 assert before==m['actual_inputs_sha256']
 for suff,key in specs.items():assert before[suff]==d[key]==sha(Path(str(pre)+suff)),suff
 for n,h in m['proof_code_sha256'].items():assert sha(HERE/n)==h==d['proof_code_sha256'][n],n
 from pilot208 import SOURCES
 assert m['builder_source_sha256']=={n:v[1] for n,v in SOURCES.items()}
 for n,h in m['builder_source_sha256'].items():assert sha(w/'source'/n)==h,n
 for n,h in m['execution_log_sha256'].items():assert sha(w/n)==h,n
 assert sha(HERE/'pilot208.py')==m['pilot_code_sha256']
 assert sha(w/'source'/'load_builder.py')==m['loader_sha256']
 if m['resource_guard']['stream_builder']:
  assert sha(HERE/'stream_builder.py')==m['stream_builder_code_sha256']
  assert sha(w/'source'/'cert49_build_streamed.py')==m['transformed_builder_sha256']
  from stream_builder import transform
  assert (w/'source'/'cert49_build_streamed.py').read_text()==transform((w/'source'/'cert49_build.py').read_text())
 info=json.loads(Path(str(pre)+'.json').read_text())
 assert tuple(info[k] for k in ('typ','s','eta','K0','rho','beta','K','K2','Nmax','Rmax','D','prec','gamma','lami'))==('V',-1,'2',2,'0.85','3.5',30,24,150,40,6762,128,38,32)
 assert str(b) in info['sectors'] and 'secs' in info
 logs=[json.loads(x) for x in (w/'certificate.log').read_text().splitlines() if x.startswith('{')];assert logs==d['logs']
 plan=d['plan'];assert plan==sorted(set(plan)) and plan[0]==1 and 0<len(logs)<=len(plan)
 assert [r['k'] for r in logs]==plan[:len(logs)]
 c=Q(14142135623731,10**13);assert c*c>2
 u=Q(1,2**53);g=c*(2*D+2)*u/(1-(2*D+2)*u);tiny=Q(64*D*D,2**1022)
 anchors={};meta={}
 for row,k in zip(logs,plan):
  assert row['k']==k
  f,s=up(row['Fro']),up(row['spectral']);assert min(f,s)>=0
  if k==1:assert row['pair'] is None;e=Q(0)
  else:
   x,y=row['pair'];assert x+y==k and x in meta and y in meta and x<=y
   ex,fx,sx=meta[x];ey,fy,sy=meta[y]
   e=sx*ey+sy*ex+ex*ey+g*fx*fy+tiny
  anchors[k]=s+e;meta[k]=(e,f,s)
 p=d['p'];assert 1<=p<=logs[-1]['k']==max(meta)
 R=Q(d['R']);N=[Q(1)]
 for k in range(1,p+1):
  z=([anchors[k]] if k in anchors else [])+[N[j]*N[k-j] for j in range(1,k)];assert z
  N.append(min(z))
 t=N[p]/R**p;assert t<1
 SY=sum(N[j]/R**(j+1) for j in range(p))/(1-t)
 pad=1+Q(1,2**40);X=Q.from_float(float(info['Xnorm']))*pad
 pert=sum(Q.from_float(float(info[k]))*pad for k in ('delta1','delta2','Delta'))+up(d['epsA'])
 F=pert*((SY+1/R)*(1+X/R)+1/R)
 assert F<1
 print('strict exact rational decision',f'V{b}',f'p={p}',f'F≈{float(F):.17g}',f'anchors={len(anchors)}',flush=True)
 print('all actual source/radius/build pre/post, certificate and code hashes matched; no archived power bounds used')
if __name__=='__main__':main()
