#!/usr/bin/env python3
"""Finite synthetic checks for coefficient-only prime orbit Frobenius.
No claim to calculate literal giant compatible return polynomials.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from itertools import product
import random


def clean(a, p):
    return {k:v%p for k,v in a.items() if v%p}

def add(a,b,p):
    c=defaultdict(int,a)
    for k,v in b.items(): c[k]+=v
    return clean(c,p)

def mul(a,b,p):
    c=defaultdict(int)
    for (a0,a1),u in a.items():
        for (b0,b1),v in b.items(): c[(a0+b0,a1+b1)]+=u*v
    return clean(c,p)

def sc(a,c,p): return clean({k:v*c for k,v in a.items()},p)

def term(c): return {} if c==0 else {(0,0):c}

def eye(): return [[term(1),{}],[{},term(1)]]

def mm(A,B,p):
    return [[add(mul(A[i][0],B[0][j],p),mul(A[i][1],B[1][j],p),p) for j in range(2)] for i in range(2)]

def mp(A,n,p):
    R=eye()
    while n:
        if n&1: R=mm(R,A,p)
        n//=2
        if n: A=mm(A,A,p)
    return R

def tr(A,p): return add(A[0][0],A[1][1],p)

def unitary_like(rng,p):
    # Elementary noncommuting unimodular matrices and exact inverses.
    f={(1,0):rng.randrange(1,p),(0,-1):rng.randrange(1,p)}
    g={(-1,0):rng.randrange(1,p),(0,1):rng.randrange(1,p)}
    L=[[term(1),f],[{},term(1)]]
    R=[[term(1),{}],[g,term(1)]]
    Li=[[term(1),sc(f,-1,p)],[{},term(1)]]
    Ri=[[term(1),{}],[sc(g,-1,p),term(1)]]
    U,Ui=mm(L,R,p),mm(Ri,Li,p)
    assert mm(U,Ui,p)==eye()
    return U,Ui

def intensity(U,Ui,m,p):
    return mul(tr(mp(U,m,p),p),tr(mp(Ui,m,p),p),p)

def frob(a,p):
    return clean({(p*i,p*j):v**p for (i,j),v in a.items()},p)

def root_frob(a,p):
    assert all(i%p==j%p==0 for i,j in a)
    # F_p coefficients fixed by scalar Frobenius, labels remain integers.
    return {(i//p,j//p):v for (i,j),v in a.items()}


def main():
    rng=random.Random(57381)
    for p in (7,11,13):
        fixed=[unitary_like(rng,p) for _ in range(4)]
        primitive=[unitary_like(rng,p) for _ in range(p)]
        for m in (1,2):
            target=[intensity(U,Ui,m,p) for U,Ui in fixed]
            # Check trace Frobenius on truly noncommuting factors, not scalar only.
            for U,Ui in fixed:
                assert tr(mp(U,p*m,p),p)==frob(tr(mp(U,m,p),p),p)
                assert tr(mp(Ui,p*m,p),p)==frob(tr(mp(Ui,m,p),p),p)
            # A primitive p-orbit, whose starting point changes cyclic product.
            prim_vals=[]
            for shift in range(p):
                order=primitive[shift:]+primitive[:shift]
                P,Pi=eye(),eye()
                for U,Ui in order:
                    P=mm(P,U,p); Pi=mm(Ui,Pi,p)
                prim_vals.append(intensity(P,Pi,m,p))
            assert all(x==prim_vals[0] for x in prim_vals)
            # Distinct signs on each fixed label; one arbitrary sign on an orbit.
            hs=list(product((0,1),repeat=2))
            extracted=[]
            for ell in hs:
                s={}
                for y,(U,Ui) in zip(hs,fixed):
                    sign=(-1)**sum(a*b for a,b in zip(ell,y))
                    s=add(s,sc(intensity(U,Ui,p*m,p),sign,p),p)
                for j in range(p): s=add(s,sc(prim_vals[j],-1,p),p)
                r=root_frob(s,p)
                wanted={}
                for y,t in zip(hs,target):
                    wanted=add(wanted,sc(t,(-1)**sum(a*b for a,b in zip(ell,y)),p),p)
                assert r==wanted
                extracted.append(r)
            for y,t in zip(hs,target):
                u={}
                for ell,x in zip(hs,extracted):
                    u=add(u,sc(x,(-1)**sum(a*b for a,b in zip(ell,y)),p),p)
                assert sc(u,pow(4,-1,p),p)==t
            print(f'PASS p={p} target m={m}: primitive cyclic product, trace Frobenius, nonreduced labels, Walsh')

if __name__=='__main__': main()
