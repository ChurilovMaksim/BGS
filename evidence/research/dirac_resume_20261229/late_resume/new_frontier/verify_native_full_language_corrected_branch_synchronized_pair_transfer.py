#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite tensor coefficient, CP contraction and scale controls only."""
from fractions import Fraction as Q
import json
import numpy as np
rng=np.random.default_rng(20261230)
cp_checks=0
for n in (3,5,8):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(z)[0]
    for _ in range(5):
        a=rng.uniform(size=(3,n));a=a/(1+a.sum(axis=0))
        K=[np.diag(v)@U for v in a]
        S=sum(np.kron(k,k.conj()) for k in K)
        assert np.linalg.norm(S,2)<=1+1e-12
        cp_checks+=1
# Formal truncated tensor coefficient cancellation is degreewise.
tensor_checks=0
for a in range(-5,6):
    for b in range(-5,6):
        u=[Q(a),0,0,0];v=[Q(b),0,0,0]
        out=[sum(u[j]*v[i-j] for j in range(i+1)) for i in range(4)]
        assert out==[Q(a*b),0,0,0];tensor_checks+=1
assert 4*Q(1,100)+Q(1,1000)<1
print(json.dumps({'cp_hs_contraction_checks':cp_checks,'tensor_coefficient_checks':tensor_checks,'scale_margin':'PASS',
 'scope':'finite synchronized tensor controls only'},sort_keys=True,indent=2))
