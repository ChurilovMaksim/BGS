#!/usr/bin/env python3
"""Finite rational and numerical checks of the positive-density winding interface.
No test proves the continuum transport estimate or an asymptotic native claim.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import math
import os
import random
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE") not in (None,"","0"):
    raise SystemExit("Fail closed: Python optimization not allowed")

def check(ok, msg):
    if not ok:
        raise AssertionError(msg)

def F(t,w):
    n=len(w)
    q=t//n
    t-=q*n
    k=int(t)
    return q*n+sum(w[:k],Q(0))+w[k]*(t-k)

def inv(z,w):
    n=len(w); q=z//n; z-=q*n
    for k,v in enumerate(w):
        if z<v:
            return q*n+k+z/v
        z-=v
    raise AssertionError('unreachable')

def raw_moments(xs,w,weighted):
    n=len(w)
    edges=sorted(set([Q(k) for k in range(n+1)]+xs))
    m1=m2=Q(0)
    for a,b in zip(edges,edges[1:]):
        d=sum(x<=a for x in xs)-F(a,w)
        v=w[int(a)]
        e=d-v*(b-a)
        length=(b-a)*(v if weighted else 1)
        m1+=length*(d+e)/2
        m2+=length*(d*d+d*e+e*e)/3
    return m1/n,m2/n

rng=random.Random(20261227)
checked=0; repeated=0; seamwrap=0
for n in (5,7,9,13):
    for case in range(160):
        raw=[rng.randrange(1,9) for _ in range(n)]
        w=[Q(n*v,sum(raw)) for v in raw]
        xs=sorted(Q(rng.randrange(1,12*n),12) for _ in range(n))
        repeated+=len(set(xs))<len(xs)
        zs=[F(x,w) for x in xs]
        for z,x in zip(zs,xs):check(inv(z,w)==x,'exact inverse')
        u,u2=raw_moments(xs,w,False)
        v,v2=raw_moments(xs,w,True)
        check(v2-v*v<=max(w)*(u2-u*u),'weighted variance cap')
        check(v==Q(n,2)-sum(zs)/n,'weighted staircase mean')
        ds=[Q(j,1)+Q(1,2)-z-v for j,z in enumerate(zs)]
        check(sum(ds)==0,'center sum')
        check(v2-v*v==sum(d*d for d in ds)/n+Q(1,12),'exact weighted law')
        for j,(d,x) in enumerate(zip(ds,xs)):
            zz=Q(j)+Q(1,2)-v
            y=inv(zz,w)
            seamwrap+=not (0<=y<n)
            check(F(y,w)==zz,'quantile inverse')
            check(abs(x-y)*min(w)<=abs(d),'physical distance bound')
        checked+=1

# Smooth drift: quantiles solved numerically via monotone bisection.  Compare
# the actual Fourier data with the exact continuous baseline at frequencies 1..N.
# Parseval's upper bound is applied to only a positive finite partial sum.
def smooth_test(n):
    a=1/math.sqrt(n)
    def ff(t):return t + a*n/(2*math.pi)*math.sin(2*math.pi*t/n)
    xs=[]
    for j in range(n):
        lo,hi=0.0,float(n)
        for _ in range(60):
            t=(lo+hi)/2
            if ff(t)<j+0.5:lo=t
            else:hi=t
        xs.append((lo+hi)/2)
    check(all(x<y for x,y in zip(xs,xs[1:])),'simple quantiles')
    ps=[]
    for m in range(1,n+1):
        ps.append(complex(math.fsum(math.cos(2*math.pi*m*x/n) for x in xs),math.fsum(math.sin(2*math.pi*m*x/n) for x in xs)))
    base=math.sqrt(n)/2
    discrepancy=sum(abs(z-(base if m==1 else 0))**2/m**2 for m,z in enumerate(ps,1))
    check(discrepancy<=2*math.pi**2+1e-8,'finite Fourier discrepancy cap')
    check(abs(ps[0]-base)<=math.sqrt(2*math.pi**2)+1e-8,'first frequency')
    p=sum(abs(z)**2/m for m,z in enumerate(ps,1) if 4*m<n)
    check(p<=n*(0.5+math.sqrt(2*math.pi**2/4))**2+1e-7,'prefix triangle bound')
    print(f'N={n}: partial T={discrepancy:.8g}; P/N={p/n:.8g}; |r1|={abs(ps[0]):.8g}')

for n in (41,1681):smooth_test(n)
check(repeated>0 and seamwrap>0,'nonvacuity')
print(f'PASS rational staircase/density cases={checked} repeat_cases={repeated} seam_lifts={seamwrap}; smooth quantile Fourier cases=2')
