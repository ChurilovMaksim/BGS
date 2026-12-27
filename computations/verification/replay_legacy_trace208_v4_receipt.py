#!/usr/bin/env python3
"""Exact scalar redecision of the actual fresh V4 contour receipt.
Raw matrix products were separately completed under the original CA-fp model.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,re
P=Path(__file__).resolve().parents[2]/'evidence/executions/20261227/legacy_batch103/trace208-v4'
def load(n):return json.loads((P/n).read_text())
def sha(n):return hashlib.sha256((P/n).read_bytes()).hexdigest()
def upper(s):
    if s.startswith('['):
        x,y=re.fullmatch(r'\[([^ ]+)\s*\+/-\s*([^ ]+)\]',s).groups()
        assert Q(y)>=0
        return Q(x)+Q(y)
    return Q(s)
for line in (P/'receipts.sha256').read_text().splitlines():
    h,n=line.split(maxsplit=1);assert sha(n)==h
m=load('pilot_manifest.json');d=load('V4_fresh.json');info=load('prodV4.json')
assert d['certified'] and d['D']==6762 and d['sector']==4 and d['R']=='1.45' and d['p']==24
assert sha('V4_fresh.json')==m['result_sha256'] and sha('prodV4.json')==d['build_hash']==m['actual_inputs_sha256']['.json']
pre=load('pre_certificate_input_hashes.json');assert sha('pre_certificate_input_hashes.json')==m['pre_certificate_input_hashes_sha256'] and pre==m['actual_inputs_sha256']
assert pre['_b4_mid.npy']==d['source_hash']=='398daf2b1a9284c2ee65aa135bf440f3e08ff5068fd6149e5ec4c9543ff4f1ae'
assert pre['_b4_rad.npy']==d['radius_hash']=='30185a212a4e4dadd4a4357505a3a78204ff4bd92dcb7ec43d6eff0bf3b958da'
for f,h in m['proof_code_sha256'].items():assert sha('portable208/'+f)==h==d['proof_code_sha256'][f]
for f,h in m['builder_source_sha256'].items():assert sha('source/'+f)==h
assert sha('source/cert49_build_streamed.py')==m['transformed_builder_sha256']
assert sha('source/load_builder.py')==m['loader_sha256']
assert sha('portable208/pilot208.py')==m['pilot_code_sha256'] and sha('portable208/stream_builder.py')==m['stream_builder_code_sha256']
for f,h in m['execution_log_sha256'].items():assert sha(f)==h
assert tuple(info[k] for k in ('typ','s','eta','K0','rho','beta','K','K2','Nmax','Rmax','D','prec','gamma','lami'))==('V',-1,'2',2,'0.85','3.5',30,24,150,40,6762,128,38,32)
logs=[json.loads(x) for x in (P/'certificate.log').read_text().splitlines() if x.startswith('{')]
assert logs==d['logs'] and d['plan']==list(range(1,21))+[24] and [r['k'] for r in logs]==d['plan']
D=d['D'];u=Q(1,2**53);c=Q(14142135623731,10**13);assert c*c>2
g=c*(2*D+2)*u/(1-(2*D+2)*u);tiny=Q(64*D*D,2**1022);anchors={};meta={}
for row in logs:
    k=row['k'];f,s=upper(row['Fro']),upper(row['spectral']);assert min(f,s)>=0
    if k==1:assert row['pair'] is None;e=Q(0)
    else:
        x,y=row['pair'];assert x+y==k and x in meta and y in meta and x<=y
        ex,fx,sx=meta[x];ey,fy,sy=meta[y];e=sx*ey+sy*ex+ex*ey+g*fx*fy+tiny
    anchors[k]=s+e;meta[k]=(e,f,s)
p=d['p'];R=Q(d['R']);N=[Q(1)]
for k in range(1,p+1):
    N.append(min(([anchors[k]] if k in anchors else [])+[N[j]*N[k-j] for j in range(1,k)]))
t=N[p]/R**p;assert t<1
SY=sum(N[j]/R**(j+1) for j in range(p))/(1-t)
pad=1+Q(1,2**40)
X=Q.from_float(float(info['Xnorm']))*pad
pert=sum(Q.from_float(float(info[k]))*pad for k in ('delta1','delta2','Delta'))+upper(d['epsA'])
F=pert*((SY+1/R)*(1+X/R)+1/R)
assert F<Q('.859534')<1
print('PASS: V4 fresh 21 anchors; exact rational F < .859534 <1; all deposited source, result, execution and pre/post hash receipts agree. Raw float products separately run, not recreated here.')
