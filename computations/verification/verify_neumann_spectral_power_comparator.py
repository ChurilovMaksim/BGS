#!/usr/bin/env python3
"""Finite determinant correction, power-prefix and algebraic charge guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
from itertools import product
rng=np.random.default_rng(20261227)
cases=0
for N in (3,5,11,41):
    for _ in range(50):
        # Finite same-determinant target sharing an eigenbasis; use any
        # nearby pair (not a numerical search for enormous literal powers).
        angles=rng.uniform(-np.pi,np.pi,N)
        U=np.exp(1j*angles)
        k=int(rng.integers(1,100))
        actual=np.exp(1j*k*angles)
        target=actual*np.exp(1j*rng.uniform(-1e-4,1e-4,N))
        target*=np.exp(1j*np.angle(np.prod(U)/np.prod(target))/N)
        alpha=target[-1]/actual[-1]
        args=np.angle(alpha*actual/target)
        xi=alpha*np.exp(-1j*np.mean(args))
        W=xi*actual
        err=np.max(np.abs(actual/actual[-1]-target/target[-1]))
        assert np.max(np.abs(W-target)) < 3*err+5e-14
        assert abs(np.prod(W)-np.prod(U))<2e-10
        assert abs(xi**N*np.prod(U)**(k-1)-1)<2e-9
        for m in (-10,-1,1,7,17):
            assert np.max(np.abs(W**m-target**m))<=abs(m)*np.max(np.abs(W-target))+2e-13
        cases+=1
for k,a,b in product(range(1,12),range(-8,9),range(-8,9)):
    assert (k*a==k*b)==(a==b)
    cases+=1
print(f"PASS: {cases} independent finite determinant, telescope and charge scaling checks")
