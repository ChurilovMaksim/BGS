#!/usr/bin/env python3
"""Exact finite Walsh/exchange controls, including mixed dependency and adverse global factor."""
from fractions import Fraction as F
from itertools import product, combinations
from functools import reduce
from operator import mul
from random import Random
import json

def req(q,label):
    if not q: raise RuntimeError(label)
def prod(xs): return reduce(mul,xs,1)
def sign(x): return prod(x)
def flip(x,i): return x[:i]+(-x[i],)+x[i+1:]
rng=Random(6012027); exact=covered=disjoint=adverse=0
for r in range(1,8):
    states=list(product((-1,1), repeat=r))
    for rep in range(5):
        d=min(r,1+rep%3);m=min(9,2*r)
        S=[tuple(sorted(rng.sample(range(r),rng.randint(1,d)))) for _ in range(m)]
        vals=[{w:F(rng.randint(-3,3),19) for w in product((-1,1),repeat=len(s))} for s in S]
        def f(i,w):return vals[i][tuple(w[j] for j in S[i])]
        W={w:prod(1+f(i,w) for i in range(m)) for w in states}
        lhs=sum(sign(w)*W[w] for w in states)
        diff=W.copy()
        for i in range(r): diff={w:diff[w]-diff[flip(w,i)] for w in states}
        req(lhs==sum(sign(w)*diff[w] for w in states)/2**r,'mixed diff identity');exact+=1
        total=F()
        bound=F()
        for sel in range(1<<m):
            ids=[j for j in range(m) if sel>>j&1]
            U=set().union(*(set(S[i]) for i in ids))
            a=sum(sign(w)*prod(f(i,w) for i in ids) for w in states)
            if len(U)<r:
                req(a==0,'uncovered term');covered+=1
            else:
                total+=a;bound+=F(3,19)**len(ids)
        req(total==lhs,'cover expansion')
        req(abs(lhs)/sum(abs(x) for x in W.values())<= bound/(1-F(3,19))**m,'cover bound')
    # Exact disjoint local factors and adverse nonlocal perturbation
    for _ in range(4):
        local=[{i:F(rng.randint(1,11),7) for i in (-1,1)} for _ in range(r)]
        lhs=sum(sign(w)*prod(local[j][w[j]] for j in range(r)) for w in states)
        rhs=prod(x[1]-x[-1] for x in local)
        req(lhs==rhs,'disjoint factored')
        disjoint+=1
    eps=F(1,101); W={w:1+eps*sign(w) for w in states}
    req(sum(sign(w)*W[w] for w in states)/2**r==eps,'nonlocal adverse');adverse+=1
print(json.dumps({'status':'PASS','mixed_diff_identity':exact,'uncovered_zero':covered,'disjoint_factored':disjoint,'nonlocal_adverse':adverse},sort_keys=True))
