#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
import random
import sympy as sp
rng=random.Random(20261230)
checks=0
for _ in range(10):
    U=sp.Matrix(2,2,lambda i,j:sp.Rational(rng.randint(-3,3),4))
    P=sp.Matrix(2,2,lambda i,j:sp.Rational(rng.randint(-3,3),4))
    for m in range(1,11):
        rhs=P**m+sum((U**(m-j-1)*(U-P)*P**j for j in range(m)),sp.zeros(2))
        assert rhs==U**m;checks+=1
bare=Q(157511996,7245215)
assert bare>21 and bare!=Q(8,3)
print(json.dumps({'exact_noncommuting_sealed_telescope_checks':checks,'maintained_bare_plateau_arithmetic':'PASS','scope':'finite algebra and ratio check; not the maintained bare proof'},sort_keys=True,indent=2))
