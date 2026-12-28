#!/usr/bin/env python3
"""Independent exact scalar/kernel controls and labelled floating diagnostic of CDF brackets."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import factorial, pi
from itertools import product
import numpy as np

def ck(p,msg):
    if not p:raise AssertionError(msg)

# Exact Hardy factor and several nontrivial coefficient vectors.
nh=0
for k in range(1,101):
    ck(sum(F(1,i+1) for j in range(k+1) for i in range(j,k+1))==k+1,"Hardy exact factor")
    for seed in range(5):
        a=[F((j*j+seed*3*j+seed)%13-6,j+2) for j in range(k+1)]
        b=[F((j*7+seed*2)%9-4,j+1) for j in range(k+1)]
        a.append(F(0));b.append(F(0))
        un=sum(x*x+y*y for x,y in zip(a,b))
        wt=sum((j+1)*((a[j]-a[j+1])**2+(b[j]-b[j+1])**2) for j in range(k+1))
        ck(un<=(k+1)*wt,"Hardy quadratic check")
        nh+=1
# Exact Laurent convolution of Fejér coefficients (not author's code).
def conv(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]=c.get(i+j,F(0))+x*y
    return c
J={}
ncoef=0
for K in (2,3,4,5,8,12,16,24,32,48,64):
    ff={j:F(K-abs(j),K) for j in range(1-K,K)}
    ck(ff[0]==1 and sum(ff.values())==K,"Fejer exact mass/peak")
    c=conv(conv(ff,ff),ff)
    ck(max(c)==3*(K-1) and min(c)==-3*(K-1),"exact J degree")
    ck(c[0]>0 and F(K*K,4)<=c[0]<=K*K,"F^3 mass rough bounds")
    J[K]={j:v/c[0] for j,v in c.items()}
    ck(J[K][0]==1 and all(J[K][j]==J[K][-j] for j in J[K]),"J normalized even")
    ncoef+=len(c)
# Exact Chebyshev exterior bound and tail factorial.
ntail=0
for xoverb in (F(1),F(101,100),F(3,2),F(2),F(10)):
    y=1-2*xoverb
    T0,T1=F(1),y
    for j in range(1,50):
        ck(abs(T1)<=(4*xoverb)**j,"Chebyshev exterior")
        T0,T1=T1,2*y*T1-T0
        ntail+=1
for K in range(2,101):
    b=100*K;D=3*(K-1)
    ck(F(4,b)**D*factorial(D)<=F(12,100)**D,"exact Exp tail bound")
    ntail+=1
print(f"PASS exact {nh} Hardy quadratics, {ncoef} rational normalized kernel coefficients, {ntail} polynomial exterior/tail bounds")
# Numerical diagnostics ONLY: dense shifted-kernel lower/upper and closed-arc bracket.
def wrap(t):
    return (t+pi)%(2*pi)-pi
def Fej(K,t):
    t=wrap(np.asarray(t))
    return K*(np.sinc(K*t/(2*pi))/np.sinc(t/(2*pi)))**2
def B(K,t):
    return (Fej(K,t)**2+Fej(K,t+pi/K)**2+Fej(K,t-pi/K)**2)/K**2
minscaled=float("inf");maxscaled=0.0;maxratio=0.0;narc=0
for K in J:
    # dense grid and explicitly included translates / removable zeros
    theta=np.linspace(-pi,pi,16001)
    theta=np.concatenate((theta, np.array([0,pi/K,-pi/K,2*pi/K,-2*pi/K])))
    b=B(K,theta)
    scaled=b*(1+K*np.abs(wrap(theta)))**4
    minscaled=min(minscaled,float(scaled.min()))
    maxscaled=max(maxscaled,float(scaled.max()))
    ck(np.all(b>0),"numerical B not zero")
    js=np.arange(1,3*(K-1)+1)
    jc=np.array([float(J[K][int(j)]) for j in js])
    for th0 in (0.,1.0/K**2,1./K,pi/K,0.07,0.31,pi/2,pi-1./K,pi):
        if not (0<=th0<=pi):continue
        th=np.concatenate((theta,np.array([-th0,th0])))
        # I*J exactly expressed by Fourier coefficients, evaluated numerically.
        ih=np.sin(js*th0)/(pi*js)
        smooth=th0/pi + np.sum((2*jc*ih)[:,None]*np.cos(js[:,None]*th[None,:]),axis=0)
        Iclosed=(np.abs(th)<=th0).astype(float)
        correction=B(K,th-th0)+B(K,th+th0)
        ratio=np.abs(Iclosed-smooth)/correction
        maxratio=max(maxratio,float(ratio.max()))
        ck(float(ratio.max())<100,"numerical bracket constant100")
        narc+=len(th)
print(f"DIAGNOSTIC {narc} closed-arc grid evaluations; scaled B min {minscaled:.9g}, max {maxscaled:.9g}; max bracket ratio {maxratio:.9g}")
# Exact threshold arithmetic: relative small-ball and upper-tail bound exponents stated.
for r in (12,24,100,1000,10000):
    K=r//3;D=3*(K-1)
    ck(K>=r/4 and D<=r and 100*K>=25*r,"tail scale")
