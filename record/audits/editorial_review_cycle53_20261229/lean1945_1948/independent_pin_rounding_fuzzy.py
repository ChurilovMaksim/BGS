#!/usr/bin/env python3
"""Exact finite checks. Scalar arrays are synthetic; root grid is a different comparator."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
C=Counter()
def req(ok,key):
    if not ok:raise ArithmeticError(key)
    C[key]+=1
def reject(ok,key):req(not ok,'negative:'+key)
Z=(0,0);O=(1,0)
def a(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def sub(x,y):return a(x,neg(y))
def m(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(x,y):return (x[0]*y,x[1]*y)
def cj(x):return (x[0],-x[1])
def sq(x):return x[0]**2+x[1]**2
def gs(xs):
    s=Z
    for x in xs:s=a(s,x)
    return s
def gp(x,n):
    y=O
    for _ in range(n):y=m(x,y)
    return y
def ci(j):return (O,(0,1),(-1,0),(0,-1))[j%4]
def mm(A,B):return [[gs(m(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def ct(A):return [[cj(x) for x in c] for c in zip(*A)]
def eye(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def diag(v):return [[x if i==j else Z for j in range(len(v))] for i,x in enumerate(v)]
def mp(A,k):
    x=eye(len(A))
    for _ in range(k):x=mm(A,x)
    return x
def ma(A,B):return [[a(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def ms(A,B):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def muls(A,z):return [[m(x,z) for x in r] for r in A]
def tr(A):return gs(A[i][i] for i in range(len(A)))
rng=Random(1948)
# Composite carrier G=(Z/4)^2; exact intensity shifts, exact complete
# finite mark distribution under swap, and weighted moments.
G=list(product(range(4),repeat=2)); M=len(G)
CHI=lambda x,y:ci(sum(a*b for a,b in zip(x,y)))
for _ in range(60):
    f={b:(rng.randint(-4,4),rng.randint(-4,4)) for b in G}
    x0=(0,0); bstar=rng.choice(G[1:])
    g=f.copy();g[x0]=(rng.randint(-4,4),rng.randint(-4,4))
    s=f.copy();s[x0],s[bstar]=s[bstar],s[x0]
    d=F(sq(g[x0])-sq(f[x0]),M)
    dm=F(sq(f[bstar])-sq(f[x0]),M)
    req(sorted(f.values())==sorted(s.values()),'swap-distribution')
    es=[]
    for y in G:
        Fourier=lambda h:sc(gs(sc(CHI(x,y),sq(h[x])) for x in G),F(1,M))
        delta=sub(Fourier(g),Fourier(f)); es.append(delta)
        req(delta==(d,0),'constant-Fourier-overwrite')
        req(sub(Fourier(s),Fourier(f))==sc(sub(O,CHI(bstar,y)),dm),'swap-Fourier')
    req(sum(map(sq,es))==M*d*d,'shift-mass')
    w={b:F(rng.randrange(4),4) for b in G}
    for p,q in ((1,1),(0,2),(3,1),(0,0)):
        h=lambda v:m(gp(v,p),gp(cj(v),q))
        for y in G:
            A=gs(sc(m(CHI(x,y),h(g[x])),w[x]) for x in G)
            B=gs(sc(m(CHI(x,y),h(f[x])),w[x]) for x in G)
            dd=sub(A,B)
            req(dd==sc(sub(h(g[x0]),h(f[x0])),w[x0]),'weighted-moment-support')
            req(sq(dd)<=(2*6**(p+q)*w[x0])**2,'bounded-moment')
reject((F(1,M),0)==(0,0),'wrong-overwrite-normalization')
# Exact Gaussian roots, conjugated with nontrivial rational orthonormal bases.
R=[[(F(3,5),0),(-F(4,5),0),Z],[(F(4,5),0),(F(3,5),0),Z],[Z,Z,O]]
for eig in product(range(4),repeat=3):
    A=mm(mm(R,diag([ci(x) for x in eig])),ct(R))
    req(mm(A,ct(A))==eye(3),'rounded-unitarity')
    req(mp(A,4)==eye(3),'grid-resonance')
    req(tr(mp(A,4))==(3,0),'grid-trace')
    for d in range(1,9):
        if all((x*d)%4==0 for x in eig):req(mp(A,d)==eye(3),'grid-power')
reject(mp(diag([(0,1),O]),2)==eye(2),'wrong-clock')
# Nearest integer grid in turns (angle divided by 2π) as exact rational.
for d in range(1,31):
    for p in range(-31,32):
        θ=F(p,17)
        r=θ*d; h=r.numerator//r.denominator
        h+=r-h>=F(1,2)
        req(abs(θ-F(h,d))<=F(1,2*d),'nearest-grid-turn')
for n in range(1,32,2):
    d=3*n//2
    for k in range(-8,9):
        aN=F(n,d)
        req(not (F(1,4)<k*aN<F(5,12)),'forbidden-lattice')
# Sparse atom and arbitrary latent event; finite cap exact; exp envelope Lean.
for eps in product((F(0),F(1,3),F(2,3),F(1)),repeat=3):
    for nu in product((F(0),F(1,2),F(1)),repeat=3):
        p=F(1);b=F(1)
        for e,v in zip(eps,nu):
            p*=((1-e)*v+e/5); b*=1-F(4,5)*e
        req(p<=b,'sparse-pin-product-factor')
for _ in range(100):
    μ=[F(rng.randint(0,9),20) for _ in range(8)]
    pn=[bool(rng.randrange(2)) for _ in μ]; ev=[bool(rng.randrange(2)) for _ in μ]
    p=sum(w for w,e in zip(μ,ev) if e)
    if p:
        pin=sum(w for w,b in zip(μ,pn) if b); inter=sum(w for w,b,e in zip(μ,pn,ev) if b and e)
        req(inter/p<=pin/p,'conditional-event-cap')
reject(F(1,10)/F(1,10)<=F(1,10),'conditioning-can-amplify')
# Same-date commuting projection resolution and soft invariant monomial;
# actual chronological arbitrary terminal seam.
for bits in product((0,1),repeat=6):
    E=mm(mm(R,diag([(x,0) for x in bits[:3]])),ct(R));P=mm(mm(R,diag([(x,0) for x in bits[3:]])),ct(R))
    B=mm(E,P);CC=ms(E,B);D=ms(eye(3),E)
    req(ma(ma(B,CC),D)==eye(3),'filter-resolution')
    for X in (B,CC,D):
        req(mm(X,X)==X,'filter-idempotent')
        for Y in (B,CC,D):
            if X!=Y:req(mm(X,Y)==diag([Z]*3),'filter-orthogonal')
# Noncommuting E,P are not valid same-date filters.
E=diag([O,Z,Z]);P=mm(mm(R,E),ct(R));B=mm(E,P)
reject(mm(B,B)==B,'noncommuting-filters')
Π=diag([O,Z,Z])
for _ in range(140):
    z=(F(rng.randint(-3,3),5),F(rng.randint(-3,3),5))
    flags=[rng.randrange(2) for _ in range(5)]
    A=eye(3)
    for flag in flags:
        T=[[(z if flag else O),Z,Z],[Z,(rng.randint(-3,3),1),(2,0)],[Z,(1,-2),(rng.randint(-3,3),0)]]
        A=mm(T,A)
    coef=gp(z,sum(flags));req(mm(A,Π)==muls(Π,coef),'invariant-monomial')
    Cmat=[[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(3)] for _ in range(3)]
    req(tr(mm(Cmat,A))==a(m(coef,tr(mm(Cmat,Π))),tr(mm(mm(Cmat,A),ms(eye(3),Π)))),'arbitrary-terminal-trace')
# Actual Gram projector for nonorthonormal independent columns.
U=[[(1,0),(1,0)],[(0,0),(1,0)],[(1,0),(0,0)]]
Ginv=[[(F(2,3),0),(-F(1,3),0)],[(-F(1,3),0),(F(2,3),0)]]
P=mm(mm(U,Ginv),ct(U))
req(mm(P,P)==P,'Gram-projector')
for _ in range(120):
    Cmat=[[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(3)] for _ in range(3)]
    req(tr(mm(Cmat,P))==tr(mm(mm(mm(Ginv,ct(U)),Cmat),U)),'Gram-trace')
# Exact Hilbert squared losses in a rational rotated orthogonal basis.
vs=lambda v,z:[m(x,z) for x in v]
va=lambda u,v:[a(x,y) for x,y in zip(u,v)]
vn=lambda u:sum(sq(x) for x in u)
cols=list(zip(*R))
for _ in range(500):
    b,c,d=[vs(vec,(rng.randint(-3,3),rng.randint(-3,3))) for vec in cols]
    r=F(rng.randrange(6),5); z=sc(ci(rng.randrange(4)),r)
    req((1-r*r)*vn(va(c,d))<=vn(va(va(b,c),d))-vn(va(b,vs(c,z))),'Hilbert-soft-loss')
    req(vn(va(vs(b,(-1,0)),vs(c,z)))<=vn(va(b,c)),'Hilbert-hard-soft')
print('PASS exact controls',sum(C.values()),dict(sorted(C.items())))
