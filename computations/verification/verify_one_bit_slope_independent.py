#!/usr/bin/env python3
"""Independent numerical tests of the finite one-bit inverse & H2 inequalities.
Direct level-root bracketing and arc integration, not the author's crossing polynomial.
No claim to test the limiting PV theorem or native Sine2.
"""
import sys
if not __debug__:raise SystemExit('optimized mode refused')
import numpy as np
from scipy.optimize import brentq
T=2*np.pi

def check(x,m):
    if not x:raise RuntimeError(m)

def arcs(th,p):
    th=np.sort(np.array(th)%T);N=len(th)
    def C(x):return np.sum(p/np.tan((x-th)/2))
    a=[]
    for i,x in enumerate(th):
        y=th[i+1] if i+1<N else th[0]+T
        # Midpoint-proportional inward guards preserve arbitrarily small test gaps.
        lo=x+1e-10*(y-x);hi=y-1e-10*(y-x)
        q1=brentq(lambda z:C(z)-1,lo,hi,xtol=1e-14)
        q2=brentq(lambda z:C(z)+1,lo,hi,xtol=1e-14)
        check(x<q1<q2<y,'two threshold roots in proper order')
        if q2<=T:a.append((q1,q2))
        elif q1>=T:a.append((q1-T,q2-T))
        else:a.extend(((q1,T),(0,q2-T)))
    check(abs(sum(y-x for x,y in a)-np.pi)<1e-9,'exact half-circle by independent root bracketing')
    return sorted(a)

def schur(th,p,z):
    roots=np.exp(1j*th);F=np.sum(p*(roots+z)/(roots-z));return (F-1)/(F+1)

def reconstruct(A,z):
    k=np.arange(1,801);B=sum((np.exp(-1j*k*x)-np.exp(-1j*k*y))/(1j*k*T) for x,y in A)
    return -np.tan(np.pi*np.dot(B,z**k))

def symmetric_difference(A,B):
    overlap=sum(max(0,min(y,v)-max(x,u)) for x,y in A for u,v in B)
    return (sum(y-x for x,y in A)+sum(v-u for u,v in B)-2*overlap)/T

if __name__=='__main__':
    rng=np.random.default_rng(20261228);cases=0;metric=0;worst=0.;allsets=[]
    for n in (3,4,7,9,13,21):
        for trial in range(8):
            th=np.sort(rng.uniform(0,T,n));p=rng.dirichlet(np.ones(n)*(0.35 if trial%2 else 1.0));p=np.maximum(p,1e-5);p/=sum(p)
            if trial==0:th=np.arange(n)*T/n;p=np.ones(n)/n
            A=arcs(th,p);allsets.append((th,p,A))
            for z in (.2+.1j,-.4+.3j,.8j,.75*np.exp(1.7j)):
                err=abs(reconstruct(A,z)-schur(th,p,z));worst=max(worst,err);check(err<2e-8,'strip Fourier inversion');cases+=1
    grid=(np.arange(32768)+.271)*T/32768;roots_grid=np.exp(1j*grid)
    for j in range(0,len(allsets)-1,2):
        th,p,A=allsets[j];th2,p2,B=allsets[j+1];d=symmetric_difference(A,B)
        def boundary(t,w):
            C=np.sum(w[:,None]/np.tan((grid[None,:]-t[:,None])/2),axis=0);return (1j*C-1)/(1j*C+1)
        x=boundary(th,p);y=boundary(th2,p2);D2=np.mean(abs(x-y)**2)
        check(D2<=2*np.pi**2*d+1e-3,'forward H2 inequality')
        for eps in (.07,.18,.4,.7):check(d<=2*np.arcsin(eps)/np.pi+D2/eps**2+1e-3,'inverse H2 inequality');metric+=1
    # Two masks with identical fair scalar marginals but a genuinely distinct geometry.
    a=arcs(np.arange(5)*T/5,np.ones(5)/5);b=arcs(np.array([.01,.04,.16,2.,5.]),np.ones(5)/5)
    check(symmetric_difference(a,b)>.1,'fair one-point bit alone is a negative control')
    print(f'PASS {cases} independent arc-integral inversions, {metric} global H2 tests, fair one-point negative control; max inversion error={worst:.3g}')
