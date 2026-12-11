#!/usr/bin/env python3
"""Finite Gram and adjacent-generator checks for the polynomial Lie estimate."""
from fractions import Fraction as Q
import json
import numpy as np

def ck(p,why):
    if not p: raise ArithmeticError(why)
def evaluate(n):
    j=np.arange(n); theta=np.pi*(n+1)/(2*n)
    d=-2*np.sin(np.pi/n)*np.sin(theta+2*np.pi*(j+.5)/n)
    delta=d[:,None]-d[None,:]
    np.fill_diagonal(delta,1)
    mn=float(np.min(np.abs(delta)))
    ck(mn>=16/n**3*(1-1e-8),'analytic gap lower bound')
    L=n**4; mesh=L*delta
    K=np.expm1(1j*mesh)/(1j*mesh)
    np.fill_diagonal(K,1)
    eig=float(np.linalg.eigvalsh(K)[0]); ck(eig>=7/8-1e-9,'Gram coercivity')
    midpoint=0
    for a in range(n):
        for b in range(a+1,n):
            # For gamma=(a+b+1.5)/n, distance from Z is at least 1/(2n).
            v=Q(2*a+2*b+3,2*n)%1
            ck(min(v,1-v)>=Q(1,2*n),'exact midpoint parity')
            midpoint+=1
    return dict(N=n,minimum_observed_spacing=mn,minimum_gram_eigenvalue=eig,
                exact_midpoint_pairs=midpoint)

def flow(n):
    rng=np.random.default_rng(864)
    h=np.diag(np.cos(np.pi*(n+1)/(2*n)+2*np.pi*np.arange(n)/n))
    s=np.roll(np.eye(n),1,axis=0).astype(complex)
    g=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));g/=np.linalg.norm(g)
    a=h@g-g@h; b=s@g-g@s; gnorm=np.linalg.norm(g)
    worst=0.
    for t in (0,.1,1,3,7,19):
        u=np.diag(np.exp(1j*t*np.diag(h)));w=u@s@u.conj().T
        x=np.linalg.norm(w@g-g@w)
        bd=np.linalg.norm(b)+2*t*np.linalg.norm(a)
        ck(x<=bd+1e-12,'adjoint-flow commutator control')
        worst=max(worst,x/(bd+1e-20))
    return dict(N=n,control_vectors=6,worst_ratio=worst,normalized_vector=gnorm)

if __name__=='__main__':
    print(json.dumps(dict(scope='exact midpoint parity and independent finite binary64 Gram/adjoint checks; no asymptotic inference',
          gram=[evaluate(n) for n in (3,5,7,9,13,31,63,127,253)],flow=[flow(n) for n in (3,5,9)]),indent=2))
