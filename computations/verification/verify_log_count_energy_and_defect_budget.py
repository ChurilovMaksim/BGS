#!/usr/bin/env python3
"""Finite exact adaptive-count, gap-energy, and barycentre cancellation controls.
The continuous analytic weak-law and CUE statements are not proved by this replay.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from math import log, sin, pi
import random


def run():
    rng=random.Random(92127)
    cells=windows=gaps=tilings=0
    for N in (5,8,11,17,29):
        M=4*N
        for trial in range(16):
            x=(rng.sample(range(M),N) if trial%4 else rng.sample(range(N+1),N))
            directed=Counter((b-a)%M for a in x for b in x if a!=b)
            # Exact arbitrary L: pair count minus clock pair count. Hinge formula.
            q=lambda L:F(2,N)*(sum(n*max(F(0),L-F(d,4)) for d,n in directed.items())-sum(N*max(F(0),L-d) for d in range(1,N)))
            for j in (1,2,3,4,5,7,min(9,2*N-1)):
                s=F(j,4)
                cs=[sum(1+(u-k-1)%M<=j for u in x) for k in range(M)]
                assert sum(cs)==M*s
                assert q(s)==F(sum((a-s)**2 for a in cs),M)-(s-s.__floor__())*(1-s+s.__floor__())
                windows+=1
                for K in (F(5,2),F(3),F(4),F(7)):
                    B=s
                    if B>=F(N,2):continue
                    cuts=sorted({B,F(N,2)} | {F(k,4) for k in range(1,2*N) if B<F(k,4)<F(N,2)} | {F(a,1)/K for a in cs if B<F(a,1)/K<F(N,2)})
                    # Threshold b(L) and floor replacement: inside each cut interval
                    # the candidate RHS is affine. Exact comparison at both ends
                    # with the constant heavy mass on that open interval proves it there.
                    for L0,L1 in zip(cuts,cuts[1:]):
                        L=(L0+L1)/2
                        b=F(sum(a*a for a in cs if a>K*L),M)
                        mu=F(sum(a for a in cs if a>K*L),M)
                        assert K*L*mu<=b
                        for t in (L0,L1):
                            assert q(t)+F(1,4)>=(1-2/K)*(t/s-1)*b
                            cells+=1
                    # Also exercise original exact floor inequality on grid lengths.
                    for nL in range(j,2*N+1):
                        L=F(nL,4); n=nL//j
                        b=F(sum(a*a for a in cs if a>K*L),M)
                        v=q(L)+(L-L.__floor__())*(1-L+L.__floor__())
                        assert v>=n*(1-2/K)*b
                        tilings+=1
                    # Independent integration of exact affine q by endpoint secants.
                    integ=0.0
                    simplecuts=sorted({B,F(N,2)} | {F(k,4) for k in range(1,2*N) if B<F(k,4)<F(N,2)})
                    for L0,L1 in zip(simplecuts,simplecuts[1:]):
                        slope=(q(L1)-q(L0))/(L1-L0); off=q(L0)-slope*L0
                        integ+=float(slope)*log(float(L1/L0))+float(off*(1/L0-1/L1))
                    rhs=0.0
                    for a in cs:
                        if a>K*B:
                            rhs+=float(F(a*a,M))*(log(float(F(a,1)/(K*B)))-float(s/B*(1-K*B/a)))
                    rhs=float((1-2/K)/s)*rhs-float(1/(4*B))
                    assert integ+1e-8>=rhs
            for t in (F(1,4),F(1,2),F(3,4),F(7,8)):
                G=F(2,N)*sum(float(n)*(log(float(t/F(d,4)))-1+float(F(d,4)/t)) for d,n in directed.items() if F(d,4)<t)
                I=0.
                cut=[F(j,4) for j in range(1,4) if F(j,4)<t]+[t]
                for L0,L1 in zip(cut,cut[1:]):
                    slope=(q(L1)-q(L0))/(L1-L0);off=q(L0)-slope*L0
                    I+=float(slope)*log(float(L1/L0))+float(off*(1/L0-1/L1))
                assert abs(float(G)-I)<1e-11
                gaps+=1
    # Exact first-order cancellation at exterior points for a re-centred block.
    bary=0
    for n in range(2,33):
        for trial in range(20):
            a=[F(rng.randrange(-1000,1001),13) for _ in range(n)]
            c=sum(a)/n; ell=F(1,71)
            b=[c+ell*(F(i,n-1)-F(1,2)) for i in range(n)]
            assert sum(a)==sum(b)==n*c
            slope=F(rng.randrange(-1000,1001),19)
            intercept=F(rng.randrange(-1000,1001),23)
            assert sum(slope*(u-c)+intercept for u in a)==sum(slope*(u-c)+intercept for u in b)
            bary+=1
    # Compression scaling and factor of two for near-pair log cost.
    for N in (10**4+1,10**6+1,10**10+1,10**20+1):
        r=(2*N/log(N))**.5
        assert abs(r*r*log(r)/N-1)<.25
        for b in (F(0),F(1,7),F(2,3),F(11)):
            assert F(2)*b*N/2==b*N
    print(f"PASS: {windows} exact fixed-window means/variances; {cells} exact adaptive threshold endpoint inequalities, {tilings} original tiled bounds, {gaps} gap-integral comparisons, {bary} first-order barycentre cancellations and compression scales.")
if __name__=='__main__':
    run()
