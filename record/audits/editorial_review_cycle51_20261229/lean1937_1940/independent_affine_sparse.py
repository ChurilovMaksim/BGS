#!/usr/bin/env python3
"""Independent exact finite controls. No floating or dynamic-map claims."""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter
C=Counter()
def req(p, label):
    if not p: raise ArithmeticError(label)
    C[label]+=1
def reject(p,label):
    req(not p,'negative:'+label)
def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def det(a):
    if not a:return F(1)
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))
def inv(m):
    a=[list(r)+e for r,e in zip(m,eye(len(m)))]
    for j in range(len(m)):
        i=next((i for i in range(j,len(m)) if a[i][j]),None)
        if i is None: raise ZeroDivisionError
        a[j],a[i]=a[i],a[j]
        z=a[j][j];a[j]=[x/z for x in a[j]]
        for i in range(len(m)):
            if i!=j:
                z=a[i][j];a[i]=[u-z*v for u,v in zip(a[i],a[j])]
    return [r[len(m):] for r in a]
rng=Random(916)
for _ in range(600):
    n,m=rng.randrange(1,4),rng.randrange(1,3)
    mat=lambda n,m:[[F(rng.randint(-4,4)) for _ in range(m)] for _ in range(n)]
    A,B,D,E=mat(n,n),mat(n,m),mat(m,m),mat(m,n)
    full=[a+b for a,b in zip(A,B)]+[e+d for e,d in zip(E,D)]
    try: mi=inv(full);ai=inv(A)
    except ZeroDivisionError: continue
    H=[r[n:] for r in mi[n:]]
    S=sub(D,mm(mm(E,ai),B))
    req(mm(S,H)==eye(m),'Schur-inverse')
    req(det(full)*det(H)==det(A),'Jacobi')
    if m>1 and H[0][0]!=H[0][1]:
        bad=[r[:] for r in H];bad[0][0],bad[0][1]=bad[0][1],bad[0][0]
        reject(mm(S,bad)==eye(m),'collision-block')
# finite odd-module full signed words
for n in (3,5,9,15):
    for word in product(range(n),repeat=2):
        for bs in product((0,1),repeat=4):
            w=word
            for b in reversed(bs): w=tuple((-x if b else x)%n for x in w)
            req(w==tuple((-x if sum(bs)%2 else x)%n for x in word),'signed-path')
            if sum(bs)%2 and w==word:req(word==(0,0),'negative-cycle')
req((1,)==tuple(-x%2 for x in (1,)) and (1,)!=(0,),'odd-modulus-required')
# Explicit composite Fourier fibre: i^j with exact Gaussian integer components
def ci(j):return ((1,0),(0,1),(-1,0),(0,-1))[j%4]
for a,b,t in product(range(4),repeat=3):
    image={(a*x+b*y)%4 for x,y in product(range(4),repeat=2)}
    if len(image)!=4:continue
    Fv=lambda x,y: (x+2*y, 3*x-y)
    sums=[0,0]; fibre=[0,0]; counts=Counter()
    for x,y in product(range(4),repeat=2):
        z=(a*x+b*y)%4;counts[z]+=1
        r,i=Fv(x,y)
        if z==t:fibre[0]+=r;fibre[1]+=i
        for j in range(4):
            u,v=ci(j*(t-z));sums[0]+=u*r-v*i;sums[1]+=u*i+v*r
    req(sums==[4*x for x in fibre],'composite-fibre-Fourier')
    req(len(set(counts.values()))==1,'equal-fibre')
    for j in range(1,4):req(any(j*z%4 for z in image),'transpose-injectivity')
reject(len({(2*x)%4 for x in range(4)})==4,'non-surjective')
# Exact sparse minorization loss, arbitrary complement ratio. Finite Bernoulli
# PGF algebra uses integer exp(t) surrogate (nonanalytic envelope Lean-only).
for j,k,l in product(range(9),repeat=3):
    e,d,c=F(j,8),F(k,8),F(l,8)
    if c<=d:
        req(e*(2-e)*d<=d-(1-e)**2*c,'soft-loss')
for ps in product((F(0),F(1,3),F(2,3),F(1)),repeat=4):
    for z in (F(1,2),F(1),F(2),F(3)):
        val=F(0)
        for bits in product((0,1),repeat=4):
            w=F(1)
            for p,b in zip(ps,bits):w*=p if b else 1-p
            val+=w*z**sum(bits)
        rhs=F(1)
        for p in ps:rhs*=1-p+p*z
        req(val==rhs,'Bernoulli-PGF')
for j in range(8):
    delta=F(j,8);M=F(5)
    for k,l in product(range(-5,6),repeat=2):
        a=M*(1-delta)*F(k,5);b=M*delta*F(l,5)
        req(abs(a/(1-delta)-(a+b))<=2*M*delta/(1-delta),'conditioned-tail')
reject(F(3,2)*(2-F(3,2))>=F(3,2),'missing-minorization-assumption')
print('PASS exact controls',sum(C.values()),dict(sorted(C.items())))
