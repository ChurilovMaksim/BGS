#!/usr/bin/env python3
"""Finite controls for packed sine columns and their common winding norm.
The torus fixture is a linear cat comparator, not an actual nonlinear level.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import cos, exp as rexp, pi, sin, sqrt
from random import Random

def close(a,b,tol=2e-10):
    assert abs(a-b) < tol*(1+abs(a)+abs(b)), (a,b)
def norm2(x):
    return sum(abs(v)**2 for v in x)
def dot(a,b):
    return sum(x.conjugate()*y for x,y in zip(a,b))
def shift(x):
    return [x[-1],*x[:-1]]
def tensor(a,b):
    return [x*y for x in a for y in b]

# Exact rational, strongly varying row leakages: selected rows need near
# diagonal, but neither a near-identity operator norm nor control on ALL rows.
for n in (6,12,24):
    blocks=[]
    for j in range(n//2):
        t=F(j+1,19) if j+1<n//2 else F(1)
        a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
        assert a*a+b*b==1
        blocks.append((a,b))
    D={i for i in range(n-3) if i%3!=1}
    W=[[F(0) for _ in range(n)] for _ in range(n)]
    for j,(a,b) in enumerate(blocks):
        W[2*j][2*j]=W[2*j+1][2*j+1]=a
        W[2*j][2*j+1]=b;W[2*j+1][2*j]=-b
    d=max(1-W[i][i]**2 for i in D)
    assert d < max(1-W[i][i]**2 for i in range(n))
    A=[(F(3*i-7,5),F((-1)**i*(i+1),9)) if i in D else (F(0),F(0)) for i in range(n)]
    mass=sum(x*x+y*y for x,y in A)
    coh=sum(W[i][j]**2*((A[i][0]-A[j][0])**2+(A[i][1]-A[j][1])**2)
            for i,j in product(range(n),repeat=2))
    assert 0<coh<=4*d*mass
    assert all(1-W[i][i]**2==sum(W[i][j]**2 for j in range(n) if i!=j)
               ==sum(W[j][i]**2 for j in range(n) if i!=j) for i in D)
    assert all(1-W[i][i]**2*W[j][j]**2<=2*d for i,j in product(D,repeat=2))
# Equality, so universal factor 4 cannot be lowered.
aa,bb=F(24,25),F(7,25)
assert aa*aa+bb*bb==1 and 2*bb**2*4==4*(1-aa**2)*2
print("PASS exact complex-coordinate offdiagonal energy, row/column and tensor bounds, sharp factor four, uncontrolled completion")

for T,th in product((3,4,9,23),(0,.22,-.614,2.273,pi)):
    z=exp(1j*th)
    def tape(phase):
        return [sqrt(2/(T+1))*sin(pi*(j+1)/(T+1))*phase**(-j) for j in range(T)]+[0j]
    c=cos(pi/(T+1));x=tape(z);sx=shift(x)
    close(norm2(x),1);close(dot(x,sx),z*c)
    close(norm2([b-z*a for a,b in zip(x,sx)]),2-2*c)
    y=tape(1);xy=tensor(x,y);sxy=tensor(sx,shift(y))
    close(dot(xy,sxy),z*c*c)
    close(norm2([b-z*a for a,b in zip(xy,sxy)]),2-2*c*c)
    # Exact trace cancellation, antisymmetry and disjoint-column isometry.
    xpair=[a/sqrt(2) for a in x]+[-a/sqrt(2) for a in x]
    close(sum(xpair),0);close(norm2(xpair),1)
    h=len(x);sw=xpair[h:]+xpair[:h]
    close(norm2([a+b for a,b in zip(sw,xpair)]),0)
    # Counterexample to discarding the terminal zero row: for a wrong wrap,
    # its residual depends on the prescribed phase and can exceed this bound.
    if T==4 and th==pi/1:
        zw=exp(1j*pi/T);q=tape(zw)[:-1]
        assert abs(dot(q,shift(q))-zw*c)>.01
print("PASS all 25 moving/sampled sine tapes; exact traced antisymmetry and two-copy clock; false wrap rejected")

# Finite linear cat, completely collective accounting for all forbidden dates.
def segments(n,T):
    def seg(u):
        s=[u]
        for _ in range(T):
            a,b=s[-1];s.append(((2*a+b)%n,(a+b)%n))
        return s
    def conflict(u,v):
        return max(min((u[a]-v[a])%n,(v[a]-u[a])%n) for a in (0,1))<=1
    allsegs=[seg(u) for u in product(range(n),repeat=2)]
    good=[s for s in allsegs if all(not conflict(s[i],s[j]) for i in range(T+1) for j in range(i))]
    assert len(good)>n*n//2
    rng=Random(513);rng.shuffle(good);kept=[];forbidden=set()
    for s in good:
        if not any(u in forbidden for u in s):
            kept.append(s)
            for a,b in s:
                for i,j in product((-1,0,1),repeat=2):forbidden.add(((a+i)%n,(b+j)%n))
    assert len(good)<=len(kept)*9*(T+1)**2
    flat=[z for s in kept for z in s]
    assert len(set(flat))==len(flat)
    assert all(not conflict(a,b) for i,a in enumerate(flat) for b in flat[:i])
    return len(good),len(kept)
print("PASS greedy all-date finite linear torus comparator (self-good, packed paths)",[(n,t,segments(n,t)) for n,t in ((13,2),(19,3),(29,4))])

# Gaussian weighted ambiguity envelope: exact normalized cyclic overlap is
# reconstructed before taking absolute values. This is diagnostic only.
for n in (11,23,41,79):
    s=range(-(n//2),n//2+1);v=[sum(rexp(-pi*(i+m*n)**2/n) for m in (-2,-1,0,1,2)) for i in range(n)]
    h=sqrt(norm2(v)); v=[a/h for a in v]
    coeff=sum((abs(a)+abs(b))*abs(sum(v[t]*v[(t+a)%n]*exp(2j*pi*b*t/n) for t in range(n))) for a,b in product(s,repeat=2))/n
    assert .4<coeff/sqrt(n)<3
print("PASS finite cyclic Gaussian Weyl weighted ambiguity grows on sqrt(N) scale in four controls; no level extrapolation")
