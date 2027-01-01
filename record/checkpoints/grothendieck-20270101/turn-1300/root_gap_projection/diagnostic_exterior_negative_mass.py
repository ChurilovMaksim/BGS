#!/usr/bin/env python3
"""Exploratory nonnative diagnostic of truncated charge-neutral exterior negative mass.
No assertion of BGS scaling; tests whether sufficient positivity criterion looks too strong even for CUE.
"""
import numpy as np, json
from itertools import combinations
rng=np.random.default_rng(20270101)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z); d=np.diag(r); return q*(d/abs(d))
def mass(x,cut=3):
    n=len(x);h=n//2
    S=np.arange(-h,h+1)
    F=np.exp(1j*x[:,None]*S[None,:])
    L=np.arange(-cut*n,cut*n+1)
    rem=np.linalg.solve(F,np.exp(1j*x[:,None]*L[None,:]))
    K=np.zeros_like(rem)
    nz=L!=0;K[:,nz]=rem[:,nz]*S[:,None]/L[nz][None,:]
    K[h,cut*n]=1
    e=0.; norm2=0.; nuk=0.;smax=0.;rows=0
    for Q in range(-2*h,2*h+1):
        AA=[(a,b) for a,b in combinations(S,2) if a+b==Q]
        BB=[(ell,Q-ell) for ell in L if ell<-h and Q-ell>h and Q-ell<=cut*n]
        if not AA or not BB:continue
        X=np.array([[K[a+h,ell+cut*n]*K[b+h,m+cut*n]-K[a+h,m+cut*n]*K[b+h,ell+cut*n] for ell,m in BB] for a,b in AA])
        s=np.linalg.svd(X,compute_uv=False)
        e+=np.sum((np.sqrt(1+s*s)-1)/2);norm2+=np.sum(s*s);nuk+=s.sum();smax=max(smax,s[0]);rows+=len(AA)
    return dict(e=float(e),e_over_N=float(e/n),hs2_over_N=float(norm2/n),nuclear_over_N=float(nuk/n),smax=float(smax),cond=float(np.linalg.cond(F)),rows=rows)
out=[]
for n in [5,9,13,21,31,41]:
    clock=mass(2*np.pi*np.arange(n)/n)
    trials=[mass(np.angle(np.linalg.eigvals(haar(n)))) for _ in range(5)]
    out.append(dict(N=n,clock=clock,cue_median={k:float(np.median([q[k] for q in trials])) for k in trials[0]}))
print(json.dumps(out,indent=2))
