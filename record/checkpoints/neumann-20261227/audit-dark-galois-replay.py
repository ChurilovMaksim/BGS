#!/usr/bin/env python3
"""Independent exact tests for dark-jets, separate from the author's controls."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, prod

def cycle(a):
    s=set(range(len(a))); c=[]
    while s:
        x=min(s); n=0
        while x in s:
            s.remove(x); x=a[x]; n+=1
        c.append(n)
    return tuple(sorted(c))

def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))

def compose(a,b):
    return tuple(a[i] for i in b)

def contraction_count(m,s,t):
    # x_0,...,x_m and y_0=x_0,y_m=x_m. Each free representative
    # after row/column pairings takes one of d block indices.
    ya=[0]+list(range(m+1,2*m))+[m]
    parents=list(range(2*m))
    def root(i):
        while parents[i]!=i:
            parents[i]=parents[parents[i]]; i=parents[i]
        return i
    for l in range(m):
        i,j=root(l),root(ya[s[l]]); parents[i]=j
        i,j=root(l+1),root(ya[t[l]+1]); parents[i]=j
    return len({root(i) for i in range(2*m)})

def lin_solve(A,b):
    A=[list(map(F,row))+[F(x)] for row,x in zip(A,b)]
    for j in range(len(A)):
        k=next(k for k in range(j,len(A)) if A[k][j])
        A[k],A[j]=A[j],A[k]
        lead=A[j][j]; A[j]=[x/lead for x in A[j]]
        for k in range(len(A)):
            if k!=j:
                lead=A[k][j]; A[k]=[x-lead*y for x,y in zip(A[k],A[j])]
    return [row[-1] for row in A]

def check_hook(m):
    perms=list(permutations(range(m))); cl={a:cycle(a) for a in perms}
    inv={a:inverse(a) for a in perms}; classes=sorted(set(cl.values()))
    reps=[next(a for a in perms if cl[a]==c) for c in classes]
    cs=Counter((cl[compose(inv[s],t)],contraction_count(m,s,t)) for s in perms for t in perms)
    cases=0
    for N in range(m,13):
        G=[]
        for t in reps:
            G.append([sum(N**len(cl[s]) for s in perms if cl[compose(inv[s],t)]==c) for c in classes])
        rhs=[int(c==(1,)*m) for c in classes]
        w=dict(zip(classes,lin_solve(G,rhs)))
        for d in range(1,N):
            direct=sum(x*d**k*w[c] for (c,k),x in cs.items())
            r=N-d
            predicted=sum(F(d+m-1-2*k,m)*F(prod(range(d-k,d-k+r)),prod(range(d+m-k,d+m-k+r))) for k in range(min(m,d)))
            assert direct==predicted,(N,d,m,direct,predicted)
            cases+=1
    return cases

def binom_remainder():
    # Coefficient by coefficient, with z=1 by homogeneity.
    for m in range(51):
        for q in range(1,13):
            coefficients=[0]*(m+1)
            for l in range(min(m,q-1)+1):
                for i in range(l+1):
                    coefficients[i]+=comb(m,l)*comb(l,i)*(-1)**(l-i)
            for j in range(max(0,m-q+1)):
                for i in range(q+1):
                    coefficients[i+j]+=comb(m-1-j,q-1)*comb(q,i)*(-1)**(q-i)
            assert coefficients==[0]*m+[1]
    # The sufficient p=2 excess estimate.
    for r in range(1,8):
        for K in range(1,16):
            for x in range(401):
                assert x*x*int(x>=2*r*K)<=8*r*sum(max(0,x-r*q) for q in range(K,x//r+1))
    # A nonnormal example with two eigenvalue moduli 1/2, but second
    # singular value only 1/4: singular-value coordinate comparison fails.
    # B=[[1/2,3/4],[0,1/2]], eigenvalues B*B solve (x-1)(x-1/16).
    assert F(1,4)+F(9,16)+F(1,4)==1+F(1,16)
    assert F(1,4)**2==F(1,16)

if __name__=="__main__":
    binom_remainder()
    print("Operator-Taylor coefficients m=0..50, q=1..12 and integer tail r=1..7,K=1..15,x=0..400: PASS")
    print("Independent direct trace-path Haar Weingarten = differentiated hooks (m : #N,d cases)",
          {m:check_hook(m) for m in (3,4,5)})
