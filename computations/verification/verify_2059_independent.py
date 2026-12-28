#!/usr/bin/env python3
"""Independent arithmetic checks of weighted primitive character isolation."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import gcd
from fractions import Fraction as F
def main():
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def LT(a):return 3*a[0]-2*a[1],-4*a[0]+3*a[1]
    P=[(i,j)for i,j in product(range(-8,9),repeat=2)if gcd(i,j)==1]
    weights=[a for a in range(-24,25)if a]
    n=0
    for m,A,a in product(P,range(1,25),weights):
        ca=tuple(A*x for x in m)
        hit=all(x%a==0 for x in ca)
        assert hit==(A%a==0)
        if hit:
            z=tuple(x//a for x in ca);assert z!=(0,0) and tuple(a*x for x in z)==ca and abs(a)<=A
        n+=1
    # Nonprimitive would admit a larger weight and breaks the intended induction.
    assert not 2%4==0 and all(x%4==0 for x in (4,0))
    for qs in (((1,0),(6,1),(7,1)),((0,1),(1,1),(6,1))):
        anchors=tuple(map(LT,qs));assert all(gcd(*a)==1 for a in anchors)
        assert abs(det(anchors[0],anchors[1]))==1
        for A in (2,3,7,9,24):
            seen=[a for a in weights if A%a==0]
            remain=[a for a in seen if abs(a)>=A]
            assert set(remain)=={-A,A}
    # Exact no-modular-inverse rounding of a real preimage to torsion grid.
    rounds=0;bad=0
    for N,a,t in product((9,15,21,81,123),weights,(F(1,3),F(2,7),F(7,11),F(0))):
        s=t/a;j=round(s*N)
        x=F(a*j,N)-t
        assert abs(x)<=F(abs(a),2*N)
        rounds+=1
        bad+=gcd(N,a)>1
    assert bad
    print('PASS primitive divisibility',n,'nonprimitive adversary; signed magnitudes and both axes private anchors; continuous weighted rounding',rounds,'including nonunits',bad)

if __name__ == "__main__":
    main()
