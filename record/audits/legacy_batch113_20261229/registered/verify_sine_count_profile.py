#!/usr/bin/env python3
"""High-precision Fourier-minor checks and finite Nyström probes, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations
from math import prod
import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss

def profiles(k):
    for i in range(k+1):
        for j in range(k-i+1):
            yield i,j,k-i-j

def frac(x):return mp.mpf(x.numerator)/x.denominator
def gram_minors():
    mp.mp.dps=165
    edges=[F(0),F(1,5),F(2,3),F(1)]
    count=0;worst=mp.mpf(0)
    for k in range(2,9):
        ys=[F(2*j+1,500*k) for j in range(k)]
        for w in profiles(k):
            xs=[edges[i]+(edges[i+1]-edges[i])*F(j,c+1)
                for i,c in enumerate(w) for j in range(1,c+1)]
            def centered_norm2(t):
                mean=sum(t)/len(t)
                return sum((x-mean)**2 for x in t)
            var=centered_norm2(xs)*centered_norm2(ys)/(k**2-1)
            assert 20*var<F(1,2)   # 2π² < 20; certified on exact rational variance.
            delta=lambda t:prod(t[j]-t[i] for i,j in combinations(range(k),2))
            mat=mp.matrix([[mp.exp(2j*mp.pi*frac(x)*frac(y)) for y in ys] for x in xs])
            M=k*(k-1)//2;G=prod(mp.factorial(j) for j in range(1,k))
            haar=abs(mp.det(mat))*G/((2*mp.pi)**M*frac(delta(xs))*frac(delta(ys)))
            lo=1-2*mp.pi**2*frac(var)
            assert lo-mp.mpf("1e-100")<=haar<=1+mp.mpf("1e-100")
            worst=max(worst,1-haar);count+=1
    print(f"HCIZ: {count} count profiles (three fixed unequal cells, k=2..8); exact rational variance gates; 165-digit Fourier determinants inside variance-modulus bounds, max 1-|I| {float(worst):.3g}.")

def discrete_profiles(order):
    z,w=leggauss(order);e=np.array([0.,.2,2/3,1.]);pts=[];weights=[]
    for lo,hi in zip(e[:-1],e[1:]):
        pts.extend((lo+hi)/2+(hi-lo)*z/2)
        weights.extend((hi-lo)*w/2)
    pts=np.array(pts);v=np.sqrt(weights)
    K=np.sinc(pts[:,None]-pts[None,:])*(v[:,None]*v[None,:])
    B=np.eye(len(pts))-K
    J=np.linalg.solve(B,K); J=(J+J.T)/2
    base=np.linalg.det(B)
    out={}
    for k in range(5):
        for inds in combinations(range(len(pts)),k):
            counts=tuple(sum(i//order==j for i in inds) for j in range(3))
            val=base*np.linalg.det(J[np.ix_(inds,inds)]) if k else base
            # Individual close quadrature points may be ill-conditioned in double.
            out[counts]=out.get(counts,0.)+val
    ratios=np.linalg.eigvalsh(J)
    poly=np.polynomial.polynomial.polyfromroots([])  # polynomial 1
    for z in ratios:poly=np.polynomial.polynomial.polymul(poly,[1,z])
    totals=[sum(v for key,v in out.items() if sum(key)==k) for k in range(5)]
    assert np.max(np.abs(np.array(totals)-base*poly[:5]))<2e-14
    assert min(out.values())>0
    return out

if __name__=="__main__":
    gram_minors()
    a,b=discrete_profiles(6),discrete_profiles(8)
    dif=max(abs(a[k]-b[k]) for k in a)
    assert a.keys()==b.keys() and dif<1e-6
    print(f"Sine count reference: {len(a)} exact-profile Nyström probes k=0..4 (6 versus 8 Gauss points per cell); max absolute mesh discrepancy {dif:.3g}; all positive, profile sums match independent univariate PGF. No asymptotic certification from finite probes.")
