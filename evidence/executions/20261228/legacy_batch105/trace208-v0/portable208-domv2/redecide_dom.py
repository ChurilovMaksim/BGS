#!/usr/bin/env python3
"""Independent rational scalar redecision for rank-one V0 dominant certificate.
Fresh matrix residual/row/power enclosures from guarded solver, no archive norms.
"""
if not __debug__:raise RuntimeError('optimized interpreter forbidden')
from fractions import Fraction as Q
from pathlib import Path
import json,math,hashlib,argparse
import numpy as np
from flint import arb,ctx
ctx.prec=160
HERE=Path(__file__).resolve().parent

def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while x:=f.read(1<<20):h.update(x)
 return h.hexdigest()
def upper(x):
 x=arb(x).upper();assert x.is_exact();m,e=x.man_exp();return Q(int(m))*Q(2)**int(e)
def sqrt_interval(x,bits=160):
 assert x>=0; z=(x.numerator <<(2*bits))//x.denominator;i=math.isqrt(z);l=Q(i,1<<bits);h=Q(i+1,1<<bits)
 assert l*l<=x<h*h;return l,h

def decision(d,info,w):
 D=d['D'];R=Q(d['R']);R1=Q(d['r1']);u=Q(1,2**53);C=Q(14142135623731,10**13);assert C*C>2
 gc=C*(2*D+2)*u/(1-(2*D+2)*u);tiny=Q(64*D*D,2**1022);q=d['deflation'];assert q['D']==D and q['stage']=='deflation'
 assert w.shape==(D,) and w.dtype==np.complex128 and np.isfinite(w).all()
 tau=Q.from_float(float.fromhex(q['tau_hex']));nw=sum((Q.from_float(float(x.real))**2+Q.from_float(float(x.imag))**2 for x in w),Q(0));assert D>=5 and 0<tau<=4 and Q(1,2)<nw<9
 dev=abs(tau*nw-2);assert dev<1;Hn=max(Q(1),abs(1-tau*nw));Hin=max(Q(1),1/(1-dev));kap=Hn*Hin;_,nwF=sqrt_interval(nw)
 la,ua=sqrt_interval(Q.from_float(q['b11_re'])**2+Q.from_float(q['b11_im'])**2);assert la-R1>R
 fa,fb,u2,bw,efl,b21=(upper(q[k]) for k in ('fA','fB','u2F','BwF','Efl','b21'));assert min(fa,fb,u2,bw,efl,b21)>=0
 scale=1+tau*nwF
 errE=(1+16*u)*(tau*nwF*(gc*fa*nwF)+tau*nwF*(gc*fb*nwF))+16*u*(fa+tau*nwF*u2+fb+tau*bw*nwF)+tiny*scale**2
 epsH=(efl+errE)*Hin
 pad=1+Q(1,2**40);X=Q.from_float(float(info['Xnorm']))*pad;delta=[Q.from_float(float(info[k]))*pad for k in ('delta1','delta2','Delta')];epsA=upper(q['epsA']);assert min([X,epsA,*delta])>=0;pert=sum(delta,epsA);pertT=pert+kap*(epsH+b21)
 logs=d['logs'];plan=d['plan'];assert 0<len(logs)<=len(plan) and [x['k'] for x in logs]==plan[:len(logs)] and plan==sorted(set(plan)) and plan[0]==1
 meta={};anchors={}
 for item in logs:
  k=item['k'];f,s=upper(item['Fro']),upper(item['spectral']);assert min(f,s)>=0
  if k==1:assert item['pair'] is None;e=Q(0)
  else:
   a,b=item['pair'];assert a+b==k and a in meta and b in meta and a<=b
   ea,fa,sa=meta[a];eb,fb,sb=meta[b];e=sa*eb+sb*ea+ea*eb+gc*fa*fb+tiny
  meta[k]=(e,f,s);anchors[k]=s+e
 p=d['p'];assert 1<=p<=logs[-1]['k'];N=[Q(1)]
 for j in range(1,p+1):N.append(min(([anchors[j]] if j in anchors else [])+[N[i]*N[j-i] for i in range(1,j)]))
 rn=[upper(x) for x in q['row_norms']];assert len(rn)>p and all(v>=0 for v in rn);yf=upper(q['Y_fro']);assert yf>=0
 el=[Q(0)]+[gc*rn[j-1]*yf+tiny for j in range(1,p+1)]
 rows=[rn[j]+sum(el[i]*N[j-i] for i in range(1,j+1)) for j in range(p)]
 bounds=[]
 for z,dist in ((R,la-R),(la-R1,R1)):
  t=N[p]/z**p;assert t<1 and min(z,dist)>0
  sy=sum(N[j]/z**(j+1) for j in range(p))/(1-t);sb=sum(rows[j]/z**(j+1) for j in range(p))/(1-t)
  rc=(1+sb)/dist+sy;F=pertT*((kap*rc+1/z)*(1+X/z)+1/z);assert F<1;bounds.append(F)
 return bounds,la-R1,ua+R1

