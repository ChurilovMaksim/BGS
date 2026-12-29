#!/usr/bin/env python3
"""Separate finite guards for the frozen compatible-trace power-saving proof."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from decimal import Decimal as D,getcontext,ROUND_FLOOR
import math
import cmath
import numpy as np
getcontext().prec=64
def ck(ok,msg):
    if not ok:raise ArithmeticError(msg)
def mul(t,x):return (t[0][0]*x[0]+t[0][1]*x[1],t[1][0]*x[0]+t[1][1]*x[1])
def c(x):return x-(x+D('.5')).to_integral_value(rounding=ROUND_FLOOR)
def words():
    lam=3+2*D(2).sqrt();v=1/lam;B=((3,-2),(-4,3));S=tuple(tuple((D(lam if i==j else 0)-D(B[i][j]))/(lam-v) for j in range(2)) for i in range(2));seen={};n=0
    for i,j in product(range(-19,20),repeat=2):
        ps=mul(S,(i,j));pu=(i-ps[0],j-ps[1]);zs={}
        for t in range(-16,17):
            z=[-v**t*a for a in ps] if t>=0 else [lam**t*a for a in pu]
            zs[t]=tuple(c(x) for x in z)
        jumps=[]
        for t in range(-16,16):
            raw=mul(B,zs[t]);e=tuple(int((x-y).to_integral_value()) for x,y in zip(raw,zs[t+1]))
            ck(all(abs(x-y-z)<D('1e-52') for x,y,z in zip(raw,zs[t+1],e)),'centered exact integer carrier')
            if max(map(abs,zs[t]))<D('.009'):ck(e==(0,0),'no jump at an inactive date')
            if e!=(0,0):jumps.append((t,e))
        key=tuple(jumps);ck(key not in seen,'full two-sided sparse identity distinguishes lattice labels');seen[key]=(i,j);n+=1
    return n
def pulses():
    total=0;rng=np.random.default_rng(411628)
    for K in range(2,7):
        words=list(product((0,1),repeat=K));a=rng.uniform(.25,.55,K);angles=rng.uniform(.12,.49,K);ph=np.exp(-2j*np.pi*angles)
        q=max(abs((1-a)+a*ph))
        for g in (.008,.025,.048):
            corr=[];sup=[];interval=[]
            for h in range(K):
                for rad in (1,2):
                    I=list(range(max(0,h-rad),min(K,h+rad+1)));f=rng.uniform(-g**rad,g**rad,2**len(I))
                    interval.append(I);corr.append(f);sup.append(max(abs(f)))
            weights=[];V=[]
            for w in words:
                q0=np.prod([a[i] if z else 1-a[i] for i,z in enumerate(w)])
                s=sum(f[sum(w[j]<<i for i,j in enumerate(I))] for I,f in zip(interval,corr));weights.append(q0*np.exp(s));V.append(np.prod([ph[i] for i,x in enumerate(w) if x]))
            # Check expansion inequality for every subcollection of intervals via upper factorization, even with repeated phase subset sums.
            ratio=abs(np.dot(weights,V))/sum(weights)
            bound=q**K*np.exp(sum(sup))*np.prod([1+q**(-len(I))*np.expm1(s) for I,s in zip(interval,sup)])
            ck(ratio<=bound+2e-13,'normalized weighted separated bits vs Gibbs interaction tariff');total+=1
    return total
def packing():
    rng=np.random.default_rng(411729);num=0
    for mod,step in ((7,1),(9,3),(12,4),(12,6),(15,5)):
        for phase in (0,1):
            # A common envelope in L²(nu), actual values translate under a decidedly noninjective label map.
            z=np.arange(mod);m=mod//math.gcd(mod,step);nu=rng.uniform(.1,2,mod);nu/=sum(nu)
            a=nu*(np.ones(mod) if phase==0 else .7*np.exp(2j*np.pi*rng.uniform(size=mod)))
            Y=np.array([np.sum(a*np.exp(2j*np.pi*z*x/mod)) for x in z]);ls=np.arange(-2*mod,2*mod+1)
            F=lambda j:np.sum(nu*np.exp(2j*np.pi*z*j*step/mod))
            for s in (.13,.30,.56):
                E=set(np.nonzero(abs(Y)>=s)[0]);counts=[];lhs=0.
                for x in z:
                    A=[int(l) for l in ls if abs(Y[(x+l*step)%mod])>=s];J=[]
                    for l in A:
                        if all(abs(F(l-j))<=s*s/8+1e-13 for j in J):J.append(l)
                    D=[int(l) for l in range(-4*mod,4*mod+1) if abs(F(l))>s*s/8-1e-13]
                    ck(len(J)<=8/s**2 and len(A)<=len(J)*len(D),'noninjective collisions charge index multiplicity, not distinct twists')
                    for l in A:ck(any(l-j in D for j in J),'maximal Fourier packing covers every label')
                    counts.append(len(A))
                    if x in E:lhs+=sum(abs(Y[(x+l*step)%mod])**2 for l in ls)
                rhs=sum((abs(Y)**2)*counts);ck(abs(lhs-rhs)<2e-10,'signed label shift double-count exact before bound')
                if len(E)>0:
                    ck(max(counts)>=sum(int((step*l)%mod==0) for l in ls),'collapse all duplicates would lose physical multiplicity')
                ck(len({int((step*l)%mod) for l in ls})<len(ls),'genuine noninjectivity negative control');num+=1
    return num
if __name__=='__main__':
    print('PASS: independent exact-integer centered jump words',words(),'; Gibbs weighted finite pulse products',pulses(),'; noninjective finite label Gram packing/double-count fixtures',packing(),'; scientific scope finite, not fixed pin')
