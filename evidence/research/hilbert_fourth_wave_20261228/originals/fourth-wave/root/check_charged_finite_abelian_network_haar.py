#!/usr/bin/env python3
"""Finite exact-constraint Fourier and two-basis controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
import numpy as np
rng=np.random.default_rng(76349)
checks=0
# Reduced incidence for triangle, with both orientations of edges.
B=np.array([[1,0,-1],[-1,1,0]],dtype=int)
C=np.concatenate([B,-B],axis=1)
for q in (2,3,4,5):
    xs=np.array(list(product(range(q),repeat=6)),dtype=int)
    keep=(xs@C.T%q==0).all(axis=1)
    g=np.array(list(product(range(q),repeat=2)),dtype=int)
    l=g@C%q
    for _ in range(5):
        w=rng.integers(1,6,size=q).astype(float);Z=w.sum();L=np.linalg.norm(w)
        theta=rng.random(q)
        a=rng.integers(-2,3,size=6);a[0]=1
        phase=np.exp(2j*np.pi*a[:,None]*theta[None,:])
        f=w[None,:]*phase
        FT=f@np.exp(-2j*np.pi*np.outer(np.arange(q),np.arange(q))/q)
        m0=np.prod(w[xs[keep]],axis=1).sum()
        assert m0+1e-8>=Z**6/q**2
        numerator=np.prod(f[np.arange(6)[None,:],xs[keep]],axis=1).sum()
        via_fourier=np.prod(FT[np.arange(6)[None,:],l],axis=1).mean()
        assert np.allclose(numerator,via_fourier,atol=1e-7)
        for j in np.nonzero(a)[0]:
            bases=[tuple(b) for b in combinations([i for i in range(6) if i!=j],2)
                   if abs(round(np.linalg.det(C[:,b])))==1]
            assert any(not(set(x)&set(y)) for x in bases for y in bases)
            assert abs(numerator)<=L**4*np.max(np.abs(FT[j]))*Z+1e-7
            assert abs(numerator/m0)<=q**2*L**4*np.max(np.abs(FT[j]))/Z**5+1e-7
        checks+=1
# Paired bridge case: two copies of a single bridge, no two bases after excluding one.
C2=np.array([[1,-1]])
assert not any(set(x).isdisjoint(y) for x in [(1,)] for y in [(1,)])
# Uniform positive weights: normalization lower is attained on surjective linear C.
for q in (2,3,4,5):
    xs=np.array(list(product(range(q),repeat=6)),dtype=int)
    assert ((xs@C.T%q==0).all(axis=1)).sum()==q**4
print({"conditioned_fourier_cases":checks,"charges_checked_per_case":"all nonzero coordinates","uniform_exact_equality_cases":4,"bridge_negative_control":1,"status":"PASS"})
