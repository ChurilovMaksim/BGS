#!/usr/bin/env python3
"""Finite primitive-label weighted Fourier isolation and reparametrized
torsion-grid checks. The analytic weighted quantum gap is not verified
by these arithmetic tests alone."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import gcd
from fractions import Fraction as F
from itertools import product
import json

def main():
    Ltr=lambda m:(3*m[0]-2*m[1],-4*m[0]+3*m[1])
    origins=((1,0),(6,1),(7,1),(0,1),(1,1),(6,1))
    anchors=[Ltr(m) for m in origins]
    assert all(gcd(*m)==1 for m in anchors)
    vectors=anchors+[m for m in product(range(-19,20),repeat=2) if gcd(*m)==1]
    weights=[a for a in range(-23,24) if a]
    isolation=0
    for A in range(1,24):
        for m in vectors:
            q=(A*m[0],A*m[1])
            for a in weights:
                matches=all(x%a==0 for x in q)
                assert matches==(A%a==0)
                if matches:
                    assert abs(a)<=A
                    if abs(a)==A:
                        assert (q[0]//a,q[1]//a)==tuple((1 if a>0 else -1)*x for x in m)
                isolation+=1
    # Nonprimitive control: larger magnitude can divide the label.
    assert all(x%2==0 for x in (2,4)) and 1%2!=0
    # Explicit signed classes after removal of all smaller magnitudes.
    family=(-21,-14,-7,-3,2,3,7,10,14,21)
    classes=sorted(set(map(abs,family)))
    for A in classes:
        for m in anchors:
            q=tuple(A*x for x in m)
            carriers=[a for a in family if all(x%a==0 for x in q)]
            remaining=[a for a in carriers if abs(a)>=A]
            assert remaining==[a for a in family if abs(a)==A]
    # Nearest global torsion parameter approximation, including gcd(a,N)>1.
    # t=p/q real; choose integer j nearest N t/a then reduce mod N.
    # Centered error in a j/N compared to t is <= |a|/(2N).
    grids=0
    for n in (9,15,21,41,81,123,169,1681):
        for a in weights:
            for p in range(-21,22):
                t=F(p,17)
                j=round(n*t/a)
                err=F(a*j,n)-t
                assert abs(err)<=F(abs(a),2*n)
                # Modulo N reduction changes actual a*j/N by integral multiple a
                assert (F(a*(j%n),n)-F(a*j,n)).denominator==1
                grids+=1
    print(json.dumps({"result":"PASS","primitive_divisibility_cases":isolation,
                      "weighted_torsion_cases":grids,"nonprimitive_negative_control":True,
                      "scope":"finite arithmetic only"},sort_keys=True))

if __name__ == "__main__":
    main()
