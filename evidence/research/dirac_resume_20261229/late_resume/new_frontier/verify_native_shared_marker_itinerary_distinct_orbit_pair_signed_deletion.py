#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite exact shared-pattern tensor, split-union, and positive escape fixtures."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb
import json
import random

rng=random.Random(20261230)

def prod(xs):
    z=Q(1)
    for x in xs:z*=x
    return z

def tail(L,k):return sum((-1)**(j-k)*comb(j-1,k-1)*comb(L,j) for j in range(k,L+1))

def distribution(probs,P):
    m=len(probs);r=len(P[0]); out={}
    for y in product(range(len(probs[0])),repeat=m):
        c=tuple(sum(tuple(y[(i+j)%m] for j in range(r))==p for i in range(m)) for p in P)
        out[c]=out.get(c,Q(0))+prod(probs[i][v] for i,v in enumerate(y))
    return out

def side_poly(d,ids,ks):
    return sum(weight*prod(tail(c[i],k) for i,k in zip(ids,ks)) for c,weight in d.items())

def exact_pair(d1,d2,k1,k2):
    return sum(w1*w2 for c1,w1 in d1.items() for c2,w2 in d2.items()
               if any(a>=k1 and b>=k2 for a,b in zip(c1,c2)))

def factored_pair(d1,d2,p,k1,k2):
    return sum((-1)**(j+1)*side_poly(d1,I,[k1]*j)*side_poly(d2,I,[k2]*j)
               for j in range(1,p+1) for I in combinations(range(p),j))

def exact_total(d1,d2,k):
    return sum(w1*w2 for c1,w1 in d1.items() for c2,w2 in d2.items()
               if any(a>=1 and b>=1 and a+b>=k for a,b in zip(c1,c2)))

def factored_total(d1,d2,p,k):
    total=Q(0)
    splits=[]
    for j in range(1,k):
        for A in combinations(range(1,k),j):
            splits.append((max(A),k-min(A),(-1)**(j+1)))
    for j in range(1,p+1):
        for I in combinations(range(p),j):
            for opts in product(splits,repeat=j):
                k1s=[a for a,b,s in opts];k2s=[b for a,b,s in opts]
                total+=(-1)**(j+1)*prod(s for a,b,s in opts)*side_poly(d1,I,k1s)*side_poly(d2,I,k2s)
    return total

pair_checks=0; split_checks=0
for m,n in ((2,3),(3,3),(3,4),(4,5),(5,5),(5,6)):
    for r in (1,2):
        P=[(1,)+w for w in product((2,3),repeat=r-1)]
        for _ in range(2):
            ds=[]
            for dim in (m,n):
                ps=[]
                for i in range(dim):
                    vals=[Q(rng.randint(0,4),16) for _ in range(3)]
                    if i==0:vals[0]-=Q(1,16) # formal cutoff can be negative
                    ps.append([1-sum(vals)]+vals)
                ds.append(distribution(ps,P))
            d1,d2=ds
            for k1,k2 in ((1,1),(1,2),(2,1),(2,2)):
                assert exact_pair(d1,d2,k1,k2)==factored_pair(d1,d2,len(P),k1,k2)
                pair_checks+=1
            for k in (2,3,4):
                assert exact_total(d1,d2,k)==factored_total(d1,d2,len(P),k)
                split_checks+=1

# Same-geometry AM-GM with a per-root multiplicity bound. Arbitrary
# signed amplitudes (use their positive absolute rational values here).
agm_checks=0
for _ in range(200):
    m=rng.randint(1,10);n=rng.randint(1,10);p=rng.randint(1,min(m,n))
    a=[Q(rng.randint(0,9),9) for _ in range(p)];b=[Q(rng.randint(0,9),9) for _ in range(p)]
    H1=[rng.randint(0,1) for _ in range(p)];H2=[rng.randint(0,1) for _ in range(p)]
    lhs=sum(a[i]*b[j]*min(H1[i],H2[j])*Q(rng.randint(0,4),4) for i in range(p) for j in range(p))
    rhs=Q(max(m,n),2)*(sum(a[i]**2*H1[i] for i in range(p))+sum(b[j]**2*H2[j] for j in range(p)))
    assert lhs<=rhs
    agm_checks+=1

# Exact rational finite Markov avoidance example. Each transition can hit
# state 0 with probability at least c0, so no-hit block probability contracts.
M=[[Q(1,4),Q(1,2),Q(1,4)],[Q(1,5),Q(2,5),Q(2,5)],[Q(1,10),Q(4,10),Q(1,2)]]
markov_checks=0
for init in range(3):
    v=[Q(int(i==init)) for i in range(3)]
    for t in range(1,41):
        v=[sum(v[i]*M[i][j] for i in range(3)) if j else Q(0) for j in range(3)]
        assert sum(v)<=Q(9,10)**t
        markov_checks+=1
assert Q(32,100)*Q(171,100)<Q(60,100)
print(json.dumps({'exact_factorized_shared_pair_checks':pair_checks,'exact_total_count_split_checks':split_checks,
 'same_geometry_agm_checks':agm_checks,'positive_escape_fixture_checks':markov_checks,
 'scope':'finite tensor polynomial, pair multiplicity and elementary positive escape controls only'},sort_keys=True,indent=2))
