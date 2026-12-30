#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite instrument identity, contraction, and low-rank aggregation controls."""
import json
from itertools import product
import numpy as np
rng=np.random.default_rng(20261230)
instrument_checks=0
for n in (3,5,8):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    U=np.linalg.qr(z)[0]
    vals=rng.uniform(size=(3,n));vals=vals/(1+vals.sum(axis=0))
    A=[np.diag(v) for v in vals]
    K=[a@U for a in A]
    assert np.linalg.norm(sum(a@a for a in A),2)<=1+1e-12
    X=np.eye(n);prev=float(np.trace(X).real)
    for r in range(1,6):
        X=sum(k@X@k.conj().T for k in K)
        total=0.0
        for w in product(range(len(K)),repeat=r):
            B=np.eye(n,dtype=complex)
            for i in w:B=K[i]@B
            total+=float(np.linalg.norm(B,'fro')**2)
        tr=float(np.trace(X).real)
        assert abs(total-tr)<1e-10 and tr<=prev+1e-12
        prev=tr;instrument_checks+=1

rank_checks=0
for n in (6,10,16):
    for k in range(1,n):
        B=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        u,s,v=np.linalg.svd(B,full_matrices=False)
        R=(u[:,:k]*s[:k])@v[:k]
        err=np.linalg.svd(B-R,compute_uv=False).sum()
        nuc=s.sum();hs=np.linalg.norm(B,'fro')
        assert nuc<=np.sqrt(k)*hs+(1+np.sqrt(k))*err+1e-10
        rank_checks+=1
print(json.dumps({'instrument_subtrace_and_word_identity_checks':instrument_checks,'low_rank_aggregation_checks':rank_checks,
 'scope':'finite actual matrix identities and low-rank arithmetic only'},sort_keys=True, indent=2))
