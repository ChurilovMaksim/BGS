#!/usr/bin/env python3
"""Exact finite combinatorics: rooted words, configuration sums, edit neighborhoods,
weighted symmetric relation, abstract-label k!, binary-color distinctness.
Does not certify analytic stationary estimates or any limiting BGS law.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, prod
import json
from pathlib import Path


def require(c, label):
    if not c:raise RuntimeError(label)


def compositions(m,k):
    if k==1:
        if m>=1:yield (m,)
        return
    for a in range(1,m-k+2):
        for b in compositions(m-a,k-1):yield (a,)+b


def bounded_rows(total,caps):
    if len(caps)==1:
        if 0<=total<=caps[0]:yield (total,)
        return
    for x in range(min(total,caps[0])+1):
        for r in bounded_rows(total-x,caps[1:]):yield (x,)+r


def arrays(n):
    def go(rows,caps):
        if not rows:
            if not any(caps):yield ()
            return
        for row in bounded_rows(rows[0],caps):
            for tail in go(rows[1:],tuple(c-a for c,a in zip(caps,row))):yield row+tail
    yield from go(n,n)


def det(M):
    n=len(M)
    if n==0:return 1
    p=[[F(x) for x in row] for row in M];d=F(1)
    for i in range(n):
        j=next((j for j in range(i,n) if p[j][i]),None)
        if j is None:return 0
        if j!=i:p[j],p[i]=p[i],p[j];d=-d
        a=p[i][i];d*=a
        for j in range(i+1,n):
            b=p[j][i]/a
            for u in range(i+1,n):p[j][u]-=b*p[i][u]
    require(d.denominator==1,'integer determinant')
    return d.numerator


def matrix(word,k):
    M=[0]*(k*k)
    for a,b in zip(word,word[1:]+word[:1]):M[k*a+b]+=1
    return tuple(M)


def deg(M,k):return tuple(sum(M[k*i:k*(i+1)]) for i in range(k))


def dist(M,L):
    h=sum(abs(a-b) for a,b in zip(M,L))
    require(h%2==0,'integer edit distance')
    return h//2


def best(M,n,k,m):
    lap=[[((n[i] if i==j else 0)-M[k*i+j]) for j in range(k-1)] for i in range(k-1)]
    return F(m*det(lap)*prod(factorial(i-1) for i in n),prod(factorial(a) for a in M))

counts=Counter()
abstract={}
for k,max_m in [(1,8),(2,8),(3,7),(4,6)]:
  for m in range(k,max_m+1):
    c=Counter(matrix(w,k) for w in product(range(k),repeat=m) if len(set(w))==k)
    byn=defaultdict(Counter)
    for M,cm in c.items():
        n=deg(M,k)
        require(n==tuple(sum(M[j*k+i] for j in range(k)) for i in range(k)),'Euler degrees')
        require(cm==best(M,n,k,m)+1,'rooted BEST including periodic/loops')
        require(cm*prod(factorial(a) for a in M)<=m*prod(factorial(a) for a in n),'rooted list upper')
        byn[n][M]=cm
        counts['rooted_arrays']+=1
    dd=Counter()
    for n in compositions(m,k):
        C=byn.get(n,{})
        universe=list(arrays(n)); uset=set(universe)
        require(set(C)<=uset,'configuration domain')
        require(sum(F(1,prod(factorial(a) for a in M)) for M in universe)==F(factorial(m),prod(factorial(a)**2 for a in n)),'exact configuration identity')
        require(sum(cm*cm for cm in C.values())<=m*m*factorial(m),'equal weighted bound')
        counts['config_compositions']+=1
        weighted=Counter()
        for M in universe:
            nbr=Counter()
            for L in universe:
                d=dist(M,L);nbr[d]+=1
                if M in C and L in C:weighted[d]+=C[M]*C[L]
            for d,z in nbr.items():
                require(z<=comb(m,d)*factorial(d)<=m**d,'edit neighborhood cap')
                counts['edit_neighborhoods']+=1
        for d,z in weighted.items():
            require(z<=m**d*sum(cm*cm for cm in C.values()),'weighted symmetric degree cap')
            require(z<=m**(d+2)*factorial(m),'near-equal bound')
            dd[d]+=z
            counts['weighted_relations']+=1
    abstract[k,m]=dd
# Check k! physical assignment factor against direct N-label root pair enumeration.
for N,m in [(3,3),(4,4),(5,4)]:
    groups=defaultdict(Counter)
    for w in product(range(N),repeat=m):
        groups[tuple(w.count(i) for i in range(N))][matrix(w,N)]+=1
    actual=Counter()
    for n,C in groups.items():
        k=sum(i>0 for i in n)
        for M,cm in C.items():
            for L,cl in C.items():actual[k,dist(M,L)]+=cm*cl
    for (k,d),z in actual.items():
        require(z==comb(N,k)*abstract[k,m][d],'exact k! correction')
        counts['abstract_label_counts']+=1
# Exact random binary color factor with left/right/frozen labels; color tuples independent.
for N in [3,4,5]:
    for r in [1,2]:
        for x in permutations(range(N),r):
            for y in permutations(range(N),r):
                z=sum(all(c[a]==1 for a in x) and all(c[a]==0 for a in y) for c in product([0,1],repeat=N))
                require(F(z*4**r,2**N)==int(set(x).isdisjoint(y)),'cross disjointness coloring')
                counts['binary_color_counts']+=1
# Adverse controls: connected-only configuration sum wrong; unequal-degree edit cap wrong;
# omitting abstract k! overcounts; divide rooted multiplicity by m gives wrong periodic case.
n=(1,1); allcfg=list(arrays(n)); require(len(allcfg)==2,'configuration adverse setup')
require(sum(F(1,prod(factorial(a) for a in M)) for M in allcfg if best(M,n,2,2)>0)==1 != factorial(2),'connected-only formula rejected')
counts['adverse']+=1
# Connected 4-cycle with one loop per vertex, change a loop to any other vertex: 12 neighbors
# at distance 1, all still connected Eulerian but degrees change. m=8 < 12.
k=4;M=[0]*(k*k)
for i in range(k):M[k*i+i]+=1;M[k*i+(i+1)%k]+=1
M=tuple(M);near=[]
for i,j in permutations(range(k),2):
    L=list(M);L[k*i+i]-=1;L[k*j+j]+=1;L=tuple(L)
    require(dist(M,L)==1 and deg(M,k)!=deg(L,k) and best(L,deg(L,k),k,8)>0,'unequal-degree adverse setup')
    near.append(L)
require(len(set(near))>8,'unequal-degree neighbor cap rejected');counts['adverse']+=1
require(comb(4,2)*abstract[2,2][0] != (4*3)*abstract[2,2][0],'missing k! rejected');counts['adverse']+=1
require(best((1,1,1,1),(2,2),2,4)!=best((1,1,1,1),(2,2),2,4)/4,'rotation quotient rejected');counts['adverse']+=1
print(json.dumps({'status':'PASS','scope':'Finite algebra only','counts':dict(sorted(counts.items()))},sort_keys=True))
