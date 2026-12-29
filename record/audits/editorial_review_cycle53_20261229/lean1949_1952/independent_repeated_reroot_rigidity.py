#!/usr/bin/env python3
"""Exact finite checks: permutations, Fourier covariance, reroots, affinity, rigidity."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter
from random import Random
from math import gcd
C=Counter()
def req(ok,key):
    if not ok:raise ArithmeticError(key)
    C[key]+=1
def reject(ok,key):req(not ok,'negative:'+key)
Z=(0,0);O=(1,0)
def a(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def m(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(x,c):return (x[0]*c,x[1]*c)
def cj(x):return (x[0],-x[1])
def sq(x):return x[0]**2+x[1]**2
def gs(xs):
    s=Z
    for x in xs:s=a(s,x)
    return s
def ci(j):return (O,(0,1),(-1,0),(0,-1))[j%4]
def mm(A,B):return [[gs(m(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def diag(v):return [[x if i==j else Z for j in range(len(v))] for i,x in enumerate(v)]
def ms(A,B):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def inv(p):return tuple(p.index(i) for i in range(len(p)))
rng=Random(1952)
for n in (2,3,4,5):
    ps=list(permutations(range(n)))
    for _ in range(20):
        t=rng.choice(ps); k=rng.choice(ps);s=comp(comp(k,t),inv(k))
        cen={v for v in ps if comp(t,v)==comp(v,t)}
        itw={v for v in ps if comp(s,v)==comp(v,t)}
        req({comp(k,v) for v in cen}==itw,'centralizer-coset')
        for p in ps:
            P=[[int(p[i]==j) for j in range(n)] for i in range(n)]
            req(sum(P[i][i] for i in range(n))==sum(p[i]==i for i in range(n)),'permutation-trace')
reject(any(comp((1,0,2),v)==comp(v,(0,1,2)) for v in permutations(range(3))),'different-cycle-type')
# Exact raw and normalized cross covariance in composite carrier Z4^2.
G=list(product(range(4),repeat=2));N=len(G)
for _ in range(85):
    f={x:(rng.randint(-4,4),rng.randint(-4,4)) for x in G}
    g={x:(rng.randint(-4,4),rng.randint(-4,4)) for x in G}
    def ft(h,c):return gs(m(h[x],ci(sum(a*b for a,b in zip(x,c)))) for x in G)
    Fv={c:ft(f,c) for c in G};Gv={c:ft(g,c) for c in G}
    raw=gs(m(Fv[c],cj(Gv[c])) for c in G)
    exact=gs(m(f[x],cj(g[x])) for x in G)
    req(raw==sc(exact,N),'cross-Parseval')
    lhs=sc(gs(m(Fv[c],cj(Gv[c])) for c in G[1:]),F(1,N*N))
    meanprod=sc(m(Fv[G[0]],cj(Gv[G[0]])),F(1,N*N))
    req(lhs==sub(sc(exact,F(1,N)),meanprod),'nonzero-covariance')
reject(sc(raw,F(1,N*N))==lhs and meanprod!=Z,'zero-mean-coefficient-not-deleted')
# Arbitrary finite weights, conditional operator subtraction, including
# nonuniform events; each 2x2 entry tested exact independently.
for _ in range(180):
    w=[F(rng.randrange(1,6),20) for j in range(4)]
    p=sum(w)
    Av=[[(rng.randint(-3,3),rng.randint(-3,3)) for _ in range(4)] for j in w]
    Q=[(rng.randint(-3,3),rng.randint(-3,3)) for _ in range(4)]
    for e in range(4):
        actual=sub(sc(gs(sc(A[e],v) for A,v in zip(Av,w)),1/p),Q[e])
        rhs=sc(gs(sc(sub(A[e],Q[e]),v) for A,v in zip(Av,w)),1/p)
        req(actual==rhs,'conditional-operator')
# Periodic points of multiplication L mod odd composite/prime modulus.
for n in (3,5,9,15,21):
    for b in range(n):
        for lag in range(1,6):
            for x,y in product(range(n),repeat=2):
                delta=lambda z:(pow(b,lag,n)*z-z)%n
                req((delta(x)==delta(y))==((pow(b,lag,n)*(x-y)-(x-y))%n==0),'lag-fibre')
                if x<3 and y<3:
                    for per in range(1,6):
                        if (pow(b,per,n)*x-x)%n==0 and (pow(b,per,n)*y-y)%n==0 and delta(x)==delta(y):
                            req((pow(b,gcd(per,lag),n)*(x-y)-(x-y))%n==0,'lag-gcd-kernel')
# Complete cyclic reroot autocorrelation and positivity (exact arbitrary
# complex root Fourier samples, not synthetic native amplitudes).
for n in range(1,13):
    for _ in range(20):
        f=[(rng.randint(-4,4),rng.randint(-4,4)) for _ in range(n)]
        rhs=(sq(gs(f)),0)
        lhs=gs(m(f[(x+j)%n],cj(f[x])) for x,j in product(range(n),repeat=2))
        req(lhs==rhs,'reroot-autocorrelation')
        req(gs(m(u,cj(v)) for u,v in product(f,repeat=2))==rhs,'reroot-pair-energy')
        u=[(rng.randint(-4,4),rng.randint(-4,4)) for i in f]
        gap=sum(m(cj(sub(x,y)),x)[0]-m(cj(sub(x,y)),y)[0] for x,y in zip(f,u))
        req(gap==sum(sq(sub(x,y)) for x,y in zip(f,u)),'complex-center-gap')
# exact affinity Cauchy on each part: rational square weights avoid sqrt
for _ in range(500):
    f=[F(rng.randrange(5),7) for _ in range(8)]
    g=[F(rng.randrange(5),7) for _ in range(8)]
    E=[bool(rng.randrange(2)) for _ in f]
    for flag in (False,True):
        u=[x for x,b in zip(f,E) if b==flag];v=[y for y,b in zip(g,E) if b==flag]
        req(sum(x*y for x,y in zip(u,v))**2<=sum(x*x for x in u)*sum(y*y for y in v),'half-Cauchy')
# Stochastic Dirichlet identity from exact row/column normalization, and
# actual unitary generator matrix entry commutator.
for n in (2,3,4,5):
    for _ in range(75):
        w=[[F(0) for j in range(n)] for i in range(n)]
        for k in range(3):
            p=list(range(n));rng.shuffle(p)
            for i in range(n):w[i][p[i]]+=F(1,3)
        d=[(rng.randint(-3,3),rng.randint(-3,3)) for i in range(n)]
        lhs=sum(sq(sub(d[i],d[j]))*w[i][j] for i,j in product(range(n),repeat=2))
        rhs=2*sum(map(sq,d))-2*sum(m(d[i],cj(d[j]))[0]*w[i][j] for i,j in product(range(n),repeat=2))
        req(lhs==rhs,'stochastic-Dirichlet')
        U=[[(rng.randint(-3,3),rng.randint(-3,3)) for j in range(n)] for i in range(n)]
        D=diag(d);comm=ms(mm(D,U),mm(U,D))
        req(all(comm[i][j]==m(sub(d[i],d[j]),U[i][j]) for i,j in product(range(n),repeat=2)),'commutator-entry')
        req(sum(sq(x) for row in comm for x in row)==sum(sq(sub(d[i],d[j]))*sq(U[i][j]) for i,j in product(range(n),repeat=2)),'commutator-energy')
reject(sum(sq(sub(d[i],d[j]))*(w[i][j]+int(i==0 and j==1)) for i,j in product(range(n),repeat=2))==rhs if d[0]!=d[1] else False,'nonstochastic')
# Quantitative detuned-grid margin exactly in units of phase turns.
for spacing in (F(2,3),F(3,4),F(1)):
    for k in range(-5,6):
        for d in (F(-1,12),F(0),F(1,12)):
            req(not(F(1,4)<spacing*k+d<F(5,12)),'detuned-forbidden')
        for i,j in product(range(9),repeat=2):
            if i!=j: req(k*spacing+F(i-j,100)!=0,'detuned-distinct')
reject(1*F(2,3)+F(-2,3)!=0,'jitter-too-large')
print('PASS exact controls',sum(C.values()),dict(sorted(C.items())))
