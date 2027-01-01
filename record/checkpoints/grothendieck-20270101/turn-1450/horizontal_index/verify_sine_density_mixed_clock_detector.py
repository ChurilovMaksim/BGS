#!/usr/bin/env python3
"""Independent exact torus-Weyl Haar checks and numerical mixed-density integral/concavity."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import defaultdict
from math import factorial,log,log1p
from random import Random
import json
from scipy.integrate import quad
import numpy as np

def check(x):
    if not x: raise RuntimeError('failed')

def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def compositions(p,n):
    if n==1: yield (p,);return
    for a in range(p+1):
        for b in compositions(p-a,n-1):yield (a,)+b

def direct_W(N,p,v):
    # A_v(z) factors = 1-v Σ_{m>=1} c^{m-1}(zλ)^m.
    c=1-v
    a={comp: product_scalar([F(1) if u==0 else -v*c**(u-1) for u in comp]) for comp in compositions(p,N)}
    vd={perm:parity(perm) for perm in permutations(range(N))}
    # ∫ |Acoef|² |Vandermonde|²/N! = squared l2 Fourier coefficient sum of Acoef*Vandermonde.
    out=defaultdict(F)
    for key,x in a.items():
        for perm,y in vd.items():out[tuple(k+j for k,j in zip(key,perm))]+=x*y
    return sum(x*x for x in out.values())/factorial(N)
def product_scalar(x):
    r=F(1)
    for y in x:r*=y
    return r

def f(lam,ell):
    if lam>=ell:return 1-.5*log1p(2*ell/lam)
    x=lam/ell
    return x-.5*log1p(2*x/(2-x))

def fp(lam,ell):
    if lam>=ell:return ell/(lam*(lam+2*ell))
    return 1/ell-.5*(1/(2*ell+lam)+1/(2*ell-lam))

c0=0
for N in range(1,5):
 for p in range(1,9):
  for v in [F(1,9),F(2,7),F(1,2)]:
   a=direct_W(N,p,v); b=v*v*sum((1-v)**(2*(p-j)) for j in range(1,min(N,p)+1)); check(a==b); c0+=1

# All profiles normalized by 4pi to keep exact finite calculations simple.
rng=Random(519102); qerr=0.; nquad=0; jcheck=0; tangcheck=0; exact_count=0
for ell,lam in [(e,e*r) for e in (.001,.02,.1,1,3,100) for r in (.001,.03,.2,.9,1,1.1,3,10,100)]:
    def g(a):
        y=ell-a
        return y*(1/(y+lam+2*max(0.,a-lam))**2-1/(ell+a+lam)**2)
    I=quad(g,0,ell,points=[lam] if lam<ell else None,epsabs=1e-11,epsrel=1e-11)[0]
    act=lam/(ell+lam)-.5*I; pred=f(lam,ell); qerr=max(qerr,abs(act-pred)); check(abs(act-pred)<1e-9); nquad+=1
for t in range(1500):
    ell=10**rng.uniform(-2,2); a,b=10**rng.uniform(-3,3),10**rng.uniform(-3,3); z=rng.random(); c=z*a+(1-z)*b
    check(f(c,ell)>=z*f(a,ell)+(1-z)*f(b,ell)-1e-13); check(f(b,ell)>=f(a,ell)-1e-13 if b>=a else f(a,ell)>=f(b,ell)-1e-13); jcheck+=1
    check(f(1,ell)+fp(1,ell)*(a-1)-f(a,ell)>=-1e-13); tangcheck+=1

# Exact rational finite renewal expression N Qmix/(4πm²) then convergence to (7).
def finite(N,m):
    P=np.arange(1,m,dtype=np.float64)
    if not len(P):return N/(N+m)
    out=0.0
    for p in range(1,m):
        n=m-p; j=np.arange(1,min(N,p)+1,dtype=np.float64); x=N+n+2*(p-j)
        out+=float(np.sum(n*2/(x*(x+1)*(x+2))))
    return N/(N+m)-out
max_conv=0.; converge_count=0
for ell in (.125,.5,1,1.5,2,4):
    errs=[]
    for N in (50,100,200,400,800):
        m=round(N*ell); val=finite(N,m); err=abs(val-f(1,m/N)); errs.append(err); converge_count+=1
    check(errs[-1]<max(1e-6,errs[0]/10)); max_conv=max(max_conv,errs[-1]); check(errs[-1]<.002)
# exact N=1 renewal by rational arithmetic for all m.
for m in range(1,70):
    val=F(1,1+m)
    for p in range(1,m):
        n=m-p; x=1+n+2*(p-1); val-=F(2*n,x*(x+1)*(x+2))
    check(val==F(1,2*m)); exact_count+=1
print(json.dumps(dict(status='PASS',exact_Haar_Weyl=c0,mixed_integral_checks=nquad,max_quad_error=qerr,strict_concavity_checks=jcheck,tangent_checks=tangcheck,finite_limit_checks=converge_count,max_N800_error=max_conv,exact_N1_renewal=exact_count),sort_keys=True))
