#!/usr/bin/env python3
"""Finite exact character/Beta hook and duration algebra; synthetic flat loop checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial, exp, log
import numpy as np

def require(c, label):
    if not c: raise RuntimeError(label)

def cyc_types(p):
    n=len(p); seen=set(); l=[]
    for i in range(n):
        if i in seen: continue
        j=i; a=0
        while j not in seen:
            seen.add(j); a+=1; j=p[j]
        l.append(a)
    return l

def all_cycle_weight(k,Z):
    result=F(0)
    for tail in permutations(range(1,k)):
        ord=(0,)+tail; p=[None]*k
        for i,j in enumerate(ord): p[j]=ord[(i+1)%k]
        rel=[(j-1)%k for j in p]
        term=F(1)
        for l in cyc_types(rel): term*=Z[l]
        result+=term
    return result

def series(Z,n):
    H=[F(1)]; E=[F(1)]
    for k in range(1,n+1):
        H.append(sum(Z[j]*H[k-j] for j in range(1,k+1))/k)
        E.append(sum((-1)**(j-1)*Z[j]*E[k-j] for j in range(1,k+1))/k)
    return H,E

exact=0
for fixture in range(4):
    Z=[F(0),F(0)]+[F(((-1)**(j+fixture))*(j+fixture),fixture+2) for j in range(2,9)]
    H,E=series(Z,8)
    for k in range(1,9):
        S=all_cycle_weight(k,Z)
        hook=F(0)
        for r in range(k):
            sh=sum((-1)**j * H[k-r+j] * E[r-j] for j in range(r+1))
            hook+=sh/F(comb(k-1,r))
        require(hook*factorial(k-1)==S,('hook',k,fixture))
        # [z^k] integral H(z(1-u)) E(zu) = sum H_j E_{k-j} Beta(k-j+1,j+1)
        beta=sum(H[j]*E[k-j]*F(factorial(j)*factorial(k-j),factorial(k+1)) for j in range(k+1))
        require(beta==S/F(k*factorial(k-1)),('beta',k,fixture)); exact+=1

# Exact restricted-duration multiplicity identity.
dur=0
for N in (101,401,1009):
    for m in range(5*N//4,7*N//4+1,19):
        for k in range(3,min(21,m//5)):
            eps=F(1,10)
            q=(1-eps)*m/k; d=(q.numerator+q.denominator-1)//q.denominator
            s=m-k*d
            if s<0: continue
            prod=F(1)
            for j in range(1,k): prod*=F(s+j,N)
            require(prod==F(factorial(k-1)*comb(s+k-1,k-1),N**(k-1)),('duration',N,m,k))
            require(abs(F(s)-eps*m)<=k,'residual'); dur+=1

# Numerical analytic model test alongside exact real sign monotonicity on small rational grid.
sg=0
for z in (F(1,100),F(1,50),F(1,25),F(1,10)):
    for j in range(101):
        u=F(j,100); A=z*(1-u); b=-z*u
        ff=lambda x:(1+2*x)/(1+x+x*x)
        require(ff(A)>ff(b),'u monotonic'); sg+=1
    require((1-z+z*z)>F(1)-z+z*z/2,'endpoint lower')
# synthetic asymptotic loop profile, evaluate G for finite integer D with numerical quadrature
nodes, weights=np.polynomial.legendre.leggauss(200); us=(nodes+1)/2; weights=weights/2
for z in (.03,.07,.1):
    m=z+log(1-z+z*z)
    g=z+np.log(1-z*us+(z*us)**2)-np.log(1+z*(1-us)+(z*(1-us))**2)
    for D in (100,1000,10000):
        vmax=float(np.max(D*g)); logval=vmax+log(float(np.sum(weights*np.exp(D*g-vmax))))
        require(logval/D<=m+1e-10,'upper rate')
        # exp(logval)-1 positive once D sufficiently large
        if D>=1000: require(logval>0,'positive integral rate')
print('exact class/Beta identities',exact,'exact duration',dur,'real rational derivative',sg,'PASS')
