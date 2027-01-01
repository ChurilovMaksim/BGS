#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python unsupported')
import math,json,itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(4132117);c=Counter()
def ck(k,y):
 if not y:raise ArithmeticError(k)
 c[k]+=1
# Off-divisor repeated clusters and an independent straight Newton solve of measured Fourier data.
for J in (1,2,3,5,7):
 k=2*J+1;js=np.arange(1,J+1);N=k*548+2; th=2*np.pi*np.arange(k)/k+.071/N; ns=np.bincount(np.arange(N)%k,minlength=k); start=np.repeat(th,ns); z0=np.exp(1j*start)
 phi=np.column_stack([np.ones(k),np.sqrt(2)*np.cos(np.outer(th,js)),np.sqrt(2)*np.sin(np.outer(th,js))]); D=np.diag(ns)/N
 ck('weighted_clock_Gram',max(abs(np.linalg.eigvalsh(phi.T@D@phi)-1))<=k/N+1e-12)
 for h in range(k):
  ck('rank_defect_nondivisible',sum(abs(ns-np.roll(ns,h)))//2<=k); idx=np.arange(k);v=max(abs(1-np.exp(2j*np.pi*h*idx/k))) if h else 0; ck('character_separation',h==0 or v>1-1e-12)
 for _ in range(8):
  y=(rng.normal(size=J)+1j*rng.normal(size=J))*2e-6;u=np.zeros(k);jits=np.concatenate([np.linspace(-1,1,d)*N**(-3) for d in ns]);base=start+jits
  # exact use of jittered within-cluster Fourier sums at all corrections, not collapsing them back to one point
  edges=np.r_[0,np.cumsum(ns)];sums=np.array([np.sum(np.exp(1j*np.outer(base[edges[a]:edges[a+1]],js)),axis=0) for a in range(k)])/N
  for step in range(9):
   delta=phi@u; E=sums*np.exp(1j*np.outer(delta,js)); M=E.sum(axis=0); d=E.T@phi
   res=(M-y)/(1j*js); Fv=np.r_[ns@delta/N,np.sqrt(2)*res.real,np.sqrt(2)*res.imag];Dg=np.vstack([ns@phi/N,np.sqrt(2)*d.real,np.sqrt(2)*d.imag]);u-=np.linalg.solve(Dg,Fv)
  delta=phi@u;corrected=base+np.repeat(delta,ns);M=np.exp(1j*np.outer(corrected,js)).mean(axis=0);ck('fitted_all_complex_moments',max(abs(M-y))<2e-12);ck('fitted_determinant_sum',abs(np.dot(ns,delta))<1e-11);ck('simple_spectrum_and_coherent_mode',min(np.diff(corrected))>0 and abs(np.mean(np.exp(1j*k*corrected)))>.998)
# Common-origin identity including periodic arcs computed by exact interval integration, all repeated labels kept.
for N in (3,7,13,24):
 for L in (F(1,2),F(1),F(11,5)):
  x=[F(int(z),7) for z in rng.integers(0,7*N,N)]; breaks=sorted({F(0),F(N)}|{v%N for v in x}|{(v-L)%N for v in x})
  for j in (1,2,N,N+3):
   total=0j
   for a,b in zip(breaks,breaks[1:]):
    z=(a+b)/2; v=[float((y-z)%N) for y in x if (y-z)%N<L]; total+=float((b-a)/(N*L))*np.exp(2j*np.pi*j*float(z)/N)*np.sum(np.exp(2j*np.pi*j*np.array(v)/N))
   direct=np.mean(np.exp(2j*np.pi*j*np.array(list(map(float,x)))/N));ck('exact_arc_origin_trace_identity',abs(total-direct)<3e-13)
# Finite DPP signed local statistic generating function against trace-form bound, actual random noncommuting Hermitian kernels.
for n in range(2,12):
 for _ in range(6):
  O=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];p=rng.uniform(size=n);K=(O*p)@O.conj().T;S=(O*np.sqrt(p))@O.conj().T;g=rng.uniform(-1,1,n)
  for u in (-1,-.3,.3,1):
   A=np.eye(n)+S@np.diag(np.expm1(u*g))@S;v=np.linalg.eigvalsh(A);log=np.log(v).sum()-u*np.dot(g,np.diag(K)).real;ub=np.dot(np.diag(K).real,np.expm1(u*g)-u*g);ck('selfadjoint_signed_DPP_log_mgf',log<=ub+2e-13 and min(v)>=np.exp(-abs(u))-1e-12)
print(json.dumps({'status':'PASS','checks':dict(c)},sort_keys=True,indent=2))
