#!/usr/bin/env python3
"""Finite physical analytic ratio tails and grouped signed-degree tail bound.
Tests actual finite unitary inputs, not an asymptotic native cancellation claim.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from math import exp,pi
from random import Random
import numpy as np
import sys,json

def main():
    if '--negative' in sys.argv:
        assert exp(-2)<0, 'deliberately false tail bound'
    rng=Random(625);T=8192;grid=np.arange(T)/T;z=np.exp(2j*pi*grid);freq=np.fft.fftfreq(T,d=1/T)
    ratio=tail=weighted=0;worst=0.
    for N in (3,5,7,11,17):
        u=np.exp(2j*pi*np.array([rng.randrange(101)/101 for j in range(N)]))
        for a,b in ((.3,.8),(.7,1.3),(1.2,2.4)):
            delta=(b-a)/3;r=exp(-a/N)
            def D(w):return np.prod(1-np.asarray(w)[...,None]*u,axis=-1)
            def B(w):return np.prod((np.asarray(w)[...,None]-r*u.conj())/(1-r*np.asarray(w)[...,None]*u),axis=-1)
            for s in ([0],[.1,-.2],[.4,.4,.7]):
                l=len(s);A=exp(-(b+a)/N)*np.exp(2j*pi*np.asarray(s)/N);C=exp(-(b-a)/N)*np.exp(2j*pi*np.asarray(s)/N)
                def Fun(w):return np.prod(np.array([D(c*w)/D(aa*w) for aa,c in zip(A,C)]),axis=0)
                large=z*exp(delta/N); val=Fun(large)
                bp=prod_list([B(exp(-b/N)*np.exp(2j*pi*v/N)*large) for v in s])
                cN=(-1)**N*np.prod(u)
                err=np.max(abs(val-cN**l*exp(a*l)*bp));worst=max(worst,err)
                assert err<1e-10 and np.max(np.abs(val))<=exp(a*l)+1e-10
                ratio+=1
                c=np.fft.fft(Fun(z))/T;big=np.fft.fft(val)/T
                assert np.sum(abs(c[freq<0])**2)<1e-20
                assert exp(-2*a*l)*np.sum(abs(big)**2)<=1+1e-11
                for B0 in (1,2,4,8):
                    mask=(freq>B0*N)
                    assert exp(-2*a*l)*np.sum(abs(c[mask])**2)<=exp(-2*delta*B0)+1e-11
                    # compare weighted degree coefficients in a safe nonaliasing finite prefix
                    ms=np.arange(0,min(T//2,int(B0*N)+1))
                    assert np.max(abs(big[ms]-c[ms]*np.exp(delta*ms/N)))<1e-10
                    tail+=1
                weighted+=1
    print(json.dumps({"finite_inner_ratio_checks":ratio,"actual_analytic_tail_checks":tail,"weighted_parseval_checks":weighted,"max_ratio_error":float(worst),"status":"PASS"},sort_keys=True))

def prod_list(values):
    ans=1
    for v in values:ans=ans*v
    return ans

if __name__=='__main__':main()
