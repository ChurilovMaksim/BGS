#!/usr/bin/env python3
"""Exact finite controls for phase/port/coverage algebra only."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from random import Random
from math import comb
C=Counter()
def req(ok,key):
    if not ok:raise ArithmeticError(key)
    C[key]+=1
def reject(ok,key):req(not ok,'negative:'+key)
Z=(0,0);O=(1,0)
def a(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def m(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cj(x):return (x[0],-x[1])
def sq(x):return x[0]**2+x[1]**2
def gs(xs):
    z=Z
    for x in xs:z=a(z,x)
    return z
def gp(xs):
    z=O
    for x in xs:z=m(z,x)
    return z
def ci(j):return (O,(0,1),(-1,0),(0,-1))[j%4]
def mm(A,B):return [[gs(m(x,y) for x,y in zip(row,c)) for c in zip(*B)] for row in A]
def ct(A):return [[cj(x) for x in c] for c in zip(*A)]
def diag(v):return [[x if i==j else Z for j in range(len(v))] for i,x in enumerate(v)]
def ma(A,B):return [[a(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def ms(A,B):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def sc(A,z):return [[m(x,z) for x in r] for r in A]
def tr(A):return gs(A[i][i] for i in range(len(A)))
rng=Random(1956)
# Actual complete charge-vector identity, arbitrary integer phase exponent
# representative on fourth roots.
for n in (2,3,4,7):
    for d in range(1,17):
        for _ in range(20):
            I=[rng.randrange(n) for t in range(d)];J=[rng.randrange(n) for t in range(d)]
            b=[I.count(i)-J.count(i) for i in range(n)]
            φ=[rng.randint(-8,8) for i in range(n)]
            req(sum(b)==0,'balanced-charge')
            req(sum(map(abs,b))<=2*d,'l1-charge')
            lhs=sum(φ[i]-φ[j] for i,j in zip(I,J))
            req(lhs==sum(x*y for x,y in zip(b,φ)),'linear-charge')
            req(gp(ci(φ[i]-φ[j]) for i,j in zip(I,J))==ci(lhs),'path-phase')
            req(sum(x*(y+3) for x,y in zip(b,φ))==lhs,'common-shift')
            req(sum(x*x for x in b)<=2*d*max(map(abs,b)),'square-charge')
            ds=[F(rng.randint(-8,8),13) for _ in range(n)]
            req(sum(map(abs,ds))**2<=n*sum(x*x for x in ds),'RMS-transport')
reject(sum([1,-1,1])==0,'unbalanced-path')
# Independent centered real signs exact covariance.
for n in (2,3,4,5):
    for _ in range(30):
        b=[F(rng.randint(-5,5),7) for i in range(n)]
        a0=[F(rng.randint(1,5),9) for i in range(n)]
        m2=sum(sum(x*y*z for x,y,z in zip(b,a0,s))**2 for s in product((-1,1),repeat=n))/2**n
        req(m2==sum((x*y)**2 for x,y in zip(b,a0)),'diagonal-covariance')
reject((F(1)+F(1))**2==F(1)+F(1),'correlated-phases')
# Coupled integer count mismatch bound, arbitrary common probability.
for _ in range(200):
    I=[[rng.randrange(5) for j in range(5)] for x in range(4)]
    J=[[rng.randrange(5) for j in range(5)] for x in range(4)]
    μ=[F(1,10),F(2,10),F(3,10),F(4,10)]
    p=sum(w for w,x,y in zip(μ,I,J) if x!=y)
    q=sum(w*sum(abs(a-b) for a,b in zip(x,y)) for w,x,y in zip(μ,I,J))
    req(p<=q,'count-vector-union')
# Projector ports in a nontrivial orthonormal basis; exact unitary and
# trace intensity for arbitrary rational unit circle phases.
R=[[(F(3,5),0),(-F(4,5),0),Z],[(F(4,5),0),(F(3,5),0),Z],[Z,Z,O]]
ident=diag([O]*3)
for flags in product((0,1),repeat=3):
    P=mm(mm(R,diag([(x,0) for x in flags])),ct(R));r=sum(flags)
    for ζ in (O,(-1,0),(0,1),(0,-1),(F(3,5),F(4,5))):
        V=ma(ident,sc(P,sub(ζ,O)))
        req(mm(V,ct(V))==ident,'port-unitary')
        tv=tr(V);req(tv==a((3,0),m(sub(ζ,O),(r,0))),'port-trace')
        req(sq(tv)==9-2*r*(3-r)*(1-ζ[0]),'port-intensity')
reject(mm(diag([(2,0),O]),ct(diag([(2,0),O])))==diag([O,O]),'nonunit-phase')
# Exact scalar/traceless channel product, coordinate port count including N=2.
for n in range(2,9):
    for r in range(n+1):
        ss=list(combinations(range(n),r));M=len(ss)
        for i,j in product(range(n),repeat=2):
            phases=[m(ci(k) if i in s else O,cj(ci(k) if j in s else O)) for s,k in product(ss,range(4))]
            avg=tuple(F(x,4*M) for x in gs(phases))
            alpha=F(1) if i==j else 1-F(2*r*(n-r),n*(n-1))
            req(avg==(alpha,0),'coordinate-port-average')
        req(sum(i==j for i,j in product(range(n),repeat=2))==n,'coordinate-rank')
for _ in range(200):
    ps=[F(rng.randrange(11),10) for i in range(5)]
    P=diag([O,Z,Z]);Q=diag([Z,O,O]);A=ident; alpha=F(1)
    for p in ps:
        A=mm(ma(P,sc(Q,(p,0))),A);alpha*=p
    req(A==ma(P,sc(Q,(alpha,0))),'channel-product')
    x=F(rng.randrange(100),7)
    req(alpha*x<=1+alpha*(x-1)<=1+x,'retained-clock')
# exact matching cancellation and Hamming additive split
for n in range(10):
    req(sum((-1)**len(s) for k in range(n+1) for s in combinations(range(n),k))==int(n==0),'matching-IE')
for _ in range(500):
    f=[rng.randrange(4) for i in range(10)];g=[rng.randrange(4) for i in f]
    S={i for i in range(10) if rng.randrange(2)};T=set(range(10))-S
    req(sum(f[i]!=g[i] for i in S|T)==sum(f[i]!=g[i] for i in S)+sum(f[i]!=g[i] for i in T),'Hamming-union')
    for r in range(4):
        c=rng.randrange(5);paired=[rng.randrange(-8,9) for _ in range(r)]
        total=sum(x-x for x in paired)+c
        req(total==c,'paired-total')
# Template union, half-density typical target mass, source integration exact.
for _ in range(300):
    N=10;L=[{y for y in range(N) if rng.randrange(4)==0} for t in range(5)]
    cap=max(map(len,L))
    Fset=set.union(*L)
    req(len(Fset)<=len(L)*cap,'template-union')
    good=[rng.randrange(2)==0 for y in range(N)]
    w=[F(rng.randrange(1,8),100) if good[y] else F(rng.randrange(1,20),100) for y in range(N)]
    p=F(7,100);B=sum(w[y] for y in range(N) if not good[y])
    req(sum(w[y] for y in Fset)<=len(Fset)*p+B,'typical-target')
    fs=[{y for y in range(N) if rng.randrange(4)==0} for x in range(N)]
    cap2=max(map(len,fs))
    target=[sum(w[y] for y in s) for s in fs]
    req(sum(target)/N<=cap2*p+B,'conditional-integrated-cap')
reject(len({0,1}|{1,2})==len({0,1})+len({1,2}),'overlap-is-not-disjoint')
for n in (3,5,9,15):
    for x,y in product(range(n),repeat=2):
        req([v for v in range(n) if (-x+v)%n==y]==[(x+y)%n],'unique-inversion-template')
print('PASS exact controls',sum(C.values()),dict(sorted(C.items())))
