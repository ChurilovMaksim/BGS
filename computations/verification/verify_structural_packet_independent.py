#!/usr/bin/env python3
"""Independent degree/torsion, partition, and collision checks for TRACE2027."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd

G = tuple(product(range(4), repeat=2))
ROOT = ((1,0),(0,1),(-1,0),(0,-1))


def square_ft(f,chi):
    a=b=0
    for (x,y),(u,v) in zip(G,f):
        c,d=ROOT[(x*chi[0]+y*chi[1])%4]
        a+=u*c-v*d
        b+=v*c+u*d
    return a*a+b*b


def parts(k):
    if k==0:
        yield []
        return
    for p in parts(k-1):
        for j in range(len(p)):
            yield p[:j]+[p[j]+[k-1]]+p[j+1:]
        yield p+[[k-1]]


def spline(x,L,s=4):
    # Circular convolution of s centered length-1/L boxes; at most s+1 overlaps.
    x=F(x)%1
    return L*sum(F((-1)**j*comb(s,j),factorial(s-1))*max(L*(x+w)+F(s,2)-j,0)**(s-1)
                 for j in range(s+1) for w in (-1,0,1))


def main():
    f=tuple(((x+y)%3-1,(x*y+x)%5-2) for x,y in G)
    b=sum(u*u+v*v for u,v in f)
    dfts={c:square_ft(f,c) for c in G}
    assert sum(dfts.values())==len(G)*b
    modes=((4,0),(2,-2),(0,3),(1,-3),(6,2),(4,4))
    for k,j in modes:
        d=gcd(k,j)
        avg=F(sum(dfts[((k*x+j*u)%4,(k*y+j*v)%4)] for x,y in G for u,v in G),len(G)**2)
        assert avg<=gcd(d,4)**2*b<=d*d*b
        if d%2==1:
            assert avg==b
    for l in (8,9,10):
        for t in (F(k,77) for k in range(77)):
            vals=[spline(t-F(i,l),l)/l for i in range(l)]
            assert sum(vals)==1 and min(vals)>=0 and max(vals)<=1
            assert sum(v!=0 for v in vals)<=5
    zeros=0
    for k in range(2,7):
        zs=[z for z in product((-1,0,1), repeat=k) if sum(z)==0]
        for p in parts(k):
            bins=Counter(tuple(not sum(z[i] for i in block) for block in p) for z in zs)
            for pattern,count in bins.items():
                z=sum(pattern);u=len(p)-z
                if u>0:
                    assert u>=2 and count<=3**(k-z-1)
                    zeros+=1
    print("PASS independent nonprimitive alias Fourier second moments:",len(modes))
    print("PASS exact cardinal B-spline translations: 231; counted nonzero zero-strata:",zeros)


if __name__=="__main__":
    main()
