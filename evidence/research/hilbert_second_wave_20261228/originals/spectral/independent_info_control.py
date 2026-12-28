"""Independent finite counterexample checks for information_rigidity.md.
The DPP below is a finite rational L-ensemble, NOT a numerical sine sample.
"""
from fractions import Fraction as R
from itertools import product
from math import log, pi
import numpy as np


def det(a):
    a=[[R(v) for v in row] for row in a]
    r=R(1); n=len(a)
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None: return R(0)
        if k!=i: a[i],a[k]=a[k],a[i]; r=-r
        c=a[i][i];r*=c
        for k in range(i+1,n):
            x=a[k][i]/c
            for j in range(i,n):
                a[k][j]-=x*a[i][j]
    return r


def finite_dpp():
    n=6
    L=[[R(2) if i==j else R(1,2) if (i-j)%n in [1,n-1] else R(0)
        for j in range(n)] for i in range(n)]
    Z=det([[v+(i==j) for j,v in enumerate(row)] for i,row in enumerate(L)])
    Q={}
    for s in product([0,1],repeat=n):
        ix=[i for i in range(n) if s[i]]
        Q[s]=det([[L[i][j] for j in ix] for i in ix])/Z
    assert sum(Q.values())==1 and min(Q.values())>0
    q=sum(p for s,p in Q.items() if not (s[0] or s[1]))
    for y in [R(1,3), R(2), R(5,2)]:
        lhs=sum(p*y**sum(not (s[2*i] or s[2*i+1]) for i in range(3)) for s,p in Q.items())
        rhs=(1-q+q*y)**3
        assert lhs<=rhs, (lhs,rhs)
    for y in [R(7,6), R(3)]:
        vals={s:tuple(s[2*i]+s[2*i+1] for i in range(3)) for s in Q}
        lhs=sum(p*y**sum(c*c for c in vals[s]) for s,p in Q.items())
        rhs=sum(p*y**(vals[s][0]**2) for s,p in Q.items())**3
        assert lhs<=rhs
    # Deliberately strongly dependent P; a naive independent-product identity fails.
    z,o=(0,)*n,(1,)*n
    p=R(2,5)
    D=float(p)*log(float(p/Q[z]))+float(1-p)*log(float((1-p)/Q[o]))
    bern=float(p)*log(float(p/q))+float(1-p)*log(float((1-p)/(1-q)))
    assert D>=3*bern


def canonical():
    N=11
    x=np.array([0.,0.,.77,1.32,2.77,4.1,4.62,6.99,8.314,8.9,10.988])
    m=np.arange(1,2*N+1)
    w=16*np.maximum(0,1-4*abs(m/N-1.5))**2
    tr=np.exp(2j*pi*np.outer(m,x)/N).sum(axis=1)
    direct=(w*abs(tr/N)**2).sum()
    def f(u):
        nonzero=abs(u)>1e-8
        out=np.zeros_like(u)+8/3
        v=u[nonzero]
        out[nonzero]=64/pi**2*np.cos(3*pi*v)*(1-np.sinc(v/2))/(v*v)
        return out
    shifts=4000
    ell=np.arange(-shifts,shifts+1)
    differential=x[:,None]-x[None,:]
    positive_anchor=f(differential[:,:,None]+N*ell).sum()/N
    tol=256/(pi*pi*N*(shifts-1))+1e-9
    assert abs(direct-positive_anchor)<=tol
    return direct,positive_anchor,tol


if __name__=="__main__":
    finite_dpp()
    print("Exact rational six-site DPP: positive and negative tilts, three void copies,"
          " count-square tilts, and KL lower bound passed.")
    print("N=11 duplicate-label anchor/Fourier canonical normalization:",canonical())
