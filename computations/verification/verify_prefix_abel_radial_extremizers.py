#!/usr/bin/env python3
"""Exact Gaussian-rational Gram and Fejer checks, exact clock replays; labeled floats."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import gcd, lcm, exp, log, log1p, cos, sin, pi
from random import Random
import json
Z=(F(0),F(0)); O=(F(1),F(0))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,s):return (s*a[0],s*a[1])
def bar(a): return (a[0],-a[1])
def sq(a): return a[0]*a[0]+a[1]*a[1]
def div(a,b): return scale(mul(a,bar(b)),1/sq(b))
def sm(xs):
    z=Z
    for a in xs:z=add(z,a)
    return z
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def solve(A,b):
    a=[row.copy()+[v] for row,v in zip(A,b)]; n=len(a)
    for i in range(n):
        p=next(k for k in range(i,n) if a[k][i]!=Z); a[p],a[i]=a[i],a[p]
        k=a[i][i]; a[i]=[div(v,k) for v in a[i]]
        for j in range(n):
            if i==j:continue
            v=a[j][i];a[j]=[sub(x,mul(v,y)) for x,y in zip(a[j],a[i])]
    return [v[-1] for v in a]
rng=Random(272026)
ng=nf=0
for n in range(1,7):
    for sample in range(5):
        pts=[unit(F(t,11)) for t in rng.sample(range(-11,12),n)]
        weights=[F(rng.randrange(1,8),rng.randrange(1,5)) for _ in pts]; mass=sum(weights)
        for r in (F(1,4),F(7,11),F(19,20)):
            G=[[div(O,sub(O,scale(mul(x,bar(y)),r))) for y in pts] for x in pts]
            for i in range(n):
                for j in range(n):
                    assert sub(G[i][j],O)==scale(mul(mul(pts[i],bar(pts[j])),G[i][j]),r)
            invones=solve(G,[O]*n); assert sm(invones)==(1-r**n,F(0))
            geo=sm(scale(G[i][j],weights[i]*weights[j]) for i in range(n) for j in range(n))
            assert geo[1]==0 and geo[0]*(1-r**n)>=mass**2;ng+=1
        # Nonnegative 2N-Fejer norm versus direct weights/powers, angles integer-counted once each.
        zpow=[O]*n; partial=F(n*n)
        for m in range(1,2*n):
            zpow=[mul(v,w) for v,w in zip(zpow,pts)]
            partial+=2*(1-F(m,2*n))*sq(sm(zpow))
        exact=F(0)
        for z in pts:
            for w in pts:
                t=mul(z,bar(w)); a=O; a_sum=Z
                for _ in range(2*n): a_sum=add(a_sum,a);a=mul(a,t)
                exact+=sq(a_sum)/(2*n)
        assert partial==exact and exact>=2*n*n; nf+=1

def geom(r,n): return r**n/(1-r**n)
ns=nc=ne=0
for N in range(2,31):
  for K in range(1,N+1):
    q,s=divmod(N,K)
    sizes=([K]*(q-1)+[K+s]) if q>=2 else [N]
    assert sum(sizes)==N and min(sizes)>=K
    # Complete rotated clocks, exact distinct phase angles in turns, no fake split of ties.
    angles={ (F(j,n)+F(g+1,100*N**3))%1 for g,n in enumerate(sizes) for j in range(n)}
    assert len(angles)==N
    assert max(F(g+1,100*N**3) for g in range(len(sizes)))*N<F(1,100)
    assert all(sum(n for n in sizes if m%n==0)==0 for m in range(1,K))
    if q>=2:
        assert 3*(q-1)*K>=N
        assert all(sum(n for n in sizes if (j*K)%n==0)>=F(N,3) for j in range(1,q+1))
    ns+=1
    # Unrotated clock union, exact complete infinite *derivative* at rational radius.
    a=(q-1)*K;b=K+s
    for r in (F(1,2),F(N-1,N)):
        if q==1: energy=N*N*geom(r,N)
        else:energy=a*a*geom(r,K)+b*b*geom(r,b)+2*a*b*geom(r,lcm(K,b))
        components=set(sizes)
        distinct=(K+b-gcd(K,b)) if len(components)==2 else sizes[0]
        lo=N*N*geom(r,distinct);hi=N*N*geom(r,K)
        assert lo<=energy<=hi
        assert (hi==energy)==(N%K==0)
        nc+=1;ne+=int(hi==energy)
# Real weights need not satisfy q<=total mass: negative control against L_q>=L_N ALWAYS.
r=F(1,2); assert geom(r,2)<geom(r,1)
# A missing prefix cannot by itself give any universal O(N) bound when K=o(N).
N=1024;K=8;assert F(N,K)*sum(F(1,j) for j in range(1,N//K+1))>600
# Modulating a fixed frequency window does not change the low-dimensional kernel's pointwise magnitude.
nw=0
for k in range(1,80):
 for m in (-21,-3,0,9,47):
    b=m+k//2
    assert all(1-F(abs(j-b),2*k)>=F(1,2) for j in range(m,m+k));nw+=1
# Separately labeled float sanity check: area normalization and independent angular vs Fourier Abel values.
fd=0;worst=0.0
for n in (3,5,8,13,22):
 for j in range(4):
    points=[rng.random()*2*pi for _ in range(n)]
    for theta in (0.5,1.0,2.0):
        r=exp(-theta/n)
        logdet=-0.5*sum(log((1-r)**2+2*r*(1-cos(u-v))) for u in points for v in points)
        T=int(52*n/theta)+2
        series=sum(r**m/m*((sum(cos(m*u) for u in points))**2+(sum(sin(m*u) for u in points))**2) for m in range(1,T))
        d=abs(logdet-series);worst=max(worst,d)
        assert d<1.e-7 and logdet+1.e-7>=-n*log1p(-exp(-theta));fd+=1
print(json.dumps({'status':'pass','exact_rational_cauchy_gram_and_lower_tests':ng,'exact_gaussian_rational_fejer_identities':nf,'exact_all_NK_simple_clock_fixtures':ns,'exact_geometric_two_sided_clock_tests':nc,'exact_clock_upper_equalities':ne,'exact_carrier_window_majorants':nw,'negative_weight_cardinality_guard':True,'short_cutoff_nonconverse':True,'separate_floating_abel_logdet_checks':fd,'max_floating_residual':round(worst,12),'native_asymptotic_simulated':False},sort_keys=True))
