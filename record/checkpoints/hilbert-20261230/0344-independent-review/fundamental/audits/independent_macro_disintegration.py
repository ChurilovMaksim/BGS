#!/usr/bin/env python3
"""Independent finite tests for the macro-conditioned secular center; no limit certified."""
import sys
if sys.flags.optimize: raise SystemExit("refusing optimized Python")
from math import factorial
from fractions import Fraction
import numpy as np
from scipy.optimize import brentq
import json
def ok(x,m):
    if not x: raise RuntimeError(m)
def run():
    ns=fft=geom=fold=0;worst=0.
    for br in [Fraction(1,7),Fraction(1,2),Fraction(9,10)]:
        b=float(br)
        for nt in [0.2,0.6,1.4,2.1]:
            a=(np.arange(4096)+.371)/4096;h=-np.pi*b*np.sin(2*np.pi*a);rho=1+b*np.cos(2*np.pi*a)
            B=np.exp(1j*nt*h-np.pi*nt*rho)
            for k in range(-12,13):
                approx=np.mean(B*np.exp(-2j*np.pi*k*a))
                target=np.exp(-np.pi*nt)*(-np.pi*nt*b)**k/factorial(k) if k>=0 else 0
                ok(abs(approx-target)<2e-13,"macro signed Fourier orientation");fft+=1
        g=lambda x:1+b*np.cos(2*np.pi*x)
        G=lambda x:x+b*np.sin(2*np.pi*x)/(2*np.pi)
        for L in [17,49,81]:
            loc=np.array([brentq(lambda x:G(x)-(j+.5)/L,0,1,xtol=5e-16) for j in range(L)])
            for j in range(1,L-1):
                inc=L*(loc[j+1]-loc[j]);err=abs(inc-1/g(loc[j]))
                ok(err<=np.pi*b/((1-b)**3*L)+1e-10,"quantile spacing with Taylor remainder")
                geom+=1;worst=max(worst,err*L)
            for K in [2,3,7,10]:
                points=(np.arange(K)[:,None]+loc)/K
                for origin in [.173,.673,.911]:
                    s=(K*origin)%1
                    for z in [.31+.13j,.2+1.4j]:
                        h1=np.pi*np.mean(1/np.tan(np.pi*(points-origin-z/(K*L))))
                        h2=np.pi*np.mean(1/np.tan(np.pi*(loc-s-z/L)))
                        ok(abs(h1-h2)<4e-11,"field folding independent direct arrays");fold+=1
            ns+=1
    print(json.dumps(dict(arrays=ns,fourier_modes=fft,quantile_gaps=geom,cot_fold=fold,max_N_times_spacing_error=round(worst,4)),sort_keys=True))
if __name__=="__main__":run()
