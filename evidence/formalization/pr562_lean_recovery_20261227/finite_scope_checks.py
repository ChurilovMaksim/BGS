#!/usr/bin/env python3
"""Independent exact finite scalar checks for three proof-only repairs at PR #562.
This does not certify the full nonlinear analysis, CI, or a full Lean build.
"""
from fractions import Fraction
from math import gcd
from itertools import product
from collections import Counter
import json
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
# For odd d and unit t, any nonzero difference Delta induces a nontrivial
# linear character of (Z/d)^2; over a composite d this need not be primitive.
# Exact affine residue histograms confirm the subgroup multiplicities.
coeff=hist=0
for d in (1,3,5,7,9,15,21,25,27,35,41):
    for t in range(d):
        if gcd(t,d)!=1:
            continue
        for da,db in product(range(d),repeat=2):
            A=(-2*t*da)%d
            B=(4*t*db)%d
            g=gcd(gcd(A,B),d)
            assert (g==d)==(da==db==0)
            coeff+=1
            if d<=9:
                for ba,bb in ((0,0),(1,0),(0,1),(1,1)):
                    c=(-t*(da*da-2*db*db)-2*(ba*da+2*bb*db))%d
                    direct=Counter((A*x+B*y+c)%d for x,y in product(range(d),repeat=2))
                    expected=Counter({(c+j*g)%d:d*g for j in range(d//g)})
                    assert direct==expected
                    # If g<d the sum of character values on this affine subgroup
                    # is exactly zero by the finite geometric-series formula.
                    # If g=d, Delta=0 and the contribution equals d^2.
                    if g==d:
                        assert c==0 and direct==Counter({0:d*d})
                    hist+=1
# Exact integral Pell norm and polarization identity.
P=[(1,0)]
for _ in range(120):
    x,y=P[-1]
    P.append((3*x+8*y,x+3*y))
for x,y in P:
    assert x*x-8*y*y==1
pell=0
for i,j in product(range(len(P)),repeat=2):
    x,y=P[i]; a,b=P[j]
    assert x*a-8*y*b==P[abs(i-j)][0]
    pell+=1
# Rational weights sum to one even for p outside [0,1], just as Lean theorem.
activation=0
for p in (Fraction(-2),Fraction(-1,3),Fraction(0),Fraction(1,7),
          Fraction(1,3),Fraction(1,2),Fraction(1),Fraction(4,3),Fraction(7,2)):
    ws=[Fraction(1)]
    for h in range(11):
        assert len(ws)==2**h and sum(ws)==1
        activation+=1
        ws=[p*x for x in ws]+[(1-p)*x for x in ws]
print(json.dumps({'arithmetic':'exact integers/Fraction','composite_Gauss_difference_coefficients':coeff,
                  'affine_residue_histograms':hist,'Pell_inner':pell,
                  'Pell_norm':len(P),'activation_normalization':activation,
                  'scope':'finite scalar controls only; no native asymptotic or full Lean build','status':'PASS'},sort_keys=True))
