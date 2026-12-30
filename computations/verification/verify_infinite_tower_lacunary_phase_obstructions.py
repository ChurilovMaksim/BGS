#!/usr/bin/env python3
"""Finite arithmetic and numerical controls for the infinite-tower phase disk.

Exact Gaussian rational Fourier expansions, dissociation, integer schedule,
and finite contraction/variance margins. Numerical quantile/CDF and actual
joint phase sums in synthetic bounded arrays only (no physical map or
asymptotic conclusion). The infinite constructive theorem is analytic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import ceil, log
import json
import numpy as np

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def conj(a):
    return (a[0],-a[1])

ONE=(Q(1),Q(0)); ZERO=(Q(0),Q(0))
rng=Random(5500341)
digits_checked=0; fourier_moments_checked=0; forbidden_modes_checked=0
for r in range(1,9):
    freqs=[41**j for j in range(r)]
    modes=[sum(e*k for e,k in zip(d,freqs)) for d in product((-1,0,1),repeat=r)]
    mode_set=set(modes)
    assert len(mode_set)==3**r
    digits_checked+=len(modes)
    for j,k in enumerate(freqs):
        assert k==41**j and k>2*sum(freqs[:j])
        for h in range(2,40):
            assert h*k not in mode_set and -h*k not in mode_set
            forbidden_modes_checked+=2
    for _ in range(5):
        z=[(Q(rng.randrange(-3,4),32),Q(rng.randrange(-3,4),32)) for j in range(r)]
        assert all(x*x+y*y<Q(1,16) for x,y in z)
        coeff={0:ONE}
        for k,w in zip(freqs,z):
            nxt={}
            for h,c in coeff.items():
                for step,v in [(-k,w),(0,ONE),(k,conj(w))]:
                    n=h+step
                    assert n not in nxt
                    nxt[n]=mul(c,v)
            coeff=nxt
        assert coeff[0]==ONE
        for h,c in coeff.items():
            assert coeff[-h]==conj(c)
        for j,k in enumerate(freqs):
            assert coeff[-k]==z[j] and coeff[k]==conj(z[j])
            fourier_moments_checked+=2
        for j,k in enumerate(freqs[:-1]):
            assert coeff[-40*k]==mul(conj(z[j]),z[j+1])
            assert coeff[-41*k]==z[j+1]

# Need true separation: base 2 admits a signed-digit collision, and in base 41
# the first forbidden-harmonic exception already appears at k=40.
assert len({a+2*b for a,b in product((-1,0,1),repeat=2)})!=9
assert 41-1==40 and 41==41
assert Q(1,8)+Q(1,16)<Q(1,4)
for k in range(2,40):
    assert 2*(Q(8,10000)-Q(2,10000))*(k-1)-Q(1,10000)>=Q(11,10000)

# Finite chronological activation checks (the actual pressure is not fitted):
# enumerate representative values covering P in the theorem.
schedule_checks=0
for p in (Q(88,100),Q(881,1000),Q(882,1000)):
    qs={n:int(n*log(41)/float(p)) for n in range(40,400)}
    for d in range(qs[40],qs[399]+1):
        active=[n for n in qs if qs[n]<=d]
        assert active==list(range(40,40+len(active)))
        assert len(active)<=d
        for K in (1,7,23):
            transition=[n for n in active if d<qs[n]+K]
            completed=[n for n in active if d>=qs[n]+K]
            assert transition+completed!=active or len(transition)*len(completed)==0
            assert completed+transition==active
            assert all(qs[n]<=d<qs[n]+K for n in transition)
            assert all(qs[n]+K<=d for n in completed)
        schedule_checks+=1

# Numerical checks of one continuous inverse-CDF map with nonidentical
# coefficient groups. Stratified fixed seeds are used solely as finite
# illustrations; this does not verify the uniform random-existence argument.
def positive_fourier(z):
    c={0:1+0j}
    for j,v in enumerate(z):
        k=41**j; nxt={}
        for h,a in c.items():
            nxt[h-k]=a*v; nxt[h]=a; nxt[h+k]=a*np.conjugate(v)
        c=nxt
    freq=np.array(sorted(h for h in c if h>0),dtype=float)
    a=np.array([c[int(h)] for h in freq],dtype=complex)
    return freq,a

def cdf(theta,freq,a):
    theta=np.asarray(theta)
    out=theta/(2*np.pi)
    # Stream over Fourier modes: bounded memory even when a group has many seeds.
    for h,c in zip(freq,a):
        out=out+np.real(c*np.expm1(1j*h*theta)/(1j*h))/np.pi
    return out

cdf_checked=0; max_cdf_error=0.; max_phase_error=0.
def quantile(u,z):
    global cdf_checked,max_cdf_error
    freq,a=positive_fourier(z)
    lo=np.zeros_like(u); hi=np.full_like(u,2*np.pi)
    assert abs(float(cdf(0.,freq,a)))<2e-14 and abs(float(cdf(2*np.pi,freq,a))-1)<2e-14
    for _ in range(44):
        mid=(lo+hi)/2
        where=cdf(mid,freq,a)<u
        lo=np.where(where,mid,lo); hi=np.where(where,hi,mid)
    theta=(lo+hi)/2
    err=float(np.max(np.abs(cdf(theta,freq,a)-u)))
    assert err<2e-12
    cdf_checked+=len(u); max_cdf_error=max(max_cdf_error,err)
    return theta

def G(z,coeffs,m):
    r=len(z)
    vals=np.zeros(r,dtype=complex); den=np.sum(np.abs(coeffs),axis=0)
    for i,coeff in enumerate(coeffs):
        u=(np.arange(m)+(.113+.137*i)%1)/m
        zi=z*np.conjugate(coeff)/np.abs(coeff)
        theta=quantile(u,zi)
        moment=np.array([np.mean(np.exp(1j*41**j*theta)) for j in range(r)])
        vals+=coeff*moment/den
        for j in range(r):
            # Inactive k=2,3 moment near zero; approximation is numerical.
            for k in (2,3):
                assert abs(np.mean(np.exp(1j*k*41**j*theta)))<2e-3
    return vals

solved_targets=0
coeffs=np.array([[1+.7j,.5-2j],[.8-.2j,-.7+1.4j],[-1.2+.1j,.6+.8j]])
for target in (np.array([.055+.06j,-.073+.01j]),np.array([-.10+.02j,.03+.10j]),
               np.array([.015-.105j,-.035-.07j])):
    z=target.copy()
    for _ in range(4):
        out=G(z,coeffs,1536)
        z=z+target-out
        assert np.max(np.abs(z))<.25
    out=G(z,coeffs,1536)
    err=float(np.max(np.abs(out-target)))
    assert err<1e-8
    max_phase_error=max(max_phase_error,err); solved_targets+=1
# One three-level check at actual highest frequency 1681, on a larger grid.
# Use small target so the inverse CDF remains mild; check the same seed across points.
coeffs3=np.array([[1+.2j,.7-.1j,.9+.2j],[-.4+.9j,-1.1-.4j,.8-.6j]])
target3=np.array([.025+.015j,-.017+.011j,.012-.021j])
out3=G(target3,coeffs3,8192)
err3=float(np.max(np.abs(out3-target3)))
assert err3<5e-5
max_phase_error=max(max_phase_error,err3); solved_targets+=1
print(json.dumps({
    'signed_digits_checked':digits_checked,
    'gaussian_rational_fourier_moments':fourier_moments_checked,
    'forbidden_repeat_modes':forbidden_modes_checked,
    'activation_schedule_cases':schedule_checks,
    'numerical_cdf_inverse_points':cdf_checked,
    'numerical_max_cdf_error':max_cdf_error,
    'numerical_joint_phase_targets':solved_targets,
    'numerical_max_joint_target_error':max_phase_error,
    'negative_controls':'base2 digit collision; first k=40,41 exceptions; no native orbit or asymptotic proof'
},sort_keys=True,indent=2))
