#!/usr/bin/env python3
"""Finite diagnostics only: synchronized marks on a rational circle, versus
absolutely continuous two-label marks; no native spectra or Baire formalization."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
from scipy.special import i0

# Strict coherence gap across a broad positive grid.
agrid=np.geomspace(.01,4,50)
gap=i0(agrid[:,None]+agrid[None,:])-i0(agrid[:,None])*i0(agrid[None,:])
assert np.min(gap)>0
print(f'positive two-mark covariance grid: 2500 checks, min gap={np.min(gap):.9g}')

# Fixed N rational labels. k is a multiple of 7N, so all mark phases
# at the original labels are exactly integer turns, not independent samples.
N=7
points=np.array([0,1,4,12,19,31,43])/7
D=1.3
t=.45
s=N*(np.arange(400001)+.5)/400001
x=(points[None,:]-s[:,None]+N/2)%N-N/2
psi=np.maximum(1-abs(x)/D,0)
f0=1.5+.15*x
A=np.sum(psi*f0,axis=1); B=np.sum(psi,axis=1)
H=np.mean(np.exp(-A)*i0(t*B))
errors=[]
for multiple in [1,3,16,64]:
    k=7*N*multiple
    assert np.max(abs(np.exp(2j*np.pi*k*points/N)-1))<2e-11
    actual=np.exp(-A-t*np.sum(psi*np.cos(2*np.pi*k*x/N),axis=1)).mean()
    coherent=np.exp(-A-t*B*np.cos(2*np.pi*k*s/N)).mean()
    assert abs(actual-coherent)<1e-12
    errors.append(abs(actual-H))
    print(f'circle N={N}, k={k}: actual={actual:.12f}, coherent-limit={H:.12f}, error={abs(actual-H):.3g}')
assert errors[-1]<1e-7 and errors[-1]<errors[0]

# Independent-mark averaging for a continuous pair density, here the
# normalized two-point factorial density of unit Sine on K^2. This is a
# projection of the two-factor geometry, not the full Sine count law.
M=2000
x=-D+2*D*(np.arange(M)+.5)/M
p=np.maximum(1-abs(x)/D,0); base=np.exp(-p*(1.5+.15*x))
w=1-np.sinc(x[:,None]-x[None,:])**2
w/=w.sum()
J=np.sum(w*(base*i0(t*p))[:,None]*(base*i0(t*p))[None,:])
H_pair=np.sum(w*base[:,None]*base[None,:]*i0(t*(p[:,None]+p[None,:])))
assert H_pair-J>0
print(f'continuous pair: H={H_pair:.12f}, J={J:.12f}, strict gap={H_pair-J:.9g}')
errors=[]
for k in [3,20,60,130,400]:
    z=base*np.exp(-t*p*np.cos(2*np.pi*k*x/N))
    v=np.sum(w*z[:,None]*z[None,:]); errors.append(abs(v-J))
    print(f'continuous pair k={k}: actual={v:.12f}, independent-limit error={abs(v-J):.3g}')
assert errors[-1]<1e-5 and errors[-1]<errors[0]
print('PASS: finite recurrence, coherent marks, continuous-pair dephasing. No analytic/native asymptotic conclusion.')
