#!/usr/bin/env python3
"""Independent exact matrix-power orbit partition and original representative-list replay."""
from collections import defaultdict
from itertools import product
P=199;K=11;A=((2,1),(1,1));I=((1,0),(0,1))
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def matmul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c))%P for c in zip(*B)) for r in A)
def matpow(A,n):
    R=I
    while n:
        if n&1:R=matmul(R,A)
        A=matmul(A,A);n//=2
    return R
def apply(A,x):return tuple(sum(a*b for a,b in zip(r,x))%P for r in A)
def step(x):return ((2*x[0]+x[1])%P,(x[0]+x[1])%P)
def Q(x):
    a,b=x;return (a*a-a*b-b*b)%P
powers=[matpow(A,n) for n in range(K+1)]
require(powers[K]==I,'period')
def orbit(x):return [apply(M,x) for M in powers[:-1]]
def original_min(x):
    cur=best=x
    for _ in range(K):
        cur=step(cur)
        if cur<best:best=cur
    return best
def original_dedup(xs):
    acc=[]
    for x in xs:
        if x not in acc:acc.insert(0,x)
    return acc
levels=defaultdict(list)
for x in product(range(P),repeat=2):
    if x!=(0,0):levels[Q(x)].append(x)
all_reps=0;covered=0;free_checks=0
for q in range(P):
    L=levels[q]
    for x in L:
        O=orbit(x);require(len(set(O))==K,'distinct orbit dates')
        require(all(Q(y)==q for y in O),'level preserved')
        require(original_min(x)==min(O),'original min vs independent matrix powers')
        require(all(set(orbit(y))==set(O) for y in O),'orbit under rotation')
        free_checks+=K-1
    reps=original_dedup([original_min(x) for x in L])
    require(len(reps)==len(set(reps)),'original fold nodup')
    require(all(original_min(r)==r and Q(r)==q for r in reps),'representative fixed and in level')
    union=[x for r in reps for x in orbit(r)]
    require(len(union)==len(set(union)),'disjoint union')
    require(set(union)==set(L),'partition covers exact level')
    require(len(L)==(396 if q==0 else 198) and len(reps)==(36 if q==0 else 18),'exact level/orbit cardinalities')
    all_reps+=len(reps);covered+=len(union)
require(all_reps==3600 and covered==39600,'total count')
require(free_checks==396000,'date exclusions')
print('PASS original orbitMin and fold dedup on all 39600 nonzero vectors; 396000 date exclusions; 198 nonzero levels each partitioned into 18 disjoint 11-point orbits; zero cone 36 orbits; 3600 total representatives')
