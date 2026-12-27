#!/usr/bin/env python3
"""Finite adversarial checks of radial/truncated determinant and centered dyadic estimates.
This finite replay does not prove a bound for the literal spectral array at all N.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction
from math import floor,ceil,log,log2,pi
import numpy as np


def pows(x,M):
    z=np.exp(2j*pi*x); zz=np.ones(len(x),complex); vv=[]
    for _ in range(M):
        zz*=z; vv.append(zz.sum())
    return np.array(vv)


def density_test(x,origin=.0):
    N=len(x); v=pows(x,ceil(N/4)-1); freqs=np.arange(1,len(v)+1)
    E=(abs(v)**2/freqs).sum(); fine=np.floor(((x-origin)%1)*N).astype(int)%N
    load=np.bincount(fine,minlength=N)
    lhs=sum(int(k)**2*max(0,log2(int(k)/128)) for k in load if k)
    assert lhs<=4096*E+1e-6
    M=8; counts=np.zeros(N,int)
    while M<=N:
        K=M//4; coarse=np.floor((x%1)*M).astype(int)%M
        heavy=np.where(load*M>64*N)[0]; counts[heavy]+=1
        nc=np.bincount(coarse,minlength=M); assigned=np.zeros(M,int)
        for t in heavy:
            hist=np.bincount(coarse[fine==t],minlength=M)
            assert np.count_nonzero(hist)<=2 # no exactly-on-floating-bin-boundary test here
            c=hist.argmax(); assert 2*hist[c]>=load[t]; assigned[c]+=load[t]
        assert np.all(assigned<=2*nc)
        A=sum(int(k)**2 for k in load[heavy])
        if K>1:
            Q=2/K**2*(abs(v[:K-1])**2*(1-np.arange(1,K)/K)**2).sum()
            assert A<=256*M*Q+1e-6
            assert 256*M*Q<=2048/K*(abs(v[:K-1])**2).sum()+2e-6
        M*=2
    for t,k in enumerate(load):
        if k: assert counts[t]+1e-13>=max(0,log2(k/128))
    return E


def radial(x):
    N=len(x); r=np.exp(-1/N); v=pows(x,60*N)
    m=np.arange(1,len(v)+1); E=np.sum(r**m*abs(v)**2/m)
    phase=2*pi*(x[:,None]-x[None,:]); detlog=-np.log(abs(1-r*np.exp(1j*phase))).sum()
    assert abs(E-detlog)<1e-9*max(1,E)
    return E

rng=np.random.default_rng(20261227)
cases=0
for N in (263,397,512,730):
    base=(np.arange(N)+.251)/N
    for k in (0,15,129,min(N,259),N):
        x=base.copy(); x[:k]=(.131+np.arange(k)*1e-13)%1
        for offset in (.0,.233/N,.731/N):
            density_test(x,offset); cases+=1
    for _ in range(4):
        x=rng.random(N); p=.156+rng.random()*.05
        x[:N//3]=p+rng.normal(size=N//3)*.0001/N
        density_test(x,rng.random()/N);cases+=1
print(f'PASS dyadic kernel support and 4096 energy inequality on {cases} nonaligned and clustered arrays')
for m in range(1,1000):
    assert sum(Fraction(1,2**i) for i in range(1,20) if 2**i>m)<=Fraction(2,m)
print('PASS exact 999 dyadic coefficient multiplicities')
for N in (6,7,9,13,16,19):
    clock=np.arange(N)/N
    ec=radial(clock)
    assert abs(ec+N*log(1-np.exp(-1)))<1e-9
    x=clock.copy(); x[1]=np.exp(-min(650.,float(N**3)))
    Et=radial(x)
    assert Et<=12*(N+log(N))
    tri=np.triu_indices(N,1)
    deficit=N*log(N)-2*np.sum(np.log(2*abs(np.sin(pi*(x[:,None]-x[None,:])[tri]))))
    assert deficit>min(650,N**3)
    radial(rng.random(N))
print('PASS positive full radial log determinant and tiny-gap contrast, 18 direct spectral arrays')
for N in (1024,2048):
    for k in (32,64,128,256):
        x=(np.arange(N)+.137)/N
        x[:k]=np.mean(x[:k])+np.arange(k)/(N**3*k)
        E=density_test(x,.238/N)
        assert .05 < E/(k*k*log(k)) < 3
for K in (8,16,32):
    d=K; N=d*K
    x=(np.arange(d).reshape(-1,1)/d+np.arange(K)/(2*N)).reshape(-1)
    vv=pows(x,d); assert np.max(abs(vv[:-1]))<1e-9
    assert abs(abs(vv[-1])-d/np.sin(pi/(2*K)))<1e-8
    bins=np.bincount(np.floor((x+.05/N)*N).astype(int)%N,minlength=N); assert bins.max()<=3
    assert abs(vv[-1])**2/(d*N)>=.39*K
print('PASS k² log k clustered sharpness and significant harmonic spike with bounded fine occupancy')
