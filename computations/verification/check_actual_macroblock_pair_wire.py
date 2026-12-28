#!/usr/bin/env python3
"""Exact finite tensor-trace interface and repeated-count controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import factorial
Q=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
I=((F(1),F(0)),(F(0),F(1)))
P=[((F(1),F(0)),(F(0),F(0))),((F(0),F(0)),(F(0),F(1)))]
def mm(a,b):return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2)) for j in range(2)) for i in range(2))
def words(d):
    out=[]
    for w in product(range(2),repeat=d):
        x=I
        for c in w:x=mm(mm(P[c],Q),x)
        out.append(x)
    return out
def partitions(k):
    if k==0:yield ();return
    for p in partitions(k-1):
        for j in range(max(p,default=-1)+2):
            yield p+(j,)
def direct(p,W,tail):
    k=len(p);r=max(p)+1;total=F(0)
    for labels in product(range(len(W)),repeat=r):
        M=I
        for j in range(k):M=mm(W[labels[p[j]]],M)
        M=mm(tail,M);total+=M[0][0]+M[1][1]
    return total
def tensor(p,W,tail):
    k=len(p);r=max(p)+1;js=[[j for j in range(k) if p[j]==c] for c in range(r)]
    total=F(0)
    for ids in product(range(2),repeat=k+1):
        term=tail[ids[0]][ids[k]]
        for C in js:
            term*=sum(prod(W[w][ids[j+1]][ids[j]] for j in C) for w in range(len(W)))
        total+=term
    return total
def prod(seq):
    v=F(1)
    for u in seq:v*=u
    return v
checks=0
for d in (1,2):
    W=words(d)
    for k in range(2,6):
        for p in partitions(k):
            for tail in (I,Q):
                assert direct(p,W,tail)==tensor(p,W,tail)
                checks+=1
# Exact counting inequalities for every partition through k=8 and coarsening.
cnt=0
for k in range(1,9):
    for p in partitions(k):
        sizes=[p.count(c) for c in range(max(p)+1)]
        b=sum(s==2 for s in sizes);e=sum(max(0,s-2) for s in sizes)
        R=k-len(sizes)
        assert 2*(b+e)>=R
        cnt+=1
print({"exact_tensor_trace_patterns_with_tail":checks,"exact_repeat_count_partitions":cnt,"status":"PASS"})
