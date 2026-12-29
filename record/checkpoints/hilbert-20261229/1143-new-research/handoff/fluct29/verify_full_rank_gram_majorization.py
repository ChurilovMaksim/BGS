"""Finite two-Gram singular spectra, all prefix witnesses, partial variance, and clipped convex costs."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from itertools import product
from fractions import Fraction as Q
import json
from collections import Counter
c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
rng=np.random.default_rng(945)
for n in (11,17,29,41,61):
 for trial in range(10):
  phase=rng.random(n);m=1+trial%(n//3);phase[:m]=1e-8;phase[-m:]=-1e-8
  if trial%3==0:phase=np.arange(n)/n
  if trial%3==1:phase[1:4]=phase[0]
  phase=phase%1;delta=(phase[:,None]-phase[None,:])%1;B=(np.minimum(delta,1-delta)<=1/n+1e-13).sum()
  for origin in (0.,.17/n,.81/n):
   bins=np.floor(n*((phase-origin)%1)).astype(int)%n;ns=np.bincount(bins,minlength=n);d=ns/np.sqrt(B);ds=np.sort(d)[::-1]
   for j in (max(1,n//3),n,2*n):
    a=j/n;b=a;L=int(np.ceil(6*b+2));cc=a/(2*L);C=1+4*np.pi*b;V=np.exp(2j*np.pi*np.arange(j)[:,None]*phase)/np.sqrt(n)
    A=V.conj().T@V/np.sqrt(B);D=V@V.conj().T/np.sqrt(B);vals=np.maximum(0,np.linalg.eigvalsh(A)[::-1]);dt=np.maximum(0,np.linalg.eigvalsh(D)[::-1]);vl=np.zeros(max(n,j));dl=vl.copy();vl[:n]=vals;dl[:j]=dt
    ck(max(abs(vl-dl))<1e-10,'singular-rank-square-dual')
    sums=V@np.diag(1/ns[bins])@V.conj().T;ck(np.linalg.eigvalsh(sums)[-1]<=C+1e-9,'unit-cell-balanced-Bessel-bound')
    for k in range(1,n+1):
     ck(cc*sum(ds[:k])-1e-9<=sum(vals[:k])<=C*sum(ds[:k])+1e-9,'all-ranks-KyFan')
     for power in (1.3,2,3.8):
      ck(np.sum((cc*ds[:k])**power)-1e-7<=np.sum(vals[:k]**power)<=np.sum((C*ds[:k])**power)+1e-7,'nonintegral-Schatten-prefix')
     for threshold in (.15,.45):
      hinge=lambda v:np.maximum(v-threshold,0).sum()
      ck(hinge(cc*ds[:k])-1e-9<=hinge(vals[:k])<=hinge(C*ds[:k])+1e-9,'clipped-convex-mode-cost')
    for t in (.1,2,15):
     F=lambda v:np.sum(t*v-np.log1p(t*v));ck(F(cc*ds)-1e-9<=F(vals)<=F(C*ds)+1e-9,'full-negative-log-Laplace')
    if trial%3==0 and j<n:ck(vals[-1]<1e-12 and min(ds)>0 if origin!=0 else vals[-1]<1e-12,'elementwise-spectral-mutant')
print(json.dumps(dict(sorted(c.items())),indent=2))
