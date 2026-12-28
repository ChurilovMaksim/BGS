#!/usr/bin/env python3
"""Independent finite checks of the common-calendar and total-length logic.
Synthetic Fourier coefficients test exact bookkeeping, not native contraction.
"""
import cmath
from itertools import product,combinations
from random import Random
from math import pi,sqrt

def ft(F):
    n=len(F)
    return [sum(F[j]*cmath.exp(-2j*pi*a*j/n) for j in range(n))/n for a in range(n)]
def inv(c):
    n=len(c)
    return [sum(c[a]*cmath.exp(2j*pi*a*j/n) for a in range(n)) for j in range(n)]
def norm(c,p):
    return sum(abs(z)**p for z in c)**(1/p)
def parseval():
    rng=Random(1881)
    for n in (7,19,32):
        C=[complex(rng.random()-.5,rng.random()-.5) for _ in range(n)]
        Cut=[z+.001*complex(rng.random(),rng.random()) for z in C]
        E=max(abs(z) for z in inv([x-y for x,y in zip(C,Cut)]))
        covers=[set(range(a,n,3))-{0} for a in (1,2,3)]+[set(range(1,n,2))]
        groups=[[] for _ in covers]
        S=set(range(1,n))
        for a in S:
            satisfy=[i for i,M in enumerate(covers) if a in M]
            groups[satisfy[-1]].append(a)
        bounds=[]
        for i,M in enumerate(covers):
            Cproj=[0j]*n
            Cproj[0]=1
            for a in M:Cproj[a]=Cut[a]
            for a in S-M:Cproj[a]=.1*complex(rng.random(),rng.random())
            b=max(abs(z-1) for z in inv(Cproj))
            assert abs(sum(abs(z)**2 for z in ft(inv(Cproj)))-sum(abs(z)**2 for z in inv(Cproj))/n)<2e-10
            assert all(Cproj[a]==Cut[a] for a in groups[i])
            bounds.append(b)
        for p in (1,1.3,1.9,2):
            rhs=(sum(len(G)**(1-p/2)*b**p for G,b in zip(groups,bounds) if G))**(1/p)+len(S)**(1/p-.5)*E
            assert norm([C[a] for a in S],p)<=rhs+1e-12
    # Sum-cancellation on a certificate does NOT control its subsets.
    values=[1,-1]
    assert sum(values)==0 and sum(values[:1])!=0

def subs(I):
    for k in range(len(I)+1):yield from combinations(I,k)
def X(word,L):
    m=len(word)
    ans=[0]*m
    if all(x==0 for x in word):return tuple(ans)
    for j in range(m):
        if word[(j-1)%m]!=0 and word[j]==0:
            k=0
            while word[(j+k)%m]==0:k+=1
            if k>=L:ans[j]=k
    return tuple(ans)
def pattern():
    checked=0
    for m in range(2,9):
        I=tuple(range(m))
        for L in (1,2,3):
            vals=[X(word,L) for word in product((0,1),repeat=m)]
            observed=set(vals)
            for T in (1,2,m//2,m,m+1):
                def f(v):
                    if v not in observed or sum(v)<T:return 0j
                    return cmath.exp(1j*sum((j+1)*k for j,k in enumerate(v)))
                for v in observed:
                    positive=[j for j in I if v[j]]
                    assert len(positive)*(L+1)<=m
                    entries=set()
                    for j in positive:
                        interval={(j+k)%m for k in range(v[j])}
                        assert not (entries & interval)
                        entries|=interval
                    recon=0j
                    for J in subs(positive):
                        def embed(K):return tuple(v[j] if j in K else 0 for j in I)
                        delta=sum((-1)**(len(J)-len(K))*f(embed(K)) for K in subs(J))
                        if sum(v[j] for j in J)<T:assert delta==0
                        assert abs(delta)<=2**len(J)+1e-12
                        recon+=delta
                    assert abs(recon-f(v))<1e-10
                    checked+=1
    # exact total-length threshold tail uses max(T,q*L), not their sum.
    B,T,q,L=100,100,2,50
    assert B>=max(T,q*L) and B<T+q*L
    print("verified positive-pattern reconstructions and threshold cases:",checked)
if __name__=="__main__":
    parseval();pattern()
    print("PASS: common cutoff error once, disjoint Hölder groups, cyclic exact lengths, Möbius support and invalid subset/threshold traps")
