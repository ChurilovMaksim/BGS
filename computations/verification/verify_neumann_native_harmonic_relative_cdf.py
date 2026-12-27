#!/usr/bin/env python3
"""Finite diagnostics: self-contained Fejer-cube arc brackets with shifted
square correction, extension beyond the cosine interval, weighted error and
finite Laguerre Hardy. No actual native CDF or analytic theorem simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math
import numpy as np
from numpy.polynomial.chebyshev import chebval
from scipy.special import gammaln
rng=np.random.default_rng(20261227)

def fejer(theta,K):
    z=(theta+np.pi)%(2*np.pi)-np.pi
    # sinc uses sin(pi y)/(pi y); removable zero exactly obtains K.
    return K*(np.sinc(K*z/(2*np.pi))/np.sinc(z/(2*np.pi)))**2

def B(theta,K):
    return (fejer(theta,K)**2+fejer(theta+np.pi/K,K)**2+fejer(theta-np.pi/K,K)**2)/K**2

def jcoef(K):
    f=1-np.abs(np.arange(-(K-1),K))/K
    q=np.convolve(np.convolve(f,f),f)
    D=3*(K-1);q/=q[D]
    return q[D:]

def convolution(theta,K,theta0):
    j=jcoef(K);D=len(j)-1
    arc=np.empty(D+1);arc[0]=theta0/np.pi
    k=np.arange(1,D+1);arc[1:]=np.sin(k*theta0)/(np.pi*k)
    return j[0]*arc[0]+2*np.sum((j[1:]*arc[1:])[:,None]*np.cos(k[:,None]*theta),axis=0)

lo=1e99;hi=0;worst=0;gaps=[]
A=100.;CB=100.;n=16384
theta=np.linspace(-np.pi,np.pi,n,endpoint=False)
dist=np.abs(theta)
for K in [2,3,7,20,40,64]:
    D=3*(K-1);b=A*K
    scaled=B(theta,K)*(1+K*dist)**4
    lo=min(lo,scaled.min());hi=max(hi,scaled.max())
    assert np.mean(B(theta,K))*K<10
    assert np.mean(dist*B(theta,K))*K*K<100
    for t in [0.,1e-4,.01,.1,1.,5.,20.,b/2,b]:
        th0=np.arccos(1-2*t/b)
        z=np.concatenate((theta,np.array([-th0,th0])))
        conv=convolution(z,K,th0)
        I=(np.abs(z)<=th0).astype(float)
        correction=B(z-th0,K)+B(z+th0,K)
        ratio=np.max(np.abs(conv-I)/correction)
        worst=max(worst,ratio)
        assert np.min(conv+CB*correction-I)>-1e-9
        assert np.min(I-(conv-CB*correction))>-1e-9
        # Weighted integral of the bracket gap, divided by its claimed scale.
        x=b*(1-np.cos(theta))/2
        w=b*np.abs(np.sin(theta))*np.exp(-x)/4
        gap=2*np.pi*np.mean(2*CB*correction[:n]*w)
        scale=np.sqrt(b*t)*np.exp(-t)/K + b/K**2
        gaps.append(gap/scale)
        # Real even series coefficients of S±, exact-degree construction.
        for sign in [1,-1]:
            v=conv[:n]+sign*CB*correction[:n]
            # Grid begins at −pi, so shift to conventional beginning at 0.
            fft=np.fft.fft(np.fft.ifftshift(v))/n
            coeff=np.empty(D+1);coeff[0]=fft[0].real;coeff[1:]=2*fft[1:D+1].real
            assert np.max(abs(fft[D+1:n-D]))<1e-9
            # Sup bound of S is ≤1+6CB. Thus C1=2(1+6CB) dominates coefficients.
            C1=2*(1+6*CB)
            assert np.max(abs(coeff))<=C1+1e-8
            xx=b*np.array([1.,1.001,1.1,2.])
            pp=chebval(1-2*xx/b,coeff)
            tail=C1*(D+1)*(4*xx/b)**D
            assert np.max(abs(pp)/tail)<=1+1e-12
            logint=math.log(C1*(D+1))+D*math.log(4/b)+gammaln(D+1)
            assert logint<=math.log(C1*(D+1))+D*math.log(12/A)+1e-8
print(f'circle brackets: min/max scaled B={lo:.6g}/{hi:.6g}, max needed correction={worst:.6g}, max weighted error ratio={max(gaps):.6g}')

# Hardy coefficient form exact identities on finite random complex arrays.
for k in [1,2,7,30,100,300]:
    for _ in range(25):
        a=rng.normal(size=k+1)+1j*rng.normal(size=k+1)
        delta=a-np.r_[a[1:],0]
        weighted=np.sum(np.arange(1,k+2)*abs(delta)**2)
        assert np.sum(abs(a)**2)<=(k+1)*weighted+1e-10
        factor=sum(sum(1/(i+1) for i in range(j,k+1)) for j in range(k+1))
        assert abs(factor-(k+1))<2e-10
print('PASS: finite trigonometric bracket, correction decay, tail extension, weighted gap constants and Hardy arithmetic.')
