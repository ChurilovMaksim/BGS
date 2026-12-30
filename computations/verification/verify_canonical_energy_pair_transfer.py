#!/usr/bin/env python3
"""Finite canonical weight, normalized pair trace, and bin-tail transfer checks.
Analytic weak convergence and native J2 decomposition remain outside this replay.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from cmath import exp
from math import pi,log
import random


def w(t): return 16*max(F(0),1-4*abs(t-F(3,2)))**2

def run():
    weights=heavy=far=fields=0
    for N in range(2,301):
        a=[w(F(m,N)) for m in range(0,2*N+2)]
        assert sum(abs(a[i+1]-2*a[i]+a[i-1]) for i in range(1,len(a)-1)) <= F(512,N)
        assert sum(a)/N<=16
        weights+=1
    for a in range(31):
        for b in range(31):
            for K in range(21):
                assert a*b*(max(a,b)>K)<=a*a*(a>K)+b*b*(b>K)
                assert 2*a*b<=a*a+b*b
                heavy+=1
    rng=random.Random(2229)
    for N in (7,11,23,51,129,257):
        M=4*N
        clocks=[(m,float(w(F(m,N)))) for m in range(1,2*N+1) if w(F(m,N))]
        f=[sum(v*exp(2j*pi*m*d/M) for m,v in clocks)/N for d in range(M)]
        for d,z in enumerate(f):
            circ=F(min(d,M-d),4)
            assert abs(z)<=float(F(64)/(1+circ*circ))+1e-10
        for trial in range(3):
            x=[rng.randrange(M if trial else 1+N//3) for _ in range(N)]
            trace=sum(v*abs(sum(exp(2j*pi*m*u/M) for u in x))**2 for m,v in clocks)/(N*N)
            pair=sum(f[(u-v)%M] for u in x for v in x)/N
            assert abs(trace-pair)<1e-8
            fields+=1
            for u4 in range(4):
                # Grid phase u=(u4+1/2)/4: no boundary collisions.
                bins=[((2*y-2*u4-1)//8)%N for y in x]
                n=Counter(bins)
                for K in (1,2,4,8,128):
                    for L in (3,5,11):
                        full=0j; retained=0j; missed_heavy=missed_far=0.
                        for a,i in zip(x,bins):
                            for b,j in zip(x,bins):
                                d=(a-b)%M; circ=min(d,M-d)/4
                                k=min((i-j)%N,(j-i)%N)
                                assert circ>=max(0,k-1) and circ<=k+1
                                full+=f[d]
                                if n[i]<=K and n[j]<=K and circ<=L:retained+=f[d]
                                elif max(n[i],n[j])>K:missed_heavy+=abs(f[d])
                                else:
                                    assert k>L-1
                                    missed_far+=abs(f[d]); far+=1
                        H=F(256)*sum(F(n[i]*n[j],1+min((i-j)%N,(j-i)%N)**2) for i in n for j in n if max(n[i],n[j])>K)
                        T=F(256)*sum(F(n[i]*n[j],1+min((i-j)%N,(j-i)%N)**2) for i in n for j in n if min((i-j)%N,(j-i)%N)>L-1)
                        assert missed_heavy<=float(H)+1e-7 and missed_far<=float(T)+1e-7
                        assert abs(full-retained)<=missed_heavy+missed_far+1e-7
                        assert H<=2560*sum(c*c for c in n.values() if c>K)
                        assert T<=F(2048,L)*sum(c*c for c in n.values())
    for c in list(range(128,500))+[1000,10**6,10**12]:
        assert log(c/4)-1+4/c >= .5*log(c)
    print(f"PASS: {weights} exact weight-variation bounds, {heavy} exact heavy-pair and Cauchy controls, {fields} original trace-kernel identities, {far} marked far pair checks; all bin tail and normalization comparisons.")
if __name__=='__main__':
    run()
