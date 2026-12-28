#!/usr/bin/env python3
"""Independent stress tests of the three-temperature mechanism, including the a->1 boundary.
Finite tests only; the stable limit and weak-Sine conditioning are proved analytically.
"""
import json
from fractions import Fraction as F
import mpmath as mp
import numpy as np


def must(x,s):
    if not x: raise RuntimeError(s)


def run():
    # Test the analytic small-Laplace asymptotic directly by the exact Bessel evaluation
    # E exp(-h/Gamma(a))=2 h^(a/2)K_a(2 sqrt(h))/Gamma(a) at precisions near a=1.
    n=0
    for a0 in ["0.125","0.25","0.6","0.83","0.95","0.99"]:
        with mp.workdps(600):
            a=mp.mpf(a0);h=mp.mpf(10)**-480
            loss=1-2*h**(a/2)*mp.besselk(a,2*mp.sqrt(h))/mp.gamma(a)
            rat=loss/(h**a*mp.gamma(1-a)/mp.gamma(1+a))
            must(abs(rat-1)<mp.mpf("0.001"),"stable Laplace intensity "+a0);n+=1
    # Exact hierarchy exponents for temperatures very close to the borderline.
    for j in [25,100,402]:
        for a in map(F,["1/8","3/4","19/20","99/100","999/1000"]):
            # Lower bound for log ratio of C/B: (1-a)*(j^4-j^2-1)-4a log j;
            # use log j < j to get a sufficient exact rational test.
            must((1-a)*(j**4-j**2-1)>4*a*j,"hierarchy finite tail");n+=1
    # Worst dense-macro example: around each of k increasingly many macroscopic clock sites, all others
    # can cluster arbitrarily. No rate follows. e_N(T) stays as slow as 1/k rather than O(1/N).
    cases=0
    for N,K in [(432,6),(540,9),(600,10),(1200,12)]:
        M=N//K; x=np.repeat(2*np.pi*np.arange(K)/K,M)+1e-11*np.tile(np.arange(M),K)
        y=x.copy();r=4; y[:r]+=np.array([.3,-.3,.28,-.28])/N
        clocks=np.arange(-N,N+1)
        old=np.exp(1j*clocks[:,None]*x).sum(axis=1)
        new=np.exp(1j*clocks[:,None]*y).sum(axis=1)
        en=(abs(old)**2).sum()/N**3
        bound=4*r*np.sqrt(len(clocks)/N)*np.sqrt(en)+4*r*r*len(clocks)/N**2
        tv=abs(abs(new)**2-abs(old)**2).sum()/N**2
        must(tv<bound,"absolute TV Cauchy envelope")
        must(1.7/K<en<2.2/K,"slow macro convergence adversary")
        must(abs(np.prod(np.exp(1j*x))-np.prod(np.exp(1j*y)))<2e-12,"determinant")
        cases+=1
    print(json.dumps(dict(high_precision_laplace_and_exact_temperature_checks=n,
                          concentrated_macroscopic_band_adversaries=cases),sort_keys=True))


if __name__=="__main__": run()
