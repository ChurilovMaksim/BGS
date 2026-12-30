#!/usr/bin/env python3
"""Finite rational and numerical controls for exact-prefix barycentric query obstruction.
These controls check finite geometry, seams, low-clock Taylor bound, numerical
moment repair and elementary phase horizon constants only; they do not prove
asymptotic Sine, operator query lower bound, or analytic contraction theorem.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import random
from math import floor, ceil, pi
from cmath import exp


def cluster(x,k,K,eta):
    n=len(x); y=list(x); bad=[]; good=[]; spans=[]
    for i in range(0,n-n%k,k):
        a=x[i:i+k]; g=a[-1]-a[0]
        spans.append(g)
        if g>F(K,n):
            bad.extend(range(i,i+k)); continue
        c=sum(a,F(0))/k
        d=min(eta/F(n), (c-a[0]), (a[-1]-c))/k
        assert d>0
        y[i:i+k]=[c+(2*j-(k-1))*d/2 for j in range(k)]
        assert min(y[i:i+k])>=a[0] and max(y[i:i+k])<=a[-1]
        assert sum(y[i:i+k],F(0))==sum(a,F(0))
        assert y[i+k-1]-y[i]<=eta/n
        good.append((i,i+k))
    bad.extend(range(n-n%k,n))
    assert sum(spans,F(0))<=1
    assert len(bad)<=F(k*n,K)+k
    assert sum(x,F(0))==sum(y,F(0))
    assert all(0<=v<1 for v in x+y)
    assert all(a<b for a,b in zip(y,y[1:]))
    assert max(abs(a-b) for a,b in zip(x,y))<=F(K,n)
    assert sum((a-b)**2 for a,b in zip(x,y))<=F(k*K,n)
    return y,bad,good


def count(x,s,R):
    # circular (s,s+R]; periodic turns, endpoint conventions exact
    return sum(floor(s+R-v)-floor(s-v) for v in x)


def moment(x,m):
    return sum(exp(2j*pi*m*float(a)) for a in x)


def repair(y,targets,H):
    n=len(y); y=list(map(float,y))
    p=[moment(y,m) for m in range(H+1)]
    b=[(targets[m]-p[m])/m for m in range(1,H+1)]
    v=[0j]*H
    def phi(v):
        raw=lambda t: sum((v[l-1]*exp(-2j*pi*l*t)).imag for l in range(1,H+1))/pi
        uy=[raw(a) for a in y]; cent=sum(uy)/n
        return [a+(u-cent)/n for a,u in zip(y,uy)]
    for _ in range(180):
        z=phi(v)
        g=[(moment(z,m)-p[m])/m for m in range(1,H+1)]
        vn=[v0+b0-g0 for v0,b0,g0 in zip(v,b,g)]
        if max(abs(x-y) for x,y in zip(vn,v))<1e-12:
            v=vn; break
        v=vn
    z=phi(v)
    assert abs(sum(z)-sum(y))<2e-10
    assert max(abs(moment(z,m)-targets[m]) for m in range(1,H+1))<2e-8
    assert max(abs(a-b) for a,b in zip(y,z))<=10*H*max(abs(v0) for v0 in b)/n+1e-12
    assert all(a<b for a,b in zip(z,z[1:]))
    return z


def main():
    rng=random.Random(2367021)
    geo=windows=seams=taylor=repairs=phase=0
    for n in (7,13,31,53):
        for trial in range(6):
            # Some arrays have pronounced genuine gaps and points very near the seam.
            xs=sorted(set(rng.sample(range(1,15000),n-2))|{0,14999})
            x=[F(a,15000) for a in xs]
            for k in (2,3,5,7):
                for K in (2,4,8,13):
                    y,bad,good=cluster(x,k,K,F(1,1000)); geo+=1
                    # Explicit microscopic seam-crossing near-identity postprocessing.
                    # Here translate by arbitrary +/-delta, with periodic wrap, to stress
                    # the inclusions after the true smooth determinant-preserving repair.
                    delta=F(1,3000)
                    z=[(a+delta*((-1)**trial))%1 for a in y]
                    starts=[F(i,8) for i in range(-4,12)]+[F(14999,15000),F(-1,15000),F(1)]
                    for s in starts:
                        for R in (F(1,110),F(1,13),F(1,5),F(1,2),F(9,10)):
                            cx,cy=count(x,s,R),count(y,s,R)
                            assert abs(cx-cy)<=2*k; windows+=1
                            cw=count(z,s,R)
                            assert count(x,s+delta,R-2*delta)-2*k<=cw<=count(x,s-delta,R+2*delta)+2*k
                            assert count(x,s,R)==count(x,s+1,R)
                            seams+=1
                    for m in range(1,min(11,n)):
                        assert abs(moment(y,m)-moment(x,m)) <= 4*pi*pi*m*m*k*K/n+1e-10
                        taylor+=1
    # Smooth exact-determinant repair near a clock, with actual grouped profiles.
    for n in (97,151,257,401):
        for H in (1,2,3):
            for k in (2,3,5):
                x=[(F(j,n)+F((j%5)-2,20*n)+F(1,5*n)) for j in range(n)]
                y,bad,good=cluster(x,k,8,F(1,1000))
                target={m:moment(x,m) for m in range(1,H+1)}
                z=repair(y,target,H)
                for a,b in good:
                    assert z[b-1]-z[a]<=2e-3/n
                repairs+=1
    # Exact shortest-turn horizon argument, no numerical trigonometry.
    for den in (31,59,101,271,701):
        for num in range(1,den//8+1):
            d=F(num,den)
            for M in (2,3,5,11,19,51):
                if M*d>=F(1,4):
                    m=ceil(F(1,8)/d)
                    assert 1<=m<=M and F(1,8)<=m*d<=F(1,4)
                    phase+=1
    print(f"PASS: {geo} exact barycentric group constructions; {windows} exact cyclic count discrepancy checks; {seams} seam/wrap inclusion checks; {taylor} finite numerical trace-error bounds; {repairs} numerical short-moment simultaneous repairs with determinant sums and preserved cluster diameters; {phase} exact linear-horizon phase witnesses.")

if __name__=='__main__': main()
