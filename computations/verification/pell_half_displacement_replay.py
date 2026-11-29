#!/usr/bin/env python3
"""Exact small-torus carry/lag replay; no classical or quantum trace asserted."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import gcd
from fractions import Fraction as F


def step(x, y):
    return 3*x + 4*y, 2*x + 3*y


def center(x, m):
    return (x + m//2) % m - m//2


def cross(a, b, z):
    return (b[0]-a[0])*(z[1]-a[1]) - (b[1]-a[1])*(z[0]-a[0])


def verify():
    vertices = [(-8,-6),(-6,-6),(0,-2),(8,4),(8,6),(6,6),(0,2),(-8,-4)]
    edges = list(zip(vertices, vertices[1:] + vertices[:1]))
    # Check the polygon from the signed sums of the four generating vectors.
    from itertools import product
    gens = ((3,2),(4,3),(1,0),(0,1))
    ends = {(sum(t*x for t,(x,_) in zip(e,gens)),
             sum(t*y for t,(_,y) in zip(e,gens)))
            for e in product((-1,1), repeat=4)}
    assert set(vertices) <= ends
    assert all(cross(a,b,p)>=0 for a,b in edges for p in ends)
    alphabet = {(x//2,y//2) for x in range(-8,9,2) for y in range(-6,7,2)
                if all(cross(a,b,(x,y))>0 for a,b in edges)}
    assert len(alphabet) == 11
    total, observed = 0, set()
    for r in (1,3,5,7):
        u,v = 1,0
        for _ in range(r):
            u,v = u+2*v,u+v
        # Every point in ker(J+I) lies on the (4v)-grid, since
        # J+I = 2v [[2v,2u],[u,2v]], with inner determinant 2.
        m = 4*v
        kvals = []
        for x in range(m):
            for y in range(m):
                if (u*x+2*v*y)%2 == 0:
                    kvals.append((center(x,m),center(y,m)))
        assert len(kvals) == 8*v*v
        lag_counts = [0]*r
        for x,y in kvals:
            a,b=x,y
            for j in range(1,r+1):
                p,q=step(a,b)
                c,d=center(p,m),center(q,m)
                carry=((p-c)//m,(q-d)//m)
                assert carry in alphabet
                if 16*max(abs(a),abs(b))<=m or 16*max(abs(c),abs(d))<=m:
                    assert carry == (0,0)
                total += 1
                observed.add(carry)
                if j<r and (c,d)==(x,y):
                    lag_counts[j]+=1
                a,b=c,d
            assert (a,b)==(center(-x,m),center(-y,m))
        for j in range(1,r):
            g=gcd(r,j)
            ug,vg=1,0
            for _ in range(g):
                ug,vg=ug+2*vg,ug+vg
            assert lag_counts[j] == (4 if (j//g)%2 else 8*vg*vg)
    assert alphabet==observed
    # Rational bounds on the growth rate: rho(M(1/15)) = (13+sqrt(19))/15.
    # Want log(rho)+log(15)/4 < .823068 and normalized saving > .06615.
    def ln_bounds(x):
        # log x = 2 atanh((x-1)/(x+1)); all inputs here exceed 1.
        z=(x-1)/(x+1)
        lo=2*sum((z**(2*j+1)/F(2*j+1) for j in range(150)), F(0))
        return lo,lo+2*z**301/(301*(1-z*z))
    assert F(4358898,1000000)**2 < 19 < F(4358899,1000000)**2
    rho_hi=(13+F(4358899,1000000))/15
    e_hi=ln_bounds(rho_hi)[1]+ln_bounds(F(15))[1]/4
    h_lo=ln_bounds(3+2*F(1414213562373,10**12))[0]
    assert F(1414213562373,10**12)**2<2
    assert e_hi < F(823068,10**6)
    assert 1-2*e_hi/h_lo > F(6615,100000)
    # Outward rational comparisons for the separate spherical-transfer lemma.
    d=F("0.10732")
    ell=F(32,33)*(F("0.379")*F("3.90774")-F(113,6250)*F("45.92526"))
    a,b,c=map(F,("0.7943465","0.607465","0.99856"))
    assert a*a<ell and 1-ell<b*b and 1-d*d/4<c*c
    q=(1-d*d/2)*a-d*b*c
    upper=F("0.68910")
    assert q>0 and q*q>F("0.52515") and 1-q*q<upper*upper
    assert 2-2*upper>F("0.7885")**2
    n=1
    v=0
    for _ in range(207):
        n,v=n+2*v,n+v
    angle=2*F(22,7)*414*16/n
    assert F("0.8446")*(2-angle*angle/2)-1>upper
    print(f"carry alphabet={len(alphabet)}; exact checks={total}; lag and rational exponent checks OK")


if __name__ == "__main__":
    verify()
