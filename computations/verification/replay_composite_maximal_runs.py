#!/usr/bin/env python3
"""Independent rooted binary run grouping for the composite maximal p-residue."""
from collections import Counter
from itertools import product
from math import comb, factorial, gcd

def verify(q):
    if not q: raise ArithmeticError('rooted run-group residue mismatch')
def runs(w):
    return sum(a==1 and b==0 for a,b in zip(w,w[1:]+w[:1]))

def binary(m):
    D={(0,0):1,(m,0):1}
    for l in range(1,m):
        for r in range(1,min(l,m-l)+1):
            a=m*comb(l-1,r-1)*comb(m-l-1,r-1)
            verify(a%r==0)
            D[l,r]=a//r
    return D

def contribution(p,P,q,m, M, cuts):
    R=Counter({0:-factorial(2*m-1)})
    a=-pow(4*P,-1,q)
    inv2=pow(2,-1,p)
    for k,l,r,s,n in cuts:
        e=k-l
        if not (0<k+l<2*m and e%p):
            continue
        mu=factorial(k+l-1)*factorial(2*m-k-l-1)*n*inv2
        g=gcd(q,e)
        for j in range(g):
            u=(q//g)*j
            R[a*(r-s)*u*u%q]+=mu
    return tuple(R[j]%p for j in range(q))

for m in range(2,9):
    W=list(product((0,1), repeat=m))
    d=Counter((sum(w),runs(w)) for w in W)
    D=binary(m)
    verify(D==d)
    direct=Counter((sum(w),sum(v),runs(w),runs(v)) for w in W for v in W)
    for p,P,q in ((3,3,5),(5,5,3),(7,7,3),(3,9,5),(5,5,7),(11,11,45),(3,27,77)):
        a=contribution(p,P,q,m,d,((*x,n) for x,n in direct.items()))
        b=contribution(p,P,q,m,D,((k,l,r,s,v*w) for (k,r),v in D.items() for (l,s),w in D.items()))
        verify(a==b)
    print(m,len(W),sum(direct.values()),len(D))
