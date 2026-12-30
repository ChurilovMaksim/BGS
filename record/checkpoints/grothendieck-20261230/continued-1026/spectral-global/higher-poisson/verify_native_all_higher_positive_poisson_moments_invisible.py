#!/usr/bin/env python3
"""Finite exact signed-edit geometry and Bernoulli variance; numerical radial norms.
No asymptotic or actual cubic mean bound is claimed from these tests.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from math import floor, pi, log, exp
from cmath import exp as cexp
import random
import numpy as np


def count(x,s,R):return sum(floor(s+R-v)-floor(s-v) for v in x)

def groups(x,k,K,eta):
    n=len(x); out=[]
    for i in range(0,n-n%k,k):
        a=x[i:i+k];g=a[-1]-a[0]
        if g>F(K,n):continue
        c=sum(a,F(0))/k;d=min(eta/n,c-a[0],a[-1]-c)/k
        b=[c+(2*j-(k-1))*d/2 for j in range(k)]
        assert d>0 and min(b)>=a[0] and max(b)<=a[-1] and sum(a)==sum(b)
        out.append((i,a,b))
    return out

def replace(x,ed,mask):
    y=list(x)
    for keep,(i,a,b) in zip(mask,ed):
        if keep:y[i:i+len(a)]=b
    assert sum(x,F(0))==sum(y,F(0)) and all(a<b for a,b in zip(y,y[1:]))
    return y

def trace(x,m):return sum(cexp(2j*pi*m*float(a)) for a in x)

def main():
    rng=random.Random(301230); geo=primitive=bernoulli=radial=moment=0
    for n in (11,23,41,73):
        for trial in range(8):
            x=[F(a,10000) for a in sorted(set(rng.sample(range(1,9999),n-2))|{0,9999})]
            for k in (2,3,5):
                for K in (3,7,15):
                    ed=groups(x,k,K,F(1,1000)); y=replace(x,ed,[1]*len(ed))
                    for s in (F(0),F(1,8),F(1,3),F(1,2),F(7,8),F(9999,10000),F(-1,10000)):
                        assert abs(count(y,F(0),s%1)-count(x,F(0),s%1))<=k
                        primitive+=1
                        for R in (F(1,50),F(1,12),F(1,3),F(4,5)):
                            assert abs(count(y,s,R)-count(x,s,R))<=2*k;geo+=1
                    # Full signed radial norms for positive widths (finite numerical check).
                    for a in (0.25,1.):
                        M=min(20*n,240)
                        d=np.array([trace(y,m)-trace(x,m) for m in range(1,M+1)])
                        m=np.arange(1,M+1);E=np.sum(np.exp(-a*m/n)*np.abs(d)**2/m)/n
                        assert E<=100*k*k*(1+a**-2)+1e-10;radial+=1
    # Exact Bernoulli squared norm identity over rational pairs, exhaustive masks.
    for g in range(1,7):
        for trial in range(11):
            ds=[(F(rng.randrange(-5,6),3),F(rng.randrange(-5,6),7)) for j in range(g)]
            norm=lambda v:v[0]*v[0]+v[1]*v[1]
            normsum=norm((sum(z[0] for z in ds),sum(z[1] for z in ds)))
            for f in (F(1,3),F(1,7),F(1,19),F(2,5)):
                expect=F(0)
                for mask in product((0,1),repeat=g):
                    selected=(sum(z[0]*b for z,b in zip(ds,mask)),sum(z[1]*b for z,b in zip(ds,mask)))
                    s=sum(mask);expect+=f**s*(1-f)**(g-s)*norm(selected);bernoulli+=1
                assert expect==f*(1-f)*sum(map(norm,ds))+f*f*normsum
    # Large finite clock arrays with several sparse edited groups; directly check
    # positive Poisson superadditive moment lower bound at common sampled origins.
    for n in (151,503,1009):
        for k in (5,11,17):
            x=[F(j,n) for j in range(n)];ed=groups(x,k,k*k,F(1,k));mask=[int(i%17==0) for i in range(len(ed))]
            y=replace(x,ed,mask)
            origins=(np.arange(2*n)+.375)/(2*n)
            theta=2*pi*np.array(y,float)
            chunks=[]
            for a in (.5,1.5):
                r=exp(-a/n);s=2*pi*origins[:,None]+theta[None,:]
                K=(1-r*r)/(n*(1+r*r-2*r*np.cos(s)))
                X=K.sum(1);Xs=[K[:,i:i+k].sum(1) for use,(i,*_) in zip(mask,ed) if use]
                for p in (2.1,3.,4.):
                    assert np.mean(X**p)+1e-9 >= sum(np.mean(u**p) for u in Xs)
                    assert all(np.max(u)>k*a/(a*a+4*pi*pi) for u in Xs)
                    moment+=1
    print(f"PASS: {geo} exact cyclic signed discrepancy, {primitive} exact signed primitive bounds, {radial} finite numerical radial norm controls, {bernoulli} exact Bernoulli mask enumerations, {moment} positive Poisson moment superadditivity controls.")
if __name__=='__main__':main()
