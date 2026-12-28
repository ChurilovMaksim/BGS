#!/usr/bin/env python3
"""Finite exact guards for sparse spectral surgery, not an asymptotic verification."""
from fractions import Fraction as F
from math import isqrt, log
from itertools import product
import sys

def require(pred,what):
    if not pred: raise ValueError(what)

def mul(z,w):
    x,y=z; a,b=w; return (x*a-y*b,x*b+y*a)
def conj(z): return (z[0],-z[1])
def norm2(z): return z[0]**2+z[1]**2
def chord2(z,w): return (z[0]-w[0])**2+(z[1]-w[1])**2
def cay(v): return ((1-v*v)/(1+v*v),2*v/(1+v*v))
ONE=(F(1),F(0))
def cprod(xs):
    v=ONE
    for z in xs: v=mul(v,z)
    return v
def prod(xs):
    v=F(1)
    for x in xs: v*=x
    return v
def rootq(x):
    n,d=isqrt(x.numerator),isqrt(x.denominator)
    require(n*n==x.numerator and d*d==x.denominator,'irrational calibration guard');return F(n,d)
def sqcirc(t): z=cay(t);return mul(z,z)
def invsq(roots):
    require(len(set(roots))==len(roots),'non-simple spectrum');
    ds=[prod(chord2(z,w) for j,w in enumerate(roots) if i!=j) for i,z in enumerate(roots)]
    q=[1/d for d in ds];s=sum(q);return [x/s for x in q]
def make(centers,others,rs,eps):
    require(len(rs)==len(centers)>0 and all(r>0 for r in rs) and eps>0,'positive pair data required')
    require(len(set(centers+others))==len(centers+others),'overlapping centers/other nodes')
    pts=[]
    for i,c in enumerate(centers):
        d=prod(rootq(chord2(c,z)) for z in others)*prod(chord2(c,b) for j,b in enumerate(centers) if i!=j)
        u=eps/(rs[i]*d);k=cay(u); pts += [mul(c,k),mul(c,conj(k))]
    return pts+others
def trace(roots,m):
    def pp(z,m):
        if m<0:return conj(pp(z,-m))
        w=ONE
        while m:
            if m&1:w=mul(w,z)
            z=mul(z,z);m//=2
        return w
    v=[pp(z,m) for z in roots];return (sum(z[0] for z in v),sum(z[1] for z in v))
def run():
    asym=det=tv=norm=tail=0
    for j in range(1,7):
        ts=[F(-17+j,31),F(2+j,15),F(11+j,12)]; centers=list(map(sqcirc,ts)); others=list(map(sqcirc,[F(-4,3),F(0),F(7,11)])); rs=[1,F(j+1),F(2*j+1,3)]
        target=[t for r in rs for t in (r*r/(2*sum(x*x for x in rs)),)*2]+[0]*len(others)
        initial=make(centers,others,rs,F(1,10**3)); pp=cprod(initial)
        for exponent in [6,9,12]:
            v=make(centers,others,rs,F(1,10**exponent));require(all(norm2(z)==1 for z in v),'off-circle');norm+=len(v)
            require(cprod(v)==pp,'determinant changed'); det+=1
            w=invsq(v);err=sum(abs(x-y) for x,y in zip(w,target));require(err<F(1,10**(exponent-3)),'nonconvergent doublet approximation');asym+=1
            require(sum(w[6:])<F(1,10**(exponent-1)),'unselected tail too large');tail+=1
            if exponent==6:
                for m in range(-10,11):
                    a,b=trace(initial,m),trace(v,m); diff=(a[0]-b[0],a[1]-b[1]);D=2*len(centers)
                    require(norm2(diff)<=4*D*D,'trace rank inequality');
                    # exact squared form of | |a|^2-|b|^2 | <= 2|a||d|+|d|^2
                    l=max(0,abs(norm2(b)-norm2(a))-norm2(diff));require(l*l<=4*norm2(a)*norm2(diff),'energy TV bound');tv+=1
    bad=0
    for args in [([ONE],[ONE],[1],F(1,3)),([ONE],[],[0],F(1,3)),([ONE],[],[-3],F(1,3)),([ONE],[],[1],0)]:
        try:make(*args)
        except ValueError:bad+=1
        else:raise ValueError('bad input accepted')
    try:invsq([ONE,ONE]);raise RuntimeError('collision accepted')
    except ValueError:bad+=1
    # Scales checked in log-domain; algebraic margins on one finite stage, not proof in a->1 limit.
    for j in [7,11,30,200]:
        m=[1-1/j-j**-5,1/j,j**-5]; lk=[log(2*j),log(2)+j*j, log(2)+j**4]; H=[a*(l-log(a)) for a,l in zip(m,lk)];require(H[1]>max(H[0],H[2]),'critical mass not group B'); require(m[0]>sum(m[1:]),'thermal mass not group A')
        for a in [0.2,0.5,0.75,0.95]:
            logs=[(1-a)*l+a*log(x) for x,l in zip(m,lk)];require(logs[2]>max(logs[:2]),'subcritical power not group C')
    print(f'PASS {norm} exact rational unit-circle checks; {det} exact determinants; {asym} planted mass controls; {tail} residual controls; {tv} exact signed-clock trace and band-energy kernels; {bad} negative guards; 24 finite scale-dominance pairs. No native asymptotic inferred.')
if __name__=='__main__':run()
