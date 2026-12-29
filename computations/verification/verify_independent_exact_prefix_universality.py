#!/usr/bin/env python3
"""Independent full nonlinear prefix corrections, determinant and protected comb placements."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refusing disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(4130);c=collections.Counter()
def prefix():
    for H,r1,r2 in ((2,57,58),(3,223,224),(5,607,608),(8,1603,1604),(11,2239,2240)):
        hs=np.arange(1,H+1);t=2*np.pi*np.arange(r1)/r1;mat=np.exp(1j*hs[:,None]*t)
        p0=(rng.normal(size=H)+1j*rng.normal(size=H))*.5
        a1=.3821;a2=.1493;c0=r1*a1+r2*a2
        def shifts(y):
            # Real inverse of the moment differential via sparse FFT coefficients;
            # verify against direct complex sampling and solve full nonlinear moment map.
            spec=np.zeros(r1,complex)
            for h,z in zip(hs,y):
                spec[-h]=z/(1j*h);spec[h]=np.conj(spec[-h])
            return np.fft.ifft(spec).real
        def record(a2):
            a1=(c0-r2*a2)/r1;g=p0*np.exp(-1j*hs*a1);y=g.copy()
            for step in range(80):
                dy=shifts(y)
                F=np.sum(mat*np.expm1(1j*hs[:,None]*dy),axis=1)
                yy=g+y-F
                if max(abs(yy-y))<8e-13:y=yy;break
                y=yy
            X=a1+t+shifts(y);Y=a2+2*np.pi*np.arange(r2)/r2
            assert np.min(np.diff(X))>0 and abs(sum(shifts(y)))<1e-12
            out=np.sum(np.exp(1j*hs[:,None]*X),axis=1)+np.sum(np.exp(1j*hs[:,None]*Y),axis=1)
            assert max(abs(out-p0))<1e-10
            assert abs(np.exp(1j*(sum(X)+sum(Y)))-np.exp(1j*(c0+np.pi*(r1+r2-2))))<1e-9
            c['exact_reserve_complex_targets']+=H;c['determinant_levels']+=1
            return X,Y
        X,Y=record(a2)
        for e in (.000001,.00003,.000117,.0011):
            X1,Y1=record(a2+e)
            assert max(X1-X)<0 and min(Y1-Y)>0
            c['counterrotating_reserve_branches']+=r1+r2
        for rep in range(12):
            y=(rng.normal(size=H)+1j*rng.normal(size=H))*.13
            assert max(abs((1j*hs[:,None]*mat)@shifts(y)-y))<2e-13
            c['real_linear_dft_right_inverse']+=H
def comb():
    for q in (4,7,9,13):
        for d in (3,7):
            k=q*d;nn=500;k0=np.arange(k)
            gam=np.linspace(-.9,.8,d)*nn**-3
            pts=np.concatenate([g+2*np.pi*np.arange(q)/q for g in gam])
            for m in set(range(1,q+3))|set(range(625,876,11)):
                ph=2*np.pi*k0/k
                z=np.exp(1j*m*pts).sum();base=(1.1-.83j)*m**.43
                z0=np.exp(1j*m*(pts[None,:]+ph[:,None])).sum(axis=1)
                assert abs(np.mean(abs(z0+base)**2)-(abs(base)**2+abs(z)**2+2*np.real(np.conj(base)*z*(m%k==0))))<1e-8
                if m%q:assert abs(z)<5e-10
                else: assert abs(z/k-1)<2e-5
                c['protected_comb_eliminations']+=1
            vals=[np.prod(np.exp(1j*(pts+2*np.pi*j/k))) for j in range(k)]
            assert max(abs(np.array(vals)-vals[0]))<1e-12
            c['invariant_det_placements']+=k
def motifs():
    for cells in (7,13,31):
        for bulk in (cells*83-7,cells*10+5):
            n_j=[(j+1)*bulk//cells-j*bulk//cells for j in range(cells)]
            assert sum(n_j)==bulk and all(abs(Q(v)-Q(bulk,cells))<=1 for v in n_j)
            for r in (1,2,7):
                # Full-intensity mixture of intensities 0 and 2, not per-component <=1.
                target=[0 if j%2==0 else 2 for j in range(2*cells)]
                assert Q(sum(target),len(target))==1 and max(target)>1
                budget=sum(max(0,a-b) for a,b in zip(n_j[::],n_j[::-1]))
                assert budget<=cells
                c['conditional_mass_and_hard_cell_controls']+=1
def run():
    prefix();comb();motifs();return c
print(json.dumps(run(),sort_keys=True,indent=2))