def main():
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path,required=True);a=p.parse_args();w=a.work.resolve();out=w/'V0_fresh.json';d=json.loads(out.read_text());m=json.loads((w/'pilot_manifest.json').read_text());pre=Path(d['prefix'])
 assert d['version']=='dom-anchor-candidate-v2' and d['certified'] and d['D']==6762 and Q(d['R'])==Q(3,2) and Q(d['r1'])==Q(1,20) and d['sector']==0
 assert sha(out)==m['result_sha256'];before=json.loads((w/'pre_certificate_input_hashes.json').read_text());assert before==m['actual_inputs_sha256'] and sha(w/'pre_certificate_input_hashes.json')==m['pre_certificate_input_hashes_sha256']
 for suff,key in (('.json','build_hash'),('_b0_mid.npy','source_hash'),('_b0_rad.npy','radius_hash')):assert before[suff]==d[key]==sha(Path(str(pre)+suff))
 from pilot208 import SOURCES
 assert m['builder_source_sha256']=={n:v[1] for n,v in SOURCES.items()}
 for n,h in m['builder_source_sha256'].items():assert sha(w/'source'/n)==h
 proof_keys={'rest_anchors.py','rest_dyadic.py','dom_anchored.py'};assert set(m['proof_code_sha256'])==set(d['proof_code_sha256'])==proof_keys
 for n,h in m['proof_code_sha256'].items():assert sha(HERE/n)==h==d['proof_code_sha256'][n]
 for n,h in m['execution_log_sha256'].items():assert sha(w/n)==h
 assert sha(HERE/'pilot208.py')==m['pilot_code_sha256'] and sha(w/'source'/'load_builder.py')==m['loader_sha256']
 if not m['resource_guard']['stream_builder']:
  expected=json.loads((HERE/'V0-existing-sha.json').read_text())
  assert before=={'.json':expected['build_json_sha256'],'_b0_mid.npy':expected['mid_sha256'],'_b0_rad.npy':expected['rad_sha256']}
 else:
  from stream_builder import transform
  assert sha(HERE/'stream_builder.py')==m['stream_builder_code_sha256'] and sha(w/'source'/'cert49_build_streamed.py')==m['transformed_builder_sha256']
  assert (w/'source'/'cert49_build_streamed.py').read_text()==transform((w/'source'/'cert49_build.py').read_text())
 info=json.loads(Path(str(pre)+'.json').read_text());assert tuple(info[k] for k in ('typ','s','eta','K0','rho','beta','K','K2','Nmax','Rmax','D','prec','gamma','lami'))==('V',-1,'2',2,'0.85','3.5',30,24,150,40,6762,128,38,32) and '0' in info['sectors'] and 'secs' in info
 ll=[json.loads(x) for x in (w/'certificate.log').read_text().splitlines() if x.startswith('{')];assert ll==[d['deflation'],*d['logs']]
 wf=out.with_suffix('.reflector.npy');assert sha(wf)==d['deflation']['reflector_sha256'];v=np.load(wf)
 Fs,lower,upper_=decision(d,info,v)
 assert lower>=Q('1.846834') and upper_<=Q('1.946835'),(float(lower),float(upper_))
 print('strict independent exact rational V0 outer/disc',*[float(x) for x in Fs], 'modulus interval',float(lower),float(upper_),'p',d['p'],'fresh anchors',len(d['logs']))
 print('all pinned source and actual input hashes, reflector and logs checked; registered radius and small disc retained')
if __name__=='__main__':main()
