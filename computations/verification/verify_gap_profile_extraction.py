"""Finite gap-field identity and Fourier/profile tests, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import combinations_with_replacement
from math import pi, sin
from random import Random
import cmath
import json
import numpy as np


def gap_field(xs, unit):
    n = len(xs); c = n * unit; ys = xs[1:] + [xs[0]+c]
    gaps = [y-x for x,y in zip(xs,ys)]
    holes = [0]*c; short = [0]*c
    # Midcell origin r+1/2, circle period c. All endpoints are integers.
    for x,y in zip(xs,ys):
        for r in range(x,y-unit): holes[r % c] += 1
        for r in range(y-unit,x): short[r % c] += 1
    count = [sum((x-r-1) % c < unit for x in xs) for r in range(c)]
    assert all(v in (0,1) for v in holes)
    assert not any(h and s for h,s in zip(holes,short))
    assert [v-1 for v in count] == [s-h for s,h in zip(short,holes)]
    assert count.count(0) == sum(holes) == sum(short) == sum(max(unit-d,0) for d in gaps)
    # Direct phasors == signed interval Fourier split after exact box inversion.
    for m in {1,n-1,n+1,2*n-1}:
        t=m/n; phase=2j*pi*t/unit
        if m%n==0: continue
        actual = sum(cmath.exp(phase*x) for x in xs)
        mid = sum(cmath.exp(phase*(x+y)/2)*sin(pi*t*(1-(y-x)/unit))/sin(pi*t) for x,y in zip(xs,ys))
        assert abs(actual-mid) < 3e-10 * n
    return c


def profile_check(n,blocks):
    xs=np.arange(n,dtype=float); packed=[]; moved=[]
    for left,k in blocks:
        center=left+(k-1)/2; v=center+np.linspace(-.003,.003,k)
        xs[left:left+k]=v; packed.extend(v);moved.extend(range(left,left+k))
    g=np.diff(np.r_[xs,xs[0]+n]);M=np.maximum(1-g,0).sum()
    m=np.arange(n+1,2*n);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;m=m[w>0];w=w[w>0]
    tr=np.exp(2j*pi*m[:,None]*xs/n).sum(axis=1)
    controls=np.exp(2j*pi*m[:,None]*np.asarray(packed)/n).sum(axis=1)-np.exp(2j*pi*m[:,None]*np.asarray(moved)/n).sum(axis=1)
    assert np.max(np.abs(tr-controls))<2e-8
    delta=.125;t=m/n;mask=g<delta;mid=xs[mask]+g[mask]/2
    rho=np.exp(2j*pi*t[:,None]*mid).sum(axis=1)
    # Fejer-type kernel positive diagonal identity, including distinct-group interference.
    e1=(w*np.abs(rho)**2).sum()/n
    dd=(mid[:,None]-mid[None,:]).ravel(); e2=(w[:,None]*np.cos(2*pi*t[:,None]*dd)).sum()/n
    assert abs(e1-e2)<1e-7*max(1,e1) and np.all(g>=0)
    assert 0<np.sum(mask)<=M/(1-delta)+1e-9
    # Off-integer normalized squared trace is not the integer-carrier power.
    v=(w*abs(tr/n)**2).sum();i=w.sum()/n
    return v*n/M**2/i


def main():
    configurations=origins=0
    for n,unit in [(2,3),(3,3),(4,2)]:
        for x in combinations_with_replacement(range(n*unit),n):
            origins+=gap_field(list(x),unit);configurations+=1
    rng=Random(2284)
    for n in (5,9,15,23):
        for _ in range(19):
            origins+=gap_field(sorted(rng.randrange(9*n) for _ in range(n)),9);configurations+=1
    profiles=[]
    for n in (127,257,509,1021):
        k=int(n**.5);l=n//5
        one=profile_check(n,[(l,k)]);two=profile_check(n,[(l,k),(3*l,k)])
        assert .74<one<1.6 and .35<two<.81 and two<one
        profiles.append([n,round(one,5),round(two,5)])
    # Direct integral CUE two-point diagonal count on oversampled Fourier grid.
    projections=0
    for size in range(2,17):
        order=4*size+1; a=np.exp(2j*pi*np.arange(order)[:,None]*np.arange(size)/order).sum(axis=1)
        assert abs(np.sum(abs(a)**2)-order*size)<1e-9
        for ell in range(2*size+1):
            coef=np.sum(abs(a)**2*np.exp(-2j*pi*ell*np.arange(order)/order))/order
            assert abs(coef-max(0,size-ell))<2e-10; projections+=1
    print(json.dumps(dict(arrays=configurations,exact_origin_cells=origins,finite_profiles=profiles,triangular_fourier_coefficients=projections,scope='finite only; synthetic circular profiles, not fixed-pin convergence')))


if __name__=='__main__':main()
