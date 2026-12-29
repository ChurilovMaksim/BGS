#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite exact tail polynomial, marker compatibility, and union coefficient checks."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb,factorial
import json
import random

rng=random.Random(20261230)

def prod(xs):
    z=Q(1)
    for x in xs:z*=x
    return z

def tail(L,k):return sum((-1)**(j-k)*comb(j-1,k-1)*comb(L,j) for j in range(k,L+1))

tail_checks=0
for L in range(31):
    for k in range(1,32):
        assert tail(L,k)==int(L>=k)
        tail_checks+=1

# Every marker start has its following r-1 labels nonmarker. Occurrences of
# different words are unique per start and cannot overlap, including wrap.
marker_checks=0
for m in range(1,9):
    for labels in product(range(3),repeat=m):
        for r in range(1,m+1):
            hits=[]
            for i in range(m):
                p=tuple(labels[(i+j)%m] for j in range(r))
                if p[0]==1 and 1 not in p[1:] and 0 not in p:
                    hits.append((i,p))
            dates=[(i+j)%m for i,p in hits for j in range(r)]
            assert len(dates)==len(set(dates))
            counts={p:sum(q==p for i,q in hits) for i,p in hits}
            for k in (1,2,3):
                lhs=any(L>=k for L in counts.values())
                rhs=1-prod(1-tail(L,k) for L in counts.values())
                assert lhs==rhs
                marker_checks+=1

# Exact rational finite probability by direct enumeration vs expanded union
# over occurrence subsets. Includes one negative formal cutoff probability.
def direct(probs,P,k):
    m=len(probs);r=len(P[0]); total=Q(0)
    for y in product(range(len(probs[0])),repeat=m):
        if any(sum(tuple(y[(i+j)%m] for j in range(r))==p for i in range(m))>=k for p in P):
            total+=prod(probs[i][v] for i,v in enumerate(y))
    return total

def poly(probs,P,k):
    m=len(probs);r=len(P[0]); total=Q(0)
    for ntyp in range(1,len(P)+1):
        for types in combinations(P,ntyp):
            def rec(idx,used,coef):
                if idx==len(types):return coef
                p=types[idx]; val=Q(0)
                for j in range(k,m//r+1):
                    for starts in combinations(range(m),j):
                        dates=[(i+l)%m for i in starts for l in range(r)]
                        if len(dates)!=len(set(dates)) or used.intersection(dates):continue
                        w=prod(probs[(i+l)%m][p[l]] for i in starts for l in range(r))
                        val+=rec(idx+1,used.union(dates),coef*(-1)**(j-k)*comb(j-1,k-1)*w)
                return val
            total+=(-1)**(ntyp+1)*rec(0,set(),Q(1))
    return total

prob_checks=0
for m in (3,4,5,6,7):
    for r in (1,2,3):
        if r>m:continue
        P=[(1,)+w for w in product((2,3),repeat=r-1)]
        if len(P)>2:P=P[:2]
        for _ in range(2):
            p=[]
            for i in range(m):
                vals=[Q(rng.randint(0,5),20) for _ in range(3)]
                if i==0:vals[0]-=Q(1,20)
                p.append([1-sum(vals)]+vals)
            for k in (1,2):
                assert direct(p,P,k)==poly(p,P,k)
                prob_checks+=1

# Coefficient majorant (7) term-by-term and entropy arithmetic margin.
majorant_checks=0
for k in range(1,9):
    for j in range(k,31):
        assert Q(comb(j-1,k-1),factorial(j))<=Q(1,factorial(k-1)*factorial(j-k))
        majorant_checks+=1
assert 4*Q(32,100)>1
print(json.dumps({'binomial_tail_checks':tail_checks,'cyclic_marker_word_checks':marker_checks,
 'exact_rational_union_expansion_checks':prob_checks,'coefficient_majorant_checks':majorant_checks,
 'scope':'finite categorical algebra and margins only'},sort_keys=True,indent=2))
