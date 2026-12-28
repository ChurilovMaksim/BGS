#!/usr/bin/env python3
"""Exact finite controls for the subexponential block basis index comparator."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from math import gcd
from fractions import Fraction
from itertools import product

L=((3,-4),(-2,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powL(m):
    A=I
    for _ in range(m):A=mm(A,L)
    return A
def minus(A,B):return tuple(tuple(a-b for a,b in zip(u,v)) for u,v in zip(A,B))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,N):return tuple(sum(a*b for a,b in zip(u,x))%N for u in A)
def add(a,b,N):return tuple((a0+b0)%N for a0,b0 in zip(a,b))
def rootgroup(m):
    A=minus(powL(m),I);D=abs(det(A))
    adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
    generators=[tuple(a%D for a in u) for u in zip(*adj)]
    G={(0,0)};queue=[(0,0)]
    while queue:
        x=queue.pop()
        for u in generators:
            y=add(x,u,D)
            if y not in G:G.add(y);queue.append(y)
    assert len(G)==D and all(mv(A,x,D)==(0,0) for x in G)
    return D,G

def chirp():
    shifts=periods=0
    for q in range(1,151):
        eps=q%2
        E=lambda j:j*(j+eps)%(2*q)
        for j in range(q):assert E(j+q)==E(j)
        periods+=q
        for t in range(1,q):
            exponents=Counter((E(j+t)-E(j)-E(t))%(2*q) for j in range(q))
            g=gcd(t,q)
            # Each nontrivial cyclic subgroup exponent appears equally often.
            # Its root-of-unity sum is exactly zero by the finite geometric series.
            assert exponents==Counter({a:g for a in range(0,2*q,2*g)})
            assert len(exponents)>1
            shifts+=1
    print(f"Cyclic exact chirp autocorrelation: {periods} periodicity and {shifts} complete exponent-distribution checks.")

def quotient():
    checks=0
    for m in range(1,7):
        D,G=rootgroup(m)
        period={x:next(t for t in range(1,m+1) if mv(powL(t),x,D)==x) for x in G}
        P=[x for x in G if period[x]==m]
        for d in range(1,m+1):
            if m%d:continue
            K=abs(det(minus(powL(d),I)));B=minus(powL(d),I)
            label={x:mv(B,x,D) for x in G}
            C=Counter(label.values())
            assert set(C.values())=={K}
            raw=Fraction(sum(c*c for c in C.values()),D)
            assert raw==K
            Pr=Counter(label[x] for x in P)
            primitive=Fraction(sum(c*c for c in Pr.values()),D)
            assert K*(1-2*Fraction(D-len(P),D))<=primitive<=K
            # Number of selected pair terms that share the same primitive geometric orbit.
            repeated=0
            for x in P:
                repeated+=sum(label[x]==label[mv(powL(t),x,D)] for t in range(m))
            distinct=primitive-Fraction(repeated,D)
            assert distinct>=primitive-m and distinct>=0
            checks+=1
    print(f"Literal bare groups G_m, m≤6: {checks} exact quotient-index/full, primitive and all-distinct score counts.")

if __name__=="__main__":
    chirp();quotient()
