#!/usr/bin/env python3
"""Finite arithmetic controls for the symbolic (not numerical) prime budget."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import itertools, math
# Q(sqrt2) at p=7 has two residue embeddings ±3; sqrt2−3 vanishes at one only.
p=7
assert 3**2%p==2 and (-3)%p!=3%p
assert (3-3)%p==0 and (-3-3)%p!=0
assert (9-2)%p==0 and (9-2)%(p*p)!=0 # norm of sqrt2−3 =7
assert (p*p)%(p*p)==0 # norm of p, both places
for d in range(1,9):
    for B in range(1,13):
        for P in range(2*B+1,2*B+8):
            assert P**d>(2*B)**d
            # Integer multiples in a bounded window cannot be a nonzero norm coefficient.
            assert all(k==0 for k in range(-2,3) if abs(k*P**d)<=(2*B)**d)
# Coefficient reduction discontinuous despite archimedean convergence.
P=7*11*13
for j in range(1,30):
    q=1+j*P
    assert math.gcd(q,P)==1
    assert all(pow(q,-1,p)==1 for p in (7,11,13))
    assert Q(1,q)<Q(1,j)
# Sample exact denominator-clear polynomial norm expansions over Q(sqrt2):
# b(t)=u(t)+sqrt2 v(t), norm b=u^2−2v^2 coefficientwise.
def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
for u in itertools.product(range(-3,4),repeat=2):
    for v in itertools.product(range(-3,4),repeat=2):
        norm=[x-2*y for x,y in zip(mul(u,u),mul(v,v))]
        if any((u[k]+3*v[k])%7 for k in range(2)):continue
        assert all(x%7==0 for x in norm)
        if all((u[k]-3*v[k])%7==0 for k in range(2)):
            assert all(x%49==0 for x in norm)
print("PASS: one-place versus all-place norm divisibility, bounded degree-power product, exact rational discontinuity checks")
