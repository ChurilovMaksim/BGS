#!/usr/bin/env python3
"""Finite ring geometry and physical-adjoint arithmetic controls; no native asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
import json
import math
import random
from fractions import Fraction as F


def ceil(x):
    return -(-x.numerator // x.denominator)


def gaps(a, n):
    return [b-c for c,b in zip(a,a[1:]+[a[0]+n])]


def distance(a,b,n):
    x=abs(a-b)%n
    return min(x,n-x)


def check(a, R):
    a=sorted(a)
    n=len(a)
    L=ceil(R)+2
    assert 2<=R<=F(n,4)
    M=sum((max(F(0),d-1) for d in gaps(a,n)),F(0))
    assert 2*M==sum(map(lambda d:abs(d-1),gaps(a,n)))
    # Exact event intervals of the shifted cell partition; pick minimum holes.
    events=sorted(set([F(0),F(1)]+[p%1 for p in a]))
    best=None
    for x,y in zip(events,events[1:]):
        z=(x+y)/2
        cells={}
        for i,p in enumerate(a):
            k=int((p-z)%n)
            cells.setdefault(k,i)
        h=n-len(cells)
        if best is None or h<best[0]:
            best=(h,sorted(cells.values()),z,cells)
    h,good,z,cells=best
    assert h<=M
    g=[a[i] for i in good]
    G=sum((abs(d-1) for d in gaps(g,n)),F(0))
    assert G<=2*M+h<=3*M
    goodset=set(good)
    pairs=[(i,j) for i in range(n) for j in range(n) if distance(a[i],a[j],n)<=R]
    assert abs(len(pairs)-2*n*R)<=5*n+8*M*L+M**2
    bad_pairs=[(i,j) for i,j in pairs if i not in goodset or j not in goodset]
    assert len(bad_pairs)<=2*h*(2*L+1)+h*h
    ind={i:k for k,i in enumerate(good)}
    for i,j in pairs:
        if i!=j and i in ind and j in ind:
            t=len(g)
            k=(ind[j]-ind[i])%t
            assert min(k,t-k)<=L
    # Rational repeated-label cyclic gap-sum bound.
    gg=gaps(g,n)
    for k in range(1,L+1):
        tot=sum((abs(sum((gg[(i+j)%len(g)]-1 for j in range(k)),F(0)))
                 for i in range(len(g))),F(0))
        assert tot<=k*G
    for q in (-11,-3,-1,0,1,3,11):
        D=sum(abs(cmath.exp(2j*math.pi*q*float((a[i]-a[j])%1))-1)**2 for i,j in pairs)
        rhs=float(12*math.pi*abs(q)*M*L*(L+1)+8*M*(2*L+1)+4*M*M)
        assert D<=rhs+1e-10
        tr=sum(cmath.exp(2j*math.pi*q*float((a[i]-a[j])%1)) for i,j in pairs)
        assert abs(tr.imag)<1e-10*len(pairs)
        assert abs(D-2*(len(pairs)-tr.real))<1e-9*len(pairs)
    # Exact tent-weight pair rank and chronological series (nonnegative Fourier).
    f=lambda t:max(F(0),1-abs(t))
    rank=sum(f(distance(a[i],a[j],n)/R) for i in range(n) for j in range(n))
    # Explicit bound from proof: Riemann grid <=N; pair Lipschitz<=N*(2L+1)/R;
    # bad and missing site count <=4h*(2L+1)+h².
    err=n+n*(2*L+1)/R+4*h*(2*L+1)+h*h
    assert abs(rank-n*R)<=err
    return 7


def main():
    rng=random.Random(778101)
    arrays=0
    recurrence=0
    for n in (8,9,16,19,25,41,53):
        samples=[[F(i) for i in range(n)],
                 [F(0)]*n,
                 [F(i,1000) for i in range(n)],
                 [F(0)]*(n//2)+[F(n-1,2)]*(n-n//2)]
        for _ in range(14):
            samples.append([F(rng.randrange(n*16),16) for i in range(n)])
            samples.append([(F(i)+F(rng.randrange(-3,4),16))%n for i in range(n)])
        widths=sorted(set([F(2),F(n,4),(F(2)+F(n,4))/2]))
        for a in samples:
            for R in widths:
                recurrence+=check(a,R)
                arrays+=1
    print(json.dumps({"arrays_and_widths":arrays,"signed_q_recurrences":recurrence,
                      "scope":"exact rational finite ring geometry; floating point trace/defect identity only"},sort_keys=True))

if __name__=="__main__":
    main()
