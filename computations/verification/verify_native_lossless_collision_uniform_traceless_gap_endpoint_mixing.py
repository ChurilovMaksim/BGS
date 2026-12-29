#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite endpoint weight factorization, replacement and traceless HS controls."""
from fractions import Fraction as Q
from itertools import product
import json
import random
import numpy as np
rng=random.Random(20261230);nr=np.random.default_rng(20261230)

# Exact independent-middle square categorical weight factorization.
weight_checks=0
for q in range(2,5):
    probs=[Q(1,q)]*q
    for L in (1,2):
        for G in (1,2,3):
            mu=Q(1,q**L);total=Q(0)
            for middle in product(range(q),repeat=G):
                total+=Q(1,q**(2*L+G))
            assert total==mu*mu
            weight_checks+=1

# Replacement map bound on traceless HS, and exact normalization / factorization.
replacement_checks=0
for n in (3,5,9):
    for _ in range(10):
        z=nr.normal(size=(n,n))+1j*nr.normal(size=(n,n));z=(z+z.conj().T)/2;z-=np.trace(z)/n*np.eye(n)
        E=np.eye(n)+.01*z/np.linalg.norm(z,2)
        q=nr.normal(size=(n,n))+1j*nr.normal(size=(n,n));rho=q@q.conj().T;rho/=np.trace(rho);rho=.99*np.eye(n)/n+.01*rho
        delta=max(np.linalg.norm(E-np.eye(n),2),np.linalg.svd(rho-np.eye(n)/n,compute_uv=False).sum())
        # Project superoperator to traceless Hilbert-Schmidt space.
        I=np.eye(n).ravel(order='F');P=np.eye(n*n)-np.outer(I,I.conj())/n
        T=np.outer(rho.ravel(order='F'),E.ravel(order='F').conj())
        assert np.linalg.norm(T@P,2)<=delta+np.sqrt(n)*delta**2+1e-10
        assert abs(np.trace(E)-n)<1e-10 and abs(np.trace(rho)-1)<1e-10
        replacement_checks+=1
print(json.dumps({'exact_middle_weight_sum_checks':weight_checks,'replacement_traceless_hs_checks':replacement_checks,
 'scope':'finite weight and replacement-channel algebra only'},sort_keys=True,indent=2))
