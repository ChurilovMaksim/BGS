#!/usr/bin/env python3
"""Finite controls for trace SDE algebra and clock-character heat trace, no TV asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations_with_replacement
from fractions import Fraction as F
import math, json, random
import numpy as np
rng=random.Random(274153)
def require(cond,msg):
    if not cond: raise RuntimeError(msg)
drift=0; weights=0; clock=0; rice=0
worst=0.
for n in [3,5,8,13,21]:
    for _ in range(90):
        th=np.sort(np.array([rng.random()*2*np.pi for _ in range(n)]))
        z=np.exp(1j*th)
        t={k:sum(z**k) for k in range(7)}
        for k in range(1,7):
            exact=1j*k*sum((z[i]**k-z[j]**k)/math.tan((th[i]-th[j])/2) for i in range(n) for j in range(i+1,n))
            via=-k*((n-k)*t[k]+sum(t[l]*t[k-l] for l in range(1,k)))
            err=abs(exact-via)/(1+abs(via))
            require(err<5e-10,"trace drift pole cancellation")
            worst=max(worst,err);drift+=1
for n in range(2,8):
    z=np.exp(2j*np.pi*np.arange(n)/n); denom=np.linalg.det(z[None,:]**np.arange(n-1,-1,-1)[:,None])
    for asc in combinations_with_replacement(range(-4,5),n):
        lam=asc[::-1]; k=[lam[i]-lam[i+1] for i in range(n-1)]; m=lam[-1]
        cas=sum(l*l+(n+1-2*(j+1))*l for j,l in enumerate(lam))
        lin=sum((j+1)*(n-j-1)*v for j,v in enumerate(k))
        require(cas==sum(l*l for l in lam)+lin,"Casimir summation")
        b=F(sum((j+1)*v for j,v in enumerate(k)),n)
        require(F(cas,n)>=(m+b)**2+F(sum(min(j+1,n-j-1)*v for j,v in enumerate(k)),2),"Euler lower")
        if any(lam): require(cas>=n,"nontrivial gap")
        if any(lam) and sum(lam)==0: require(cas>=2*n,"charge-zero gap")
        weights+=1
        if clock<4000:
            residues=[(lam[i]+n-1-i)%n for i in range(n)]
            f=np.linalg.det(z[None,:]**np.array(residues)[:,None])/denom
            ideal=0 if len(set(residues))<n else 1
            require(abs(abs(f)-ideal)<1e-10,"clock residues")
            clock+=1
for a in range(1,101):
    v=F(a,101);b=1-v
    require(b*b+4*b*v+2*v*v==2-b*b and b*b>0,"Rice moment mismatch")
    rice+=1
print(json.dumps({"status":"PASS","trace_drift":drift,"casimir_weights":weights,"clock_characters":clock,"rice_moment_controls":rice,"max_drift_relative_error":worst,"nonclaims":"finite controls only; no proof of heat CLT or BGS"},sort_keys=True,indent=2))
