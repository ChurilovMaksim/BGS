#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite marker alignment union, tiling HS, and conditional tensor tests."""
from fractions import Fraction as Q
from itertools import product,combinations
import json
import random
import numpy as np
rng=random.Random(20261230)

def prod(xs):
    p=Q(1)
    for x in xs:p*=x
    return p

def dictionary(u,r):
    m=len(u);return {p for j in range(m) if (p:=tuple(u[(j+i)%m] for i in range(r)))[0]==1 and 1 not in p[1:]}

def occurrence_sets(u,r):
    m=len(u);return [(j,tuple(u[(j+i)%m] for i in range(r))) for j in range(m) if u[j]==1 and all(u[(j+i)%m]!=1 for i in range(1,r))]

word_checks=0
for m in range(2,10):
    for u in product((1,2),repeat=m):
        for r in range(1,m//2+1):
            hits=occurrence_sets(u,r);dates=[(j+i)%m for j,p in hits for i in range(r)]
            assert len(dates)==len(set(dates))
            if len(dates)==m:assert len(hits)>=2
            assert dictionary(u,r)==set(p for _,p in hits)
            word_checks+=1

# Exact factored unconditional vs conditional event polynomial with formal
# cutoff entries (including negative probabilities); full language r=2.
pair_checks=0
for m,n in ((2,2),(3,4),(4,5),(5,5)):
    r=2 if m>=4 else 1
    for _ in range(5):
        probs=[]
        for L in (m,n):
            pp=[]
            for i in range(L):
                x=Q(rng.randint(-1,7),6);pp.append((x,1-x))
            probs.append(pp)
        words=[list(product((1,2),repeat=L)) for L in (m,n)]
        weights=[[prod(probs[k][i][u[i]-1] for i in range(len(u))) for u in words[k]] for k in (0,1)]
        D=[[dictionary(u,r) for u in ws] for ws in words]
        direct=sum(weights[0][i]*weights[1][j] for i,a in enumerate(D[0]) for j,b in enumerate(D[1]) if a&b)
        cond=sum(weights[0][i]*sum(weights[1][j] for j,b in enumerate(D[1]) if a&b) for i,a in enumerate(D[0]))
        P=set.union(*D[0],*D[1]);types=sorted(P)
        fac=Q(0)
        for k in range(1,len(types)+1):
            for I in combinations(types,k):
                A=set(I)
                fa=sum(w for w,x in zip(weights[0],D[0]) if A<=x);fb=sum(w for w,x in zip(weights[1],D[1]) if A<=x)
                fac+=(-1)**(k+1)*fa*fb
        assert direct==cond==fac
        pair_checks+=1

# Tiling with >=2 HS factors preserves every pattern norm.
r=np.random.default_rng(20261230);hs_checks=0
for n in (3,6,9):
    for k in range(2,8):
        X=[r.normal(size=(n,n))+1j*r.normal(size=(n,n)) for _ in range(k)]
        p=np.eye(n,dtype=complex)
        for x in X:p=x@p
        assert abs(np.trace(p))<=np.prod([np.linalg.norm(x,'fro') for x in X])+1e-8
        hs_checks+=1

print(json.dumps({'cyclic_nonoverlap_and_tiling_checks':word_checks,'rational_conditional_union_checks':pair_checks,
 'two_hs_tiling_trace_checks':hs_checks,'scope':'finite union, conditional, and trace ideal arithmetic only'},sort_keys=True, indent=2))
