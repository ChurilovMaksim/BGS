#!/usr/bin/env python3
"""Finite cost, smoothing and deterministic stationary-crystallization controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp as cexp
from fractions import Fraction as Q
from math import cos, cosh, exp, pi, sin, sinh
from random import Random


def exact_controls():
    n=0
    for k in range(2,27):
        for p in range(k+1):
            X=[Q(p,k)]*k+[Q(2)-Q(p,k)]*k
            assert sum(X)==len(X) and sum(abs(x-1) for x in X)==2*sum(max(1-x,0) for x in X)
            n+=1
    for j in range(1,151):
        for k in range(1,8):
            s=Q(j*j);d=Q(j);r=k*s
            assert d*d==s and d/r==1/(k*d)
    return n


def p(r,x,N):
    # Circle Poisson density with x,r in microscopic unfolded units, total integral one.
    a=2*pi*r/N; return sinh(a)/(N*(cosh(a)-cos(2*pi*x/N)))


def smoothing():
    count=0; mx=0
    for n in (9,17,31):
        for r in (.8,1.3,2.1,3.):
            for d in (.1,.8,1.1,4.):
                k=6000
                l1=sum(abs(p(r,n*(j+.29)/k-d,n)-p(r,n*(j+.29)/k,n)) for j in range(k))*n/k
                assert l1 <= 2*d/(pi*r)+2.e-8
                mx=max(mx,l1/(2*d/(pi*r)));count+=1
    return count,mx


def roots_corners(n,a,s,x):
    # Exact center-harmonic heat coefficient evolution of periodic sine polynomials.
    c=((-1j)**n)*cexp(-.5j*sum(a));f=0j;g=0j
    for j,v in enumerate(co[n]):
        freq=2*pi*(j-n/2)/n
        w=v*exp((freq**2-pi*pi)*s/2)*cexp(1j*freq*x)/c
        f+=w; g+=1j*freq*w
    assert abs(f.imag)<2.e-8 and abs(g.imag)<3.e-8
    return f.real,g.real


def crystal():
    global co
    co={}; rng=Random(695); ncase=0; maxerr=0
    for n in (3,5,7,9,13):
        a=sorted((j+.42*sin(2*pi*j/n)+rng.uniform(-.05,.05))*2*pi/n for j in range(n))
        c=[1+0j]
        for x in a:
            h=-cexp(-1j*x)
            c=[(c[j] if j<len(c) else 0)+(h*c[j-1] if j else 0)for j in range(len(c)+1)]
        co[n]=c
        last=float('inf')
        for s in (1.,2.,4.,8.,12.):
            roots=[];k=40*n; xl=-.011; a0=roots_corners(n,a,s,xl)[0]
            for i in range(1,k+1):
                xr=n*i/k-.011; b=roots_corners(n,a,s,xr)[0]
                if a0*b<0:
                    l=xl;r=xr;sign=a0
                    for _ in range(42):
                        m=(r+l)/2
                        if roots_corners(n,a,s,m)[0]*sign>0:l=m
                        else:r=m
                    z=(l+r)/2;roots.append(z); assert abs(roots_corners(n,a,s,z)[1])>2.
                a0=b;xl=xr
            assert len(roots)==n
            err=max(abs(y-x-1)for x,y in zip(roots,roots[1:]+[roots[0]+n]))
            assert err<=last+3.e-12;last=err;ncase+=1
        assert last<1.e-6;maxerr=max(maxerr,last)
    return ncase,maxerr

if __name__=='__main__':
    e=exact_controls();k,m=smoothing();pcount,me=crystal()
    print(f'{e} exact mean-one arrays, 1050 exact mesoscopic scalings, {k} periodic Cauchy translation checks (largest cost/bound {m:.5f}); {pcount} full periodic real-zero clocks with largest final all-gap error {me:.2g}. These are not physical Sine proofs.')
