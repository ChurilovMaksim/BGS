#!/usr/bin/env python3
"""Exact scalar control and finite nonnative unitary checks for phase-dimension extraction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import factorial
from itertools import product
import numpy as np

def beta_square(r):
    # Direct expansion of integral_0^1 x^(r-1)(1-x)^2 dx.
    return Q(1,r)-Q(2,r+1)+Q(1,r+2)

count=0
for r in range(1,13):
    assert beta_square(r)==Q(2,(r)*(r+1)*(r+2))
    for kprod in (1,2,7,60):
        for M in (Q(1,10),Q(1,3),Q(1,2)):
            for K in (Q(1),Q(3,2),Q(5)):
                moment=Q(2**r,factorial(r-1))*M**(r+2)/K**r/kprod*beta_square(r)
                assert moment==Q(2**(r+1),factorial(r+2))*M**(r+2)/K**r/kprod
                # M/(2K) ball has the extraction lower bound for its half-height cone.
                vol=M**r/(K**r*factorial(r)*kprod)
                assert moment>=M*M*vol/4
                count+=1

# Pure actual matrix computations on finite nonnative arrays; not a native BGS test.
rng=np.random.default_rng(1886)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q
def unitary(n):return haar(n)
def project(n,k):
    q=haar(n)[:,:k]
    return q@q.conj().T
def apply(U,P,s):
    for p,t in zip(P,s):
        U=(np.eye(len(U))+(np.exp(2j*np.pi*t)-1)*p)@U
    return U
def laplace(U):
    n=len(U); x=np.angle(np.linalg.eigvals(U))/(2*np.pi)*n
    T=(np.arange(16384)+.5)*n/16384
    d=(x[:,None]-T[None,:]+n/2)%n-n/2
    # f(x)=(1-x^2)^2 on [-1,1], smooth C1, total variation 2.
    z=np.where(abs(d)<=1,(1-d*d)**2,0).sum(axis=0)
    return np.exp(-z).mean()
trials=0
for n in (7,11,17):
    for ranks in ((1,1),(1,2),(2,3,1)):
        U=unitary(n); P=[project(n,k) for k in ranks]
        for j in range(5):
            s=rng.uniform(-.05,.05,len(P));t=rng.uniform(-.05,.05,len(P))
            b=2*sum(k*min(abs(a-b),1-abs(a-b)) for k,a,b in zip(ranks,s,t))
            # Midpoint quadrature is only a finite numerical control; allow a
            # deterministic Lipschitz quadrature envelope for each periodic test.
            actual=abs(laplace(apply(U,P,s))-laplace(apply(U,P,t)))
            err=n*n*4/16384
            assert actual<=b+err
            trials+=1
        V=apply(np.eye(n,dtype=complex),P,[.13]*len(P))
        assert np.count_nonzero(np.linalg.svd(V-np.eye(n),compute_uv=False)>1e-8)<=sum(ranks)
print('exact scalar simplex cases',count,'finite product phase checks',trials,'rank negative controls passed')
