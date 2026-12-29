#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite noncommutative defect expansion, free-interval and diagonal controls."""
from itertools import product
from fractions import Fraction as Q
import json
import random
import sympy as sp
rng=random.Random(20261230)
word_checks=0
for _ in range(5):
    C=sp.Matrix(2,2,lambda i,j:sp.Rational(rng.randint(-3,3),4))
    D=sp.Matrix(2,2,lambda i,j:sp.Rational(rng.randint(-3,3),5))
    for r in range(1,8):
        ans=sp.zeros(2)
        for bits in product((False,True),repeat=r):
            v=sp.eye(2)
            for b in bits:v=(D if b else C)*v
            ans+=v
        assert ans==(C+D)**r
        word_checks+=1

# <=2 defects leave one long free interval, exactly as the trace split uses.
interval_checks=0
for s in range(1,60):
    r=3*s+2
    for i in range(-1,r):
        for j in range(i+1,r+1):
            defects=[k for k in (i,j) if 0<=k<r]
            runs=[b-a-1 for a,b in zip([-1]+defects,defects+[r])]
            assert max(runs)>=s
            interval_checks+=1

# Finite Cauchy and AM-GM diagonal controls for nonnegative aperture vectors.
diag_checks=0
for _ in range(500):
    a=[Q(rng.randint(0,5),10) for _ in range(3)]
    b=[Q(rng.randint(0,5),10) for _ in range(3)]
    x=sum(a[i]*b[i] for i in range(3)); c=sum(v*v for v in a); d=sum(v*v for v in b)
    assert x*x<=c*d
    u=Q(rng.randint(0,8),8);v=Q(rng.randint(0,8),8)
    assert 2*u*v*x<=u*u*c+v*v*d
    diag_checks+=2
assert Q(4,10)**2*Q(11,2)<1
assert 3*Q(1,2)>1 # N² times epsilon³ has exponent <1
print(json.dumps({'exact_defect_word_expansion_checks':word_checks,'free_interval_checks':interval_checks,
 'same_geometry_cauchy_agm_checks':diag_checks,'scope':'finite noncommutative and arithmetic controls only'},sort_keys=True, indent=2))
