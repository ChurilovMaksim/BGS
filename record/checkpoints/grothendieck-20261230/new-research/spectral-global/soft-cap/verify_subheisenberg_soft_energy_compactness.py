#!/usr/bin/env python3
"""Finite exact root-of-unity shifted Fejer and weighted prefix controls.
Tail integration checks the explicit piecewise-affine curve numerically.
Not a proof of a native trace bound or weak Sine limit.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from math import sin,cos,pi,log
from collections import Counter
from cmath import exp
import random


def run():
    rng=random.Random(273684)
    fejer=blocks=tail=pair=0
    for N in (7,11,19,33):
        for M in (3,4,6):
            cs=[2,1,-1,-2,-1,1] if M==6 else ([2,-1,-1] if M==3 else [1,0,-1,0])
            ss=[0,1,1,0,-1,-1] if M==6 else ([0,1,-1] if M==3 else [0,1,0,-1])
            for trial in range(8):
                x=[rng.randrange(M) for _ in range(N)]
                coeff=[]
                for m in range(M):
                    a=sum(cs[(m*u)%M] for u in x); b=sum(ss[(m*u)%M] for u in x)
                    coeff.append(F(a*a+b*b) if M==4 else F(a*a+3*b*b,4))
                p=lambda m:coeff[m%M]
                u=lambda m:p(m)/(N*N)
                pref=lambda Q:sum((p(m)/(N*m) for m in range(1,Q+1)),F(0))
                d=Counter(F(N*((b-a)%M),M) for i,a in enumerate(x) for j,b in enumerate(x) if i!=j)
                q=lambda L:F(2,N)*(sum(n*max(F(0),L-h) for h,n in d.items() if h>0)-sum(N*max(F(0),L-j) for j in range(1,N)))+F(d.get(0,0),N)*L
                for Q in (2,3,5,N//2,N,2*N):
                    S=sum((F(Q-abs(h),Q)*u(h) for h in range(1-Q,Q)),F(0))
                    assert S<=1+F(2*Q,N)*pref(Q)
                    for c in range(-2*M,3*M):
                        t=sum((F(Q-abs(h),Q)*u(c+h) for h in range(1-Q,Q)),F(0))
                        assert 0<=t<=S
                        b=sum(u(m) for m in range(c,c+Q))
                        assert b<=2*S
                        fejer+=1
                    assert sum((p(m)/(m*m) for m in range(Q+1,20*N)),F(0))<4*F(N*N,Q*Q)*S
                    blocks+=1
                    for B in (F(1,4),F(1,2),F(1),F(3,2),F(5,2)):
                        if B>=F(N,2):continue
                        cuts=sorted({B,F(N,2)} | {h for h in d if B<h<F(N,2)} | {F(j) for j in range(1,N) if B<j<F(N,2)})
                        Fpot=lambda L:-log(2*sin(pi*float(L)/N))
                        Fder=lambda L:-(pi/N)*cos(pi*float(L)/N)/sin(pi*float(L)/N)
                        T=0.
                        for a,b in zip(cuts,cuts[1:]):
                            qa,qb=q(a),q(b)
                            assert qa>=0 and qb>=0
                            slope=float((qb-qa)/(b-a))
                            T+=float(qb)*Fder(b)-slope*Fpot(b)-float(qa)*Fder(a)+slope*Fpot(a)
                        upper=pi*pi/4*float(pref(Q))+float(F(2,B)*F(N*N,Q*Q)*(1+F(2*Q,N)*pref(Q)))
                        lower=8*sin(pi/8)**2/(pi*pi)*float(pref(int(F(N,8)/B)))-float(1/(4*B))
                        assert T+1e-8>=lower and T<=upper+1e-8
                        tail+=1
                # Independent exact mean and pair hinge with repeated labels on grid
                # windows, not the erroneous twice-weighted d=0 convention.
                for j in range(1,M):
                    L=F(N*j,M)
                    c=[sum(1+(u-k-1)%M <= j for u in x) for k in range(M)]
                    assert F(sum(c),M)==L
                    v=sum((F(z)-L)**2 for z in c)/M
                    assert q(L)==v-(L-L.__floor__())*(1-L+L.__floor__())
                    pair+=1
    # Shrinking prefix periodic control (simple repeated near-cluster arrays).
    for M,r in ((3,3),(5,5),(7,5),(9,7),(11,9)):
        S=r*r; N=M*S
        base=[F(i) for i in range(S) if not 0<=i<r]+[F(r-1,2)+F(i, r*(r-1))-F(1,2*r) for i in range(r)]
        points=[F(j*S)+x for j in range(M) for x in base]
        assert len(set(points))==N and all(0<=x<N for x in points)
        for m in range(1,M):
            assert abs(sum(exp(2j*pi*m*float(u)/N) for u in points))<1e-9
        assert F(r*r,S)==1 and F(r,S)==F(1,r)
    print(f"PASS: {fejer} exact shifted-Fejer and interval mass inequalities, {blocks} reciprocal-square block caps, {tail} spatial tail comparisons, {pair} repeated-label count-hinge identities and five shrinking-prefix periodic controls.")
if __name__=='__main__':
    run()
