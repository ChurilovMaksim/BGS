#!/usr/bin/env python3
"""Independent finite scalar checks for weighted relative-gap/Abel route.
Numerical arbitrary spectrum examples test exact identities, NOT literal
pinned asymptotic cancellation or a native spectral distribution."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
from fractions import Fraction as Q
import math
rng=np.random.default_rng(4130)
def w(t):return 16*np.maximum(0,1-4*abs(t-1.5))**2
def K(x):
    x=np.asarray(x,float);z=np.pi*x/2
    zz=np.empty_like(x)
    mask=abs(x)<1e-5
    zz[mask]=8/3-((np.pi*x[mask])**2)/30 # stable Taylor near zero
    zz[~mask]=64/(np.pi*x[~mask])**2*(1-np.sin(z[~mask])/z[~mask])
    return zz
def g(x):return K(x)*np.cos(3*np.pi*np.asarray(x))
def data(theta):
    return (((theta[:,None]-theta[None,:]+.5)%1)-.5).reshape(-1)
for N in (9,17,41):
    theta=rng.random(N);phi=rng.random(N);phi[0]=phi[1]  # possible extra stationary atom
    d1=N*data(theta);d2=N*data(phi)
    m=np.arange(1,2*N+1);weights=w(m/N)
    trs1=np.abs(np.exp(2j*np.pi*m[:,None]*theta).sum(axis=1))**2
    trs2=np.abs(np.exp(2j*np.pi*m[:,None]*phi).sum(axis=1))**2
    V=np.dot(weights,trs1-trs2)/N**2
    def fN(x):return (weights[:,None]*np.cos(2*np.pi*m[:,None]*x[None,:]/N)).sum(axis=0)/N
    exact=(fN(d1).sum()-fN(d2).sum())/N
    assert abs(exact-V)<1e-10
    period=g(d1);period2=g(d2)
    for ell in range(1,2001):
        for k in (-ell,ell):
            period+=g(d1+k*N);period2+=g(d2+k*N)
    P=(period.sum()-period2.sum())/N
    assert abs(P-V)<5e-5  # finite alias truncation tail
    cont=(g(d1).sum()-g(d2).sum())/N
    assert abs(cont-V)<200/N
    # Finite Fubini/Stieltjes integration on the radial pushforward, with
    # repeated values and origin atom included exactly.
    R=N/2;events={}
    for xs,si in ((d1,1),(d2,-1)):
        for y in abs(xs):
            if y<=R:events[y]=events.get(y,0)+Q(si,N)
    c=Q(0);prev=0.;I=0.
    for y,k in sorted(events.items()):
        I+=float(c)*(float(g(np.array([y]))[0])-float(g(np.array([prev]))[0]))
        c+=k;prev=y
    I+=float(c)*(float(g(np.array([R]))[0])-float(g(np.array([prev]))[0]))
    st=float(c)*float(g(np.array([R]))[0])-I
    assert abs(st-cont)<1e-10
    # Independent relative determinant-phase calculation on a circle.
    a=1.2;r=np.exp(-a/N)
    L=2048 if N<=17 else 8192
    x=N*np.arange(-L//2,L//2)/L
    phase=np.zeros(L)
    for chunk in range(0,L,256):
        XX=x[chunk:chunk+256]
        z=r*np.exp(2j*np.pi*XX[:,None]/N)
        l1=np.log(1-z*np.exp(2j*np.pi*d1[None,:]/N)).sum(axis=1)
        l2=np.log(1-z*np.exp(2j*np.pi*d2[None,:]/N)).sum(axis=1)
        phase[chunk:chunk+len(XX)]=np.imag(l1-l2)
    hp=-(2*np.pi/N**2)*(m[:,None]*weights[:,None]*np.exp(a*m[:,None]/N)*np.sin(2*np.pi*m[:,None]*x[None,:]/N)).sum(axis=0)
    A=np.sum(phase*hp)*(N/L)/(np.pi*N)
    assert abs(A-V)<1e-8
    print("Gap kernel, exact Stieltjes, relative determinant phase",N,"Vdiff",V,
          "discrete",abs(exact-V),"phase",abs(A-V),"alias",abs(P-V))
print("All trace-sensitive parity finite identity controls passed.")
