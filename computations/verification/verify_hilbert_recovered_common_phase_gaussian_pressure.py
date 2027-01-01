"""Finite conditional-normalizer, convex-order and rooted double-tilt controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
import json
import math
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import ndtr

rng = np.random.default_rng(20270101)
nodes, weights = hermgauss(40)
weights = weights / np.sqrt(np.pi)
phase = np.linspace(0, 2*np.pi, 2048, endpoint=False)
normalizer_checks = 0
for j in range(1, 10):
    for radius in (0., .17, .52, .99):
        for d in (.1, .49, .85, 1.3):
            phi = rng.uniform(-np.pi, np.pi)
            b = d * radius * np.exp(1j*phi)
            g = (rng.normal()+1j*rng.normal())/np.sqrt(2)
            for theta in (.11, .83, 2.4):
                z = np.exp(1j*j*theta)
                u = np.conj(b)/d*g
                v = np.sqrt(1-radius**2)
                # Independent real/imag gaussian quadrature, with E|H|²=1.
                law = np.exp(2*d*np.real((u+v*(nodes[:,None]+1j*nodes[None,:]))*z)-d*d)
                direct = np.sum(law*weights[:,None]*weights[None,:])
                target = np.exp(2*np.real(np.conj(b)*g*z)-abs(b)**2)
                assert abs(direct-target) <= 2e-11*max(1.,target)
                normalizer_checks += 1

orders = 0
for n in (1, 2, 4, 9, 21, 64):
    j = np.arange(1,n+1)
    for c in (.25, .6, .9, 1.1):
        a = c/np.sqrt(j)
        for rep in range(4):
            b = a*rng.uniform(0,1,n)
            ca = np.sum(2*a[:,None]**2*np.cos(j[:,None]*phase),axis=0)
            cb = np.sum(2*b[:,None]**2*np.cos(j[:,None]*phase),axis=0)
            assert np.mean(np.exp(cb)) <= np.mean(np.exp(ca))+1e-10
            orders += 1

rooted = 0
max_integral = 0.
for c in (.15,.45,.72,.95,.99):
    delta = c*(1-c*c)/2
    xi=2*c*c-(2*c-delta)**2/4
    assert 0<delta<2*c and xi < 1
    for n in (16,63,128,511,2048):
        j=np.arange(1,n+1,dtype=float)
        h=np.cumsum(1/j)
        for u in np.geomspace(1e-7,np.pi,35):
            v=max(1., min(n,1/u))
            q=int(2**np.floor(np.log2(v)))
            cov=np.cumsum(np.cos(j*u)/j)
            # Exact Gaussian tilting means, using the Fourier formula.
            assert h[q-1]-cov[q-1] <= u*u*q*(q+1)/4+1e-12
            shifted_mean=2*c*(h[q-1]+cov[q-1])
            z=((2*c+delta)*h[q-1]-shifted_mean)/np.sqrt(2*h[q-1])
            double_factor=np.exp(2*c*c*cov[-1])
            prob=ndtr(z)
            ratio=double_factor*prob/v**xi
            assert ratio < 100
            max_integral=max(max_integral,float(ratio))
            rooted+=1
print(json.dumps({"conditional_gaussian_quadratures":normalizer_checks,
    "full_likelihood_second_moment_orders":orders,"rooted_double_tilt_controls":rooted,
    "max_bounded_rooted_ratio_below_100":bool(max_integral<100),
    "seed":20270101,"scope":"finite controls only; no empirical proof of the critical asymptotic"},sort_keys=True))
