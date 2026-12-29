#!/usr/bin/env python3
"""Exact finite crowding/quantile fixtures, not a proof of native BGS.
Rational box densities include adversarial ties, wrap, and endpoint deficits.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as F
from math import prod
from random import Random


def falling(n, p):
    return prod(range(n-p+1, n+1)) if n >= p else 0


def crowd_test(rng):
    cases = 0
    for n in (11,23,41):
        for d in (1,2,4):
            w = [F(d*d,(d+min(j,n-1-j))**2) for j in range(n)]
            assert sum(w) <= 4*d
            for pattern in range(10):
                pts=[rng.randrange(n) for _ in range(n)] if pattern>=2 else (
                    list(range(n)) if pattern == 0 else [0]*n)
                c=[pts.count(j) for j in range(n)]
                for p in (2,3,5,7):
                    moment=sum(v**p for v in c)
                    readout=sum(u*v for u,v in zip(w,c))
                    assert readout**p <= sum(w)**(p-1)*sum(u*v**p for u,v in zip(w,c))
                    assert readout**p <= (4*d)**(p-1)*moment
                    lhs=sum(falling(v,p) for v in c)
                    assert 2**p*lhs+(2*p)**(p-1)*n >= moment
                    cases+=1
    return cases


def split_arc(center,radius,n):
    low=(center-radius)%n
    high=low+2*radius
    if high<=n:
        return [(low,high)]
    return [(low,F(n)),(F(0),high-n)]


def overlap(a,b):
    return max(0,min(a[1],b[1])-max(a[0],b[0]))


def quantile_test(pts):
    n=len(pts)
    ell=F(1,11)
    eta=ell/(8*n)
    d=ell/2
    # A range of attenuations obeys n_{d-eta} <= h <= n_d.
    rad=[d-eta*F((j%5),4) for j in range(n)]
    arcs=[a for x,c in zip(pts,rad) for a in split_arc(x,c,n)]
    assert F(n)-sum(hi-lo for lo,hi in arcs)/ell<=2*n*eta/ell<F(1,2)
    cut=None
    for j in range(10*n):
        y=F(j,10)
        mass=sum(overlap(a,b) for a in arcs for b in split_arc(y,2*ell,n))/ell
        if mass<F(1,2):
            cut=y
            break
    assert cut is not None
    ys=[(x-cut)%n for x in pts]
    assert all(ell<x<n-ell for x in ys)
    changes=defaultdict(int)
    for x,c in zip(ys,rad):
        changes[x-c]+=1
        changes[x+c]-=1
    pos=F(0)
    weight=0
    mass=F(0)
    j=1
    recovered=[]
    for end,increment in sorted(changes.items()):
        nextmass=mass+F(weight)*(end-pos)/ell
        while j<=n and F(2*j-1,2)<=nextmass:
            assert weight>0 and F(2*j-1,2)>mass
            recovered.append(pos+(F(2*j-1,2)-mass)*ell/weight)
            j+=1
        weight+=increment
        mass=nextmass
        pos=end
    assert j==n+1 and weight==0
    assert all(abs(a-b)<=d for a,b in zip(sorted(ys),recovered))


def main():
    rng=Random(20261228)
    counts=crowd_test(rng)
    qcases=0
    for n in (5,11,41):
        for pts in ([F(i) for i in range(n)],
                    [F(0)]*n,
                    [F(1,1000),F(n)-F(1,1000)]*(n//2)+[F(0)],
                    [F((i%3)*137,773) for i in range(n)]):
            quantile_test(pts)
            qcases+=1
        for _ in range(20):
            quantile_test([F(rng.randrange(10*n),10) for _ in range(n)])
            qcases+=1
    # If total deficit exceeds half a label the last half-integer quantile can fail.
    assert F(41)-F(3,4)<F(81,2)
    # Strictly above the exponent threshold; test both p=2 and cases needing p>2.
    for a,b,p in ((F(4,5),F(3,5),2),(F(3,5),F(3,5),4),(F(1,4),F(4,5),17)):
        rho=p*(a+b-1)-b
        e=rho/(4*p)
        kappa=p*(a-e)-1-(p-1)*(1-b+e)
        assert rho>0 and kappa==rho-(2*p-1)*e>0
    print("PASS exact weighted cell and falling-factorial bounds:",counts)
    print("PASS exact periodic-cut unnormalized half-integer quantile reconstructions:",qcases)
    print("PASS strict exponent budget, missing-mass adversary; no asymptotic or BGS evaluation.")


if __name__=="__main__":
    main()
