#!/usr/bin/env python3
"""Independent finite diagnostics: phase synchronization, bounded normalized
central differences and periodic variation, smooth jitter boundary. No Baire,
Sine universality, or native spectral inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math
import numpy as np

# Small irrational labels: independent direct torus-box pigeonhole replay,
# including deliberately imposed large minimum frequencies.
for N in (2,3,4,5):
    z=np.mod(np.sqrt(np.arange(2,2+N))*np.pi, N)
    Q=5; H=3; sN=math.ceil(H*N); seen={}; found=False
    for p in range(Q**N+1):
        u=np.floor(Q*np.mod(p*sN*z/N,1)).astype(int); key=tuple(u)
        if key in seen:
            q=p-seen[key]; k=sN*q; h=2*np.pi*k/N
            assert 0<q<=Q**N and 2*np.pi*H<=h<=2*np.pi*(H+1)*Q**N
            assert np.max(np.abs(np.exp(2j*np.pi*k*z/N)-1))<=2*np.pi/Q+1e-10
            found=True; break
        seen[key]=p
    assert found
print('PASS: 4 quantitative simultaneous-box tests, imposed lower frequency')

# normalized central difference via sinh identity (avoids subtraction near t=0).
# Nonnegative exponent rates and Taylor bounds, explicit test constants c=1.
rng=np.random.default_rng(20261227); B=np.exp(rng.uniform(-15,8,5000)); Z=B*rng.uniform(-1,1,B.size); A=B*(1+rng.uniform(0,2,B.size))
for t in (0.5,0.2,0.03,1e-5,1e-8):
    # stable cosh minus one = 2*sinh²(u/2); clamp extreme u only after accounting exp.
    D=np.exp(-A+abs(t*Z))*(np.expm1(-abs(t*Z))/t)**2
    exact=np.exp(-A)*Z**2
    # |2(cosh u-1)-u²| <= |u|⁴ exp(|u|)/12
    bound=t*t*B**4*np.exp(-B/2)/12
    assert np.all(np.abs(D-exact)<=bound+1e-13)
    assert np.max(D)<=16*math.exp(-2)+1e-12
print('PASS: 25,000 normalized central difference Taylor and domination controls')

# Smooth compact polynomial envelope (C^1 is enough for the variation bound),
# actual periodic deterministic multiple labels with exact common-origin phases.
N=7; sites=np.array([0,1,1,4,10,19,23])/5; s=(np.arange(100000)+.5)*N/100000
x=np.mod(sites[None,:]-s[:,None]+N/2,N)-N/2
psi=np.maximum(1-x*x,0)**3; dpsi=np.where(abs(x)<1,-6*x*np.maximum(1-x*x,0)**2,0.0)
f0=1.5+0.2*x; df0=0.2
A=(psi*f0).sum(axis=1); B=psi.sum(axis=1)
Ad=-(dpsi*f0+psi*df0).sum(axis=1); Bd=-dpsi.sum(axis=1)
F=np.exp(-A)*B**2; Fd=np.exp(-A)*(-Ad*B**2+2*B*Bd)
xx=np.linspace(-1,1,100001); pp=(1-xx*xx)**3; dp=-6*xx*(1-xx*xx)**2
Lpsi=np.trapz(abs(dp),xx); Lf=np.trapz(abs(dp*(1.5+.2*xx)+.2*pp),xx); c=1.3
C1=(2/(c*math.e))**2; C2=2/(c*math.e)
assert np.mean(abs(Fd))<=C1*Lf+C2*Lpsi+1e-6
for mult in (1,2,5,20,50):
    k=5*N*mult; h=2*np.pi*k/N
    Z=np.sum(psi*np.cos(h*x),axis=1)
    assert np.max(abs(Z-B*np.cos(h*s)))<1e-11
    err=abs(np.mean(np.exp(-A)*Z**2)-.5*np.mean(F))
    assert err<=np.mean(abs(Fd))/(4*h)+1e-10 # cos²=(1+cos(2hs))/2
print('PASS: exact common-origin rational phase and periodic integration-by-parts bound, 5 harmonics')

# An explicit boundary: diffuse point jitters can make every Lipschitz test
# much closer than an exponential scale while weakly approaching lattice law.
# Finite checks at representable jitters (the theorem's e^-N² asymptotic is analytic).
for amp in (.01,.001,.0001,.00001):
    shift=rng.uniform(-amp,amp,N); y=np.mod((sites+shift)[None,:]-s[:,None]+N/2,N)-N/2
    v=np.maximum(1-y*y,0)**3*(1.5+.2*y)
    err=abs(np.mean(np.exp(-v.sum(axis=1)))-np.mean(np.exp(-A)))
    # ||(psi f0)'||∞ <= 6*1.7+.2 on its compact support.
    assert err<=N*10.4*amp+1e-12
print('PASS: 4 diffuse-jitter smooth-Lipschitz comparison tests; limits and Baire theorem not numerically proved')
