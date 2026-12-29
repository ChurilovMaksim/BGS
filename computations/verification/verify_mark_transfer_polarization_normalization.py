#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact algebraic controls for flat transverse trace and root normalization.
No finite computation proves the literal nonlinear marked transfer or trace ideal bound."""
from fractions import Fraction as Q
from itertools import product
import json

def flat():
    n=0
    for L, A, B, k in product([Q(5),Q(6),Q(25),Q(36),Q(125)],[Q(-4),Q(-1,3),Q(0),Q(2,7),Q(7)],[Q(-3),Q(1,2),Q(0),Q(3,5)],[Q(1),Q(3,7),Q(41,2)]):
        # A B denote epsilon*c*alpha and epsilon*c*beta. The exponent in
        # B translation is iAz-iAB/2; fixed point of z/L-B is below.
        z=-B/(1-1/L)
        assert z==z/L-B
        phase=A*z/L-A*B/2
        assert phase==-(A*B/2)*(1+1/L)/(1-1/L)
        jac=1-1/L
        # Flat triangular ratio between full half-density and metaplectic weight.
        assert jac*(1/jac)**2==1/jac
        # Difference of full phase and left-ordered outer projection phase.
        assert phase-(-A*B/2)==-A*B/L/(1-1/L)
        n+=1
    return n

def scaling():
    n=0
    for N in [41,1681,68921]:
        for k in range(1,9):
            for m in [5*N//4+1,3*N//2,7*N//4]:
                for b in [Q(0),Q(1,7),Q(-3,19),Q(1,2)]:
                    # exact mark counts k roots versus m root rotations
                    p=m*b; mark=k*b;assert m*mark==k*p
                    assert Q(1,N*N)*p*p==Q(m*m,k*k*N*N)*mark*mark
                    n+=1
    return n
x=flat();y=scaling()
print(json.dumps({'flat_fixed_kernel_phase_jacobian_checks':x,'exact_root_normalization_checks':y},sort_keys=True))
