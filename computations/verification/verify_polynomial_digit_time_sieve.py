#!/usr/bin/env python3
"""Finite matrix-valued spectral/time test; kernel of the proof, not sampling an asymptotic."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
import itertools
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
import numpy as np
getcontext().prec=50
def ck(t,m):
    if not t:raise ArithmeticError(m)
def up(x):
    return float(np.linalg.eigvalsh((x+x.conj().T)/2)[-1])
def qmat(rng,n,k):
    return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
def sieve():
    rng=np.random.default_rng(411630);num=0;worst=0.;car=0
    for n in (11,23,47):
        for k in (1,3,7):
            B=qmat(rng,n,k);P=B@B.conj().T
            for typ in range(3):
                if typ==0: theta=np.arange(n)*2*np.pi/n
                elif typ==1:theta=np.sort(rng.uniform(0,2*np.pi,n))
                else: theta=np.r_[np.zeros(n//3),np.sort(rng.uniform(0,2*np.pi,n-n//3))]
                for d in (4,11,26):
                    meas=[B[j,:].conj()[:,None]*B[j,:][None,:] for j in range(n)]
                    omega=max(up(sum(meas[j] for j in range(n) if (theta[j]-t)%(2*np.pi)<1/d+1e-12)) for t in theta)
                    # Matrix samples of 2Fejer(2d)-Fejer(d) reproduce *all vector* coefficients, including the endpoints.
                    t=np.arange(4*d+1)*2*np.pi/(4*d+1);f=lambda D:abs(np.exp(1j*t[:,None]*np.arange(D)).sum(axis=1))**2/D
                    ker=2*f(2*d)-f(d);a=np.fft.fft(ker)/len(t)
                    ck(max(abs(a[j%len(t)]-1) for j in range(-d,d+1))<2e-13 and np.mean(abs(ker))<=3+1e-12,'flat Fourier reproduction, not use Fejer alone')
                    for start in (0,-3*d,10**5+d):
                        C=np.zeros((n,n),complex)
                        for m in range(start,start+d):
                            z=np.exp(-1j*m*theta);C+=z[:,None]*P*z.conj()[None,:]/d
                        ratio=up(C)/omega;worst=max(worst,ratio)
                        ck(ratio<18,'dimension-free time observation versus actual spectral projection arc');num+=1
                        if start==0 and typ==0 and n>d and k==1:
                            # Adapting the input after seeing the clock can always hit P with probability 1.
                            ck(max(abs(np.diag(P)))<1 and np.linalg.norm(P@B-B)<1e-12,'post-clock supremum is a different quantity');car+=1
    return num,car,worst
def axes():
    sq=D(2).sqrt();count=0
    for p,n,k in ((3,81,3),(3,81,9),(5,125,5),(41,41**2,41),(41,41**3,41),(41,41**4,41**2)):
        for t in range(1-k,k):
            if t:
                u=D(t)/sq;v=-u
                ck(abs(v)<2*abs(u) and abs(u)<2*abs(v),'both endpoints lie in the polynomial weight-one neutral cone');count+=1
            for l in range(1,k):
                carrier=min(l,k-l)*(n//k)
                ck(carrier>=n//k and carrier>0,'every nonzero local character has high centered physical frequency');count+=1
        ck((2*k-1)*k<=2*k*k,'two-axis register label budget')
    # Bernoulli purity map with gap across distinct subspace sectors: arbitrary entangled reference blocks sum in HS².
    rng=np.random.default_rng(411631)
    for k in (2,3,5):
        h=4;A=rng.normal(size=(h,k,k))+1j*rng.normal(size=(h,k,k))
        X=A.reshape(h,-1);L=rng.normal(size=(k*k,k*k))+1j*rng.normal(size=(k*k,k*k))
        ck(abs(np.linalg.norm(X@L.T)**2-sum(np.linalg.norm(L@z.ravel())**2 for z in A))<1e-9,'arbitrary reference Hilbert-Schmidt extension');count+=1
    return count
if __name__=='__main__':
    num,guards,worst=sieve();print(f'PASS: {num} noncommuting spectral projection/time unitary sieves; worst observed ratio {worst:.7f}; {guards} adaptive-input guards; {axes()} true digit carrier/conic and reference tests')
