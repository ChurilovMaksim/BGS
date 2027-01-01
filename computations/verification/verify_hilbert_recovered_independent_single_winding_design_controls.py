#!/usr/bin/env python3
"""Independent finite arithmetic/stabilized norm checks (not native simulation)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,sys,math
import numpy as np
from fractions import Fraction
rng=np.random.default_rng(26575)
# Elementary exact algebraic majorants, no numerical tiny-tau approximation.
assert 6**3<4**4
assert 5*(1-Fraction(100,10**64))>1
# λ in (5,6), Bernoulli gives λ*(1-10^-64)^100>1.
params=0
for d in range(1,1001):
    K=B=8*(d+10)
    assert Fraction(99,100)*K/2>1
    assert Fraction(3,4)*K>4*(d+8)
    assert Fraction(B,2)>3*(d+8)
    assert Fraction(3,2)*(d+8)-1>d
    assert Fraction(3,2)*(d+8)-Fraction(5,2)>d
    params+=1
# small unitary Weyl one-design and convex perturbations, exact diamond upper via n times induced HS
cases=0;worst=0.0
for n in (2,3,4,5,7,9):
    I=np.eye(n);dim=n*n
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    X=np.roll(I,1,axis=0)
    W=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a in range(n) for b in range(n)]
    # vec order column-major: conjugation as conjugate(U)⊗U
    D=np.outer(I.reshape(-1,order='F'),I.reshape(-1,order='F'))/n
    Phi=sum(np.kron(w.conj(),w) for w in W)/len(W)
    assert np.linalg.norm(Phi-D,2)<1e-12
    for p in (1e-1,1e-3,1e-5):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0]
        T=p*(np.kron(U.conj(),U)-D)
        norm=np.linalg.norm(T,2)
        assert abs(norm-p)<1e-12
        for anc in (1,n,n+2):
            # random rank-one cross input |u><v| with reference > n allowed.
            u=rng.normal(size=(n,anc))+1j*rng.normal(size=(n,anc));u/=np.linalg.norm(u)
            v=rng.normal(size=(n,anc))+1j*rng.normal(size=(n,anc));v/=np.linalg.norm(v)
            Q=np.outer(u.ravel(),v.ravel().conj()).reshape(n,anc,n,anc)
            R=np.empty_like(Q)
            for i in range(anc):
                for j in range(anc):
                    V=Q[:,i,:,j]
                    R[:,i,:,j]=(T@V.reshape(-1,order='F')).reshape(n,n,order='F')
            op=np.linalg.svd(R.reshape(n*anc,n*anc),compute_uv=False).sum()
            rat=op/(n*norm)
            assert rat<=1+1e-12
            worst=max(worst,rat);cases+=1
print(json.dumps(dict(status='PASS',parameter_cases=params,finite_stabilized_cases=cases,worst_trace_to_n_hs_bound=worst,scope='parameter margins and finite normalized unitary channel controls only'),sort_keys=True,indent=2))
