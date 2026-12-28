#!/usr/bin/env python3
"""Exact Gaussian-rational symbol assembly and finite complex-parameter checks.
Not a simulation of the asymptotic native field or a proof of the native gap.
"""
import sys
if not __debug__:
    raise SystemExit('optimized mode refused')
from fractions import Fraction as F
from collections import defaultdict
import itertools as it
import numpy as np
import scipy.linalg as la

Z=(F(0),F(0)); ONE=(F(1),F(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def plus(*ts):
    d=defaultdict(lambda:Z)
    for t in ts:
        for k,v in t.items():d[k]=add(d[k],v)
    return {k:v for k,v in d.items() if v!=Z}
def scale(t,x):return {k:(x*v[0],x*v[1]) for k,v in t.items()}
def prod(a,b):
    d=defaultdict(lambda:Z)
    for (i,j),v in a.items():
        for (k,l),w in b.items():d[i+k,j+l]=add(d[i+k,j+l],mul(v,w))
    return {k:v for k,v in d.items() if v!=Z}
def check(c,msg):
    if not c:raise RuntimeError(msg)

def exact_symbol():
    unit={(0,0):ONE}; cos=lambda k:{(k,0):(F(1,2),F(0)),(-k,0):(F(1,2),F(0))}
    r=prod(plus(unit,scale(cos(7),-1)),plus(unit,cos(1)))
    sin={(1,0):(F(0),-F(1,2)),(-1,0):(F(0),F(1,2))}
    cp={(0,1):(-F(3,10),-F(4,10)),(0,-1):(-F(3,10),F(4,10))}
    half={k:tuple((-1)**abs(k[0])*a for a in v) for k,v in r.items()}
    g=plus(cos(7),scale(r,F(1,10)),scale(prod(r,sin),F(1,100)),scale(prod(half,cp),F(1,100)),{(0,0):(-F(1,10),F(0))})
    check(len(g)==32 and (0,0) not in g,'physical exact support and centering')
    check(all(g[-k,-l]==(v[0],-v[1]) for (k,l),v in g.items()),'real symbol')
    check(all(abs(k)<=9 and abs(l)<=1 for k,l in g),'frequency bounds')
    trans={(3*k-2*l,-4*k+3*l) for k,l in g}
    check(len(trans)==32 and all(i*j!=0 and max(abs(i),abs(j))<=36 for i,j in trans),'transformed no-axis support')
    for n in (73,75,81,123,169,1001):
        check(len({(i%n,j%n) for i,j in trans})==32 and all(i%n and j%n for i,j in trans),'odd composite modular guards')
    var=sum((x*x+y*y for x,y in g.values()),F(0))
    check(var==F(66033,160000) and var/2==F(66033,320000),'physical rate')
    return var/2

# Independently verify complex scalar derivatives of the compressed single-pair cross moment.
def numerical_complex():
    rng=np.random.default_rng(1282026);count=0;worst=0.
    for n in (3,5,7):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=la.qr(X)[0]
        # D has exactly zero diagonal, as the physical generator after bare transport.
        D=(X+X.conj().T)/2;D-=np.diag(np.diag(D));D/=la.norm(D,2)
        gamma=np.vdot(D,D).real/(2*n)
        for z,w in ((1+.1j,-.4+.3j),(.3+1j,.3+.5j),(1,-1),(0,.5j)):
            eps=1e-3
            V=U@la.expm(1j*eps*z*D);W=U@la.expm(1j*eps*w*D)
            ev=la.eigvals(V*W.conj()); lam=ev[np.argmin(abs(ev-1))]
            err=abs((lam-1)/eps**2+gamma*(z-w.conjugate())**2);worst=max(worst,err)
            check(err<.02,'complex coefficient must be algebraic square, not modulus square');count+=1
    # Entire covariance series check, including genuinely nonreal points.
    a=.7;K=0
    for z,w in it.product((0,1+1j,-.2j,.7-.3j),repeat=2):
        term=1+0j;s=term
        for k in range(1,80):term*=2*a*z*w.conjugate()/k;s+=term
        lhs=np.exp(-a*z*z-a*w.conjugate()**2)*s
        rhs=np.exp(-a*(z-w.conjugate())**2)
        check(abs(lhs-rhs)<1e-12*max(1,abs(rhs)),'Gaussian analytic series covariance');K+=1
    return count,K,worst

if __name__=='__main__':
    g=exact_symbol(); c,k,worst=numerical_complex()
    print(f'PASS exact physical variance coefficient={g}; 32 Fourier labels; six odd modular no-axis guards; {c} complex mixed compression tests, {k} Gaussian covariance series cases; max scaled derivative error={worst:.6g}')
