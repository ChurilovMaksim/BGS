#!/usr/bin/env python3
"""Exact independent coefficient algebra; literal high-precision paths vs compressed traces."""
from collections import defaultdict
from functools import lru_cache
import itertools as it
import json
import math
import random

def check(b):
    if not b:
        raise ArithmeticError('multihole shell verification failed')

@lru_cache(None)
def comp(m,n):
    if n==1:
        return ((m,),)
    return tuple((j,)+k for j in range(m+1) for k in comp(m-j,n-1))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def occ(word,n):
    return tuple(word.count(i) for i in range(n))

def hardy(T,k,l):
    return sum(T[add(k,v)] for v in comp(l,len(k)))

def diff_bin(T,k,l):
    out=0
    for a in comp(l,len(k)):
        w=add(k,a)
        out+=math.prod(math.comb(x,y) for x,y in zip(w,a))*T[w]
    return out

def invert(T,n,m):
    F=defaultdict(complex)
    H=defaultdict(complex)
    for u,v in it.product(T,repeat=2):
        h=sum(max(0,a-b) for a,b in zip(u,v))
        F[h]+=T[u]*T[v].conjugate()
    algebraic_terms=0
    for l in range(m+1):
        for k in comp(m-l,n):
            y=abs2(hardy(T,k,l))
            s=sum(x>0 for x in k)
            for b in range(s+1):
                H[l+b]+=(-1)**b*math.comb(s,b)*y
            direct=diff_bin(T,k,l)
            shifted=direct
            for b in range(1,l+1):
                for v in comp(b,n):
                    if any(w>0 and y==0 for w,y in zip(v,k)):
                        continue
                    w=add(k,v)
                    f=math.prod(math.comb(a+b-1,b) for a,b in zip(k,v) if b>0)
                    shifted+=(-1)**b*f*diff_bin(T,w,l-b)
                    algebraic_terms+=1
            check(shifted==hardy(T,k,l))
    check(all(F[j]==H[j] for j in range(m+1)))
    return len(T)**2,algebraic_terms

def abs2(x):
    return x.real*x.real+x.imag*x.imag

rng=random.Random(190320261959)
pairs=trans=0
for n,m in it.product((2,3,4),(2,3,4,5,6)):
    for a in range(5):
        T={v:complex(rng.randrange(-9,10),rng.randrange(-9,10)) for v in comp(m,n)}
        p,t=invert(T,n,m)
        pairs+=p;trans+=t

def native(n):
    import mpmath as mp
    def r(q):
        return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
    A=mp.matrix(n)
    for x in range(n):
        q=mp.mpf(x)/n
        y=(x+1)%n
        t=mp.mpf((x+pow(2,-1,n))%n)/n
        A[x,x]=mp.cos(14*mp.pi*q)+r(q)/10+r(q)*mp.sin(2*mp.pi*q)/100-mp.mpf(1)/10
        A[x,y]=r(t)*mp.mpc(-3,-4)/1000
        A[y,x]=A[x,y].conjugate()
    M=mp.matrix(n)
    for x,y in it.product(range(n),repeat=2):
        f=(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n
        M[x,y]=mp.exp(2j*mp.pi*f/n)/mp.sqrt(n)
    return mp.expm(1j*n*mp.mpf(10)**(-80)*A)*M

import mpmath as mp
mp.mp.dps=125
native_path_count=native_coarse_count=0
max_err=mp.mpf(0)
for n,m in ((3,3),(3,4),(3,5),(5,3),(5,4),(5,5)):
    U=native(n)
    T={v:mp.mpc(0) for v in comp(m,n)}
    for x in it.product(range(n),repeat=m):
        T[occ(x,n)]+=mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m))
        native_path_count+=1
    for h in range(1,min(m-1,4)+1):
        M=m-h
        powers={r:U**r for r in range(1,h+2)}
        coarse=defaultdict(mp.mpc)
        for a in comp(h,M):
            for x in it.product(range(n),repeat=M):
                coarse[occ(x,n)]+=mp.fprod(powers[r+1][x[(j+1)%M],x[j]] for j,r in enumerate(a))
                native_coarse_count+=1
        for k in comp(M,n):
            val=(mp.mpf(m)/M)*coarse[k]
            err=abs(val-diff_bin(T,k,h))
            check(err<mp.mpf(10)**(-119))
            max_err=max(err,max_err)

print(json.dumps(dict(exact_ordered_occupation_pairs=pairs,exact_lowering_terms=trans,
    exact_fixture_polynomials=75,literal_original_paths=native_path_count,
    literal_marked_coarse_paths=native_coarse_count,native_working_digits=125,
    native_max_abs_residual_upper='1e-119',
    scope='Exact polynomial identities and finite literal marked paths, not an asymptotic shell certificate.'),indent=2))
