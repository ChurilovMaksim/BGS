#!/usr/bin/env python3
"""Bounded controls: exact-frame Fourier mark identity, positive finite Gaussian
mollifier and deterministic all-subset product bound. No actual nonlinear root simulation."""
import numpy as np
import json,math
from itertools import product
from random import Random

def check(x):
    if not x:raise RuntimeError('failed')
maxaw=0.; aw=0
M=80
q=np.arange(M)/M;p=q
for N in (3,5,7,9):
    js=np.arange(N); shifts=np.arange(-4,5)
    t=js[None,None,:,None]/N-q[:,None,None,None]-shifts[None,None,None,:]
    g=(2/N)**.25*np.sum(np.exp(-np.pi*N*t*t+2j*np.pi*N*p[None,:,None,None]*t),axis=3)
    for k,l in product(range(-3,4),repeat=2):
        marker=np.exp(2j*np.pi*(k*q[:,None]+l*p[None,:])); act=N*np.einsum('ab,abi,abj->ij',marker,g,g.conj())/M**2
        target=np.zeros((N,N),complex)
        for j in js:target[j,(j+l)%N]=np.exp(-np.pi*(k*k+l*l)/(2*N)+2j*np.pi*k*(j+l/2)/N)
        err=float(np.max(np.abs(act-target)));maxaw=max(maxaw,err);check(err<1e-10);aw+=1

# Positive finite Fourier mollifier (2D), exact support and convolution coeff via FFT.
moll=0; maxmoll=0.; minval=1.
for radius in (2,4,7):
 for r in (.12,.25,.5):
    n=np.arange(-radius,radius+1); eta=np.exp(-np.pi*r*r*(n[:,None]**2+n[None,:]**2)); Z=float(np.sum(eta*eta)); M=64
    q=np.arange(M)/M; E=np.exp(2j*np.pi*q[:,None]*n[None,:]); F=E@eta@E.T; g=np.abs(F)**2/Z; minval=min(minval,float(g.min()));check(abs(float(g.mean())-1)<1e-12 and g.min()>=0)
    Fourier=np.fft.fft2(g)/M**2
    for a,b in product(range(-2*radius-1,2*radius+2),repeat=2):
        expected=0.
        for i,j in product(range(2*radius+1),repeat=2):
            ii=i-a;jj=j-b
            if 0<=ii<2*radius+1 and 0<=jj<2*radius+1:expected+=eta[i,j]*eta[ii,jj]/Z
        err=abs(Fourier[a%M,b%M]-expected);maxmoll=max(maxmoll,float(err));check(err<1e-12);moll+=1

# Deterministic bound (11) for arbitrary complex joint coefficients satisfying
# product majorant. Random phases maximize nothing; include all aligned adverse.
rng=Random(60107); subset=0; maxratio=0.
for m in range(2,11):
 for trial in range(30):
    C=1+rng.random(); F=[rng.random()/3 for _ in range(m)]; P=set(rng.sample(range(m),rng.randrange(1,m))); Q=list(set(range(m))-P)
    pref=math.prod(C*F[i] for i in P); bnd=pref*math.expm1(C*sum(F[i] for i in Q)); S=0j
    for bits in product((0,1),repeat=len(Q)):
        T=[Q[j] for j,b in enumerate(bits) if b];
        if not T:continue
        amp=pref*math.prod(C*F[i] for i in T); phi=rng.uniform(0,2*math.pi)
        if trial==0:S+=amp # aligned adverse
        else:S+=amp*complex(math.cos(phi),math.sin(phi))
    check(abs(S)<=bnd+1e-12);maxratio=max(maxratio,abs(S)/bnd);subset+=1
print(json.dumps(dict(status='PASS',AW_fourier_checks=aw,max_AW_error=maxaw,finite_mollifier_coefficients=moll,max_mollifier_error=maxmoll,min_mollifier=minval,subset_product_checks=subset,max_subset_bound_ratio=maxratio),sort_keys=True))
