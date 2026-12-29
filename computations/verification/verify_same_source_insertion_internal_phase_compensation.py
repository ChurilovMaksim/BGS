#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact controls for cyclic source squares and periodic two-mark
transfer splitting; no finite model is used as the physical map."""
from fractions import Fraction as Q
from itertools import product
import random
import json
from functools import lru_cache

Z=(Q(0),Q(0)); I=(Q(1),Q(0))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def scale(a,s):return(a[0]*s,a[1]*s)
def total(seq):
    z=Z
    for a in seq:z=add(z,a)
    return z

def periodic_case(A,d,j,q,seed):
    rng=random.Random(seed)
    states=range(A)
    # Normalized predecessor weights depending on consecutive symbols.
    raw=[[rng.randint(1,10)for _ in states]for _ in states]
    L=[[Q(raw[a][b],sum(raw[c][b]for c in states))for b in states]for a in states]
    f={w:(Q(rng.randint(-5,5),7),Q(rng.randint(-5,5),7))for w in product(states,repeat=q)}
    def perval(u,t):return f[tuple(u[(t+s)%d]for s in range(q))]
    def mass(u):
        p=Q(1)
        for t in range(d):p*=L[u[t]][u[(t+1)%d]]
        return p
    words=list(product(states,repeat=d)); weights={u:mass(u)for u in words}
    # Representative future z_w begins with w, and is continued periodically.
    def representative(w):return tuple(w[t%len(w)] for t in range(max(j,q)+d+2))
    # Prepending predecessor symbols (earliest to latest) with product weights.
    def prepend(z,steps):
        for u in product(states,repeat=steps):
            v=u+z; p=Q(1)
            for i in range(steps):p*=L[v[i]][v[i+1]]
            yield v,p
    tests=0
    for t in range(d):
        ref=total(scale(mul(perval(u,0),conj(perval(u,t))),weights[u]) for u in words)
        terms=[]
        for w in product(states,repeat=j):
            z=representative(w)
            # L^(d-t)[bar G * L^t(1_w G)](z_w)
            for zmid,pmid in prepend(z,d-t):
                b=conj(f[zmid[:q]])
                for zfull,pfront in prepend(zmid,t):
                    if zfull[:j]==w:
                        terms.append(scale(mul(f[zfull[:q]],b),pfront*pmid))
        assert total(terms)==ref
        tests+=1
    # Primitive group identity, with exact complex-valued local f.
    def primitive(u):return all(not (d%k==0 and u==u[:k]*(d//k))for k in range(1,d))
    def canon(u):return min(u[t:]+u[:t]for t in range(d))
    groups={}
    for u in words:
        if primitive(u):groups.setdefault(canon(u),[]).append(u)
    lhs=Z
    for g,us in groups.items():
        assert len(us)==d and all(weights[u]==weights[g]for u in us)
        p=total(perval(u,0)for u in us)
        lhs=add(lhs,scale(mul(p,conj(p)),weights[g]))
    rhs=total(scale(mul(perval(u,0),conj(perval(u,t))),weights[u])for us in groups.values()for u in us for t in range(d))
    assert lhs==rhs and lhs[1]==0 and lhs[0]>=0
    # Removing a source (global eligibility) preserves positive square order.
    retained=[g for g in groups if rng.randrange(2)]
    subset=total(scale(mul(total(perval(u,0)for u in groups[g]),conj(total(perval(u,0)for u in groups[g]))),weights[g])for g in retained)
    assert subset[1]==0 and 0<=subset[0]<=lhs[0]
    return tests,len(groups)

cases=splits=groups=0
for A in [2,3]:
    for d in ([3,4,5,6,7] if A==2 else [3,4,5]):
        for q,j in [(1,1),(2,2),(2,3)]:
            x,y=periodic_case(A,d,j,q,310629+100*d+10*j+A)
            cases+=1;splits+=x;groups+=y
print(json.dumps({'exact_periodic_cases':cases,'two_mark_transfer_split_checks':splits,'primitive_source_square_checks':groups,'source_global_exclusion_checks':cases},sort_keys=True))
