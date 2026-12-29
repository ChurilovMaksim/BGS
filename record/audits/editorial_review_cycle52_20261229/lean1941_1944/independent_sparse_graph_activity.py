#!/usr/bin/env python3
"""Independent exact controls, including odd composite fibres, noncommuting activity."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
from random import Random
from math import gcd
C=Counter()
def req(p,label):
    if not p:raise ArithmeticError(label)
    C[label]+=1
def reject(p,label):req(not p,'negative:'+label)
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gs(a,c):return (a[0]*c,a[1]*c)
def gz(xs):
    t=(0,0)
    for x in xs:t=ga(t,x)
    return t
def gp(xs):
    t=(1,0)
    for x in xs:t=gm(t,x)
    return t
def ci(j):return ((1,0),(0,1),(-1,0),(0,-1))[j%4]
# Nonuniform exact probability Fourier calculation at a composite modulus,
# including non-surjective maps and deterministic background targets.
for aa in product(range(4),repeat=2):
    for ep in product((F(0),F(1,3),F(2,3),F(1)),repeat=2):
        bg=(1,2)
        laws=[[ep[j]/4+(1-ep[j])*(x==bg[j]) for x in range(4)] for j in range(2)]
        trans=lambda c,j:gz(gs(ci(-c*x),laws[j][x]) for x in range(4))
        for t in range(4):
            direct=sum(laws[0][x]*laws[1][y] for x,y in product(range(4),repeat=2) if (aa[0]*x+aa[1]*y)%4==t)
            expr=gs(gz(gp([ci(k*t),trans(k*aa[0]%4,0),trans(k*aa[1]%4,1)]) for k in range(4)),F(1,4))
            req(expr==(direct,0),'weighted-Fourier')
            if t==(aa[0]*bg[0]+aa[1]*bg[1])%4:req(direct>=F(1,4),'background-probability')
reject(F(1,4)==sum(F(x==1)*F(y==2) for x,y in product(range(4),repeat=2) if (2*x)%4==1),'rare-fibre-not-uniform') # deterministic law at unattained target
# Exact complex entries: native exterior factorization algebra only
rng=Random(312)
for n in (2,3,4,5):
    for _ in range(12):
        U=[[(rng.randrange(-3,4),rng.randrange(-3,4)) for j in range(n)] for i in range(n)]
        V=[[(x,-y) for x,y in row] for row in U]
        p=list(range(n));q=p[:];rng.shuffle(p);rng.shuffle(q)
        ass=list(product(range(n),repeat=3))
        emb=lambda p,i:((i[0],i[1]),(p[i[0]],i[2]))
        req(len({emb(p,i) for i in ass})==n**3,'graph-embedding')
        for a in ass:
            req(q[p.index(p[a[0]])]==q[a[0]],'relative-permutation')
            for b in ass[::max(1,n**2)]:
                xa,xb=emb(q,a);ya,yb=emb(p,b)
                direct=gm(gm(U[xa[0]][ya[0]],V[xa[1]][ya[1]]),gm(U[xb[0]][yb[0]],V[xb[1]][yb[1]]))
                out=gm(gm(U[a[0]][b[0]],U[q[a[0]]][p[b[0]]]),gm(V[a[1]][b[1]],V[a[2]][b[2]]))
                req(out==direct,'endpoint-graph-complex')
# Explicit signed equality + zero events, weighted inclusion-exclusion.
for words in product(range(5),repeat=3):
    ev=[w==0 for w in words]+[words[i]==s*words[j]%5 for i,j in combinations(range(3),2) for s in (1,-1)]
    w=(1+words[0]-words[1],words[2]-words[0])
    coeff=sum((-1)**len(t) for k in range(len(ev)+1) for t in combinations(range(len(ev)),k) if all(ev[i] for i in t))
    req(gs(w,coeff)==(w if not any(ev) else (0,0)),'signed-augmented-IE')
# Actual derangement offset congruence has unit coefficient for odd composite
# moduli; complete all possible missing values on selected free-coordinate assignments.
for r in (2,3,4,5):
    for pi in permutations(range(r)):
        if any(i==pi[i] for i in range(r)):continue
        for i,j in combinations(range(r),2):
            a=[int(k==pi[i])-int(k==i)-int(k==pi[j])+int(k==j) for k in range(r)]
            for n in (3,5,9,15):
                k=next(k for k,c in enumerate(a) if gcd(c,n)==1)
                req(abs(a[k]) in (1,2),'unit-coordinate')
                for _ in range(4):
                    x=[rng.randrange(n) for _ in range(r)]
                    b=sum(a[l]*x[l] for l in range(r) if l!=k)
                    eq=[]
                    for z in range(n):
                        x[k]=z
                        offsets=[(x[pi[l]]-x[l])%n for l in range(r)]
                        req(sum(offsets)%n==0,'total-zero')
                        req((offsets[i]-offsets[j])%n==sum(c*y for c,y in zip(a,x))%n,'offset-form')
                        if (a[k]*z+b)%n==0:eq.append(z)
                    req(len(eq)==1,'unique-completion')
reject(sum((2*z)%4==0 for z in range(4))==1,'even-modulus')
# Noncommutative integer-matrix activity coefficients, independent direct
# words enumeration; complex i possible through Gaussian-pair matrices.
def mz():
    return [[(0,0)]*2 for _ in range(2)]
def mi():
    return [[(1,0),(0,0)],[(0,0),(1,0)]]
def ma(a,b):
    return [[ga(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def mm(a,b):
    return [[gz(gm(x,y) for x,y in zip(r,col)) for col in zip(*b)] for r in a]
def ms(a,z):return [[gm(x,z) for x in r] for r in a]
def mp(a,d):
    b=mi()
    for _ in range(d):b=mm(a,b)
    return b
for _ in range(35):
    A=[[(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(2)] for i in range(2)]
    B=[[(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(2)] for i in range(2)]
    for d in range(7):
        coef=[mz() for _ in range(d+1)]
        for bits in product((0,1),repeat=d):
            W=mi()
            for b in bits:W=mm(B if b else A,W)
            coef[sum(bits)]=ma(coef[sum(bits)],W)
        req(coef[0]==mp(A,d),'zero-activity')
        for z in ((0,0),(1,0),(0,1),(2,-1)):
            val=mz()
            for j,c in enumerate(coef):val=ma(val,ms(c,gp([z]*j)))
            req(val==mp(ma(A,ms(B,z)),d),'activity-polynomial')
        if d==2 and mm(A,B)!=mm(B,A):reject(coef[1]==ms(mm(A,B),(2,0)),'commutative-binomial')
print('PASS exact controls',sum(C.values()),dict(sorted(C.items())))
