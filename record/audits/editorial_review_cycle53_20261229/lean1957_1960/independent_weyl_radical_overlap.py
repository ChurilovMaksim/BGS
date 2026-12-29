#!/usr/bin/env python3
"""Exact finite controls; no native asymptotic or transcendence claim."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter
from random import Random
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
    s=Z
    for x in xs:s=a(s,x)
    return s
def gp(xs):
    s=O
    for x in xs:s=m(s,x)
    return s
def ci(j):return (O,(0,1),(-1,0),(0,-1))[j%4]
def mm(A,B):return [[gs(m(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def diag(v):return [[x if i==j else Z for j in range(len(v))] for i,x in enumerate(v)]
def ms(A,B):return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(A,B)]
def tr(A):return gs(A[i][i] for i in range(len(A)))
rng=Random(1960)
# Modular wrap arithmetic and weighted finite matrix commutator.
for n in (3,5,9,41,81):
    md=lambda x:min(x%n,(-x)%n)
    for x in range(n):
        for l in (-4,-2,-1,0,1,2,4):
            req(abs(md(x+l)-md(x))<=abs(l),'wrapped-weight-shift')
for n in range(2,8):
    for _ in range(50):
        w=[(rng.randint(1,5),0) for j in range(n)]
        L=[[(rng.randint(-4,4),rng.randint(-4,4)) for j in range(n)] for i in range(n)]
        D=diag(w);A=ms(mm(D,L),mm(L,D))
        req(all(A[i][j]==m(sub(w[i],w[j]),L[i][j]) for i,j in product(range(n),repeat=2)),'weight-commutator')
        f=[(rng.randrange(-3,4),rng.randrange(-3,4)) for i in range(n)]
        K=rng.randrange(1,5);tail=[i for i in range(n) if w[i][0]>=K]
        req(K*K*sum(sq(f[i]) for i in tail)<=sum(sq(f[i])*w[i][0]**2 for i in range(n)),'weighted-tail')
        M=[[F(rng.randrange(5),7) for j in range(n)] for i in range(n)]
        x=[F(rng.randint(-4,4),9) for i in range(n)]
        cap=max(max(map(sum,M)),max(map(sum,zip(*M))))
        req(sum(sum(v*y for v,y in zip(row,x))**2 for row in M)<=cap**2*sum(y*y for y in x),'Schur-bound')
A=[[F(1),F(0)] for _ in range(2)]; x=[F(1),F(0)]
reject(sum(sum(v*y for v,y in zip(row,x))**2 for row in A)<=sum(y*y for y in x),'missing-column-cap')
reject(sum(1 for _ in range(4))==0,'trivial-character')
for k in (1,2,3):req(gs(ci(k*i) for i in range(4))==Z,'proper-Weyl-trace')
# Exact finite autocorrelations on synthetic normalized scalar arrays.
for _ in range(100):
    b=[(F(1,2),0),(F(-1,2),0),(F(1,2),0),(F(-1,2),0)]
    if rng.randrange(2):b=[m(x,(0,1)) for x in b]
    Cx=[gs(m(b[(i+v)%4],cj(b[i])) for i in range(4)) for v in range(4)]
    req(Cx[0]==O and Cx[2]==O,'radical-invariance')
    req(gs(Cx)==(sq(gs(b)),0),'coherent-displacement')
    # Choose independent checker with full bare intensity equal radical size.
    # b=(2,2,-1,0)/3 gives full=1, only v=0 required; outside terms nonzero but cancel.
    b2=[(F(2,3),0),(F(2,3),0),(F(-1,3),0),Z]
    Dv=[gs(m(b2[(i+v)%4],cj(b2[i])) for i in range(4)) for v in range(4)]
    req(Dv[0]==O and gs(Dv)==O and gs(Dv[1:])==Z,'outside-radical-zero')
    # Partition all four displacement scores by arbitrary geometric labels
    # and radical bit; retained outside cross is negative geometric outside.
    geo=[bool(rng.randrange(2)) for _ in range(4)];rad=[True,False,False,False]
    G=gs(Dv[i] for i in range(4) if geo[i]); GK=gs(Dv[i] for i in range(4) if geo[i] and rad[i])
    RR=gs(Dv[i] for i in range(4) if not geo[i] and not rad[i])
    req(RR==sub(GK,G),'retained-partition')
# Exact independent abstract basis coordinates illustrate only the
# evaluation bridge implication, not Lindemann–Weierstrass itself.
for n in range(1,9):
    for _ in range(30):
        coeff=[rng.randrange(-8,9) for i in range(n)]
        e=[tuple(int(i==j) for j in range(n)) for i in range(n)]
        evaluated=tuple(sum(x*v[j] for x,v in zip(coeff,e)) for j in range(n))
        if evaluated[1:]==(0,)*(n-1):req(sum(coeff)==evaluated[0],'constant-bridge')
        if sum(coeff)!=0:req(any(evaluated),'nonzero-bridge')
req(sum((1,1))!=0 and sum(a*b for a,b in zip((1,1),(1,-1)))==0,'negative:dependent-evaluation-family') # dependent scalar characters would allow cancellation
# Odd denominator clearing and exact even symplectic exponent.
for _ in range(1200):
    Nv=(rng.randint(-12,12),rng.randint(-12,12));n=(rng.randint(-12,12),rng.randint(-12,12));w=(2*rng.randint(-9,9),2*rng.randint(-9,9));N=2*rng.randrange(1,20)+1
    sig=lambda u,v:u[1]*v[0]-u[0]*v[1]
    req(sig(Nv,w)%2==0,'even-winding')
    req((2*sig(Nv,n)+N*sig(w,n)+sig(Nv,w))%2==0,'radical-exponent')
# Finite arc incidence, single-cut upper-bound algebra, synthetic ordered differences.
for n in range(2,21):
    weights=[F(rng.randint(0,8),9) for i in range(n)]
    for k in range(n+1):
        req(sum(weights[i] for center,i in product(range(n),repeat=2) if (i-center)%n<k)==k*sum(weights),'arc-incidence')
    for _ in range(60):
        d=[F(rng.randint(-9,9),7) for i in range(n)]
        lhs=sum((x-y)**2 for x in d for y in d)
        req(lhs==2*n*sum(x*x for x in d)-2*sum(d)**2,'isotropic-pair-energy')
        e=[x-sum(d)/n for x in d]
        req(sum((e[i]-e[j])**2 for i,j in product(range(n),repeat=2) if i!=j)/F(n*(n-1))==F(2,n-1)*sum(x*x for x in e),'centered-pair-covariance')
        b=F(rng.randrange(1,10),3);r=F(rng.randrange(1,20),4);β=F(rng.randrange(1,9),7)
        cap=r/(n*β**2)
        req(b**4/n<=cap*(b*β)**2*(b*b/r),'single-cut-budget')
# Actual noncommuting subset group products in Sym(3).
ps=list(permutations(range(3)));identity=(0,1,2)
def cp(a,b):return tuple(a[b[i]] for i in range(3))
def inv(a):return tuple(a.index(i) for i in range(3))
for _ in range(900):
    s=[rng.randrange(2) for j in range(6)];t=[rng.randrange(2) for j in s]
    u,v=rng.choice(ps),rng.choice(ps)
    act=lambda m0,g:[g if b else identity for b in m0]
    group=lambda U,V:[cp(a,b) for a,b in zip(U,V)]
    invs=lambda U:[inv(a) for a in U]
    S,T=act(s,u),act(t,v)
    comm=group(group(group(S,T),invs(S)),invs(T))
    req(comm==act([a&b for a,b in zip(s,t)],cp(cp(cp(u,v),inv(u)),inv(v))),'subset-commutator')
    req(group(S,invs(act([a&b for a,b in zip(s,t)],u)))==act([a and not b for a,b in zip(s,t)],u),'subset-difference')
    Fm=[[rng.randrange(2) for i in range(6)] for row in range(4)]
    atom=lambda i:tuple(f[i] for f in Fm)
    for i,j in product(range(6),repeat=2):
        if atom(i)!=atom(j):
            new=lambda k:atom(k)+(int(k in (i,j)),)
            req([k for k in range(6) if new(k)==new(i)]==[i],'cross-pair-singleton')
# Exact single commutator cyclic ratio construction and its closure.
for n in range(2,9):
    p=[(i+1)%n for i in range(n)]
    Cmat=[[O if i==p[j] else Z for j in range(n)] for i in range(n)]
    CmInv=[[O if i==p.index(j) else Z for j in range(n)] for i in range(n)]
    for _ in range(30):
        λ=[ci(rng.randrange(4)) for i in range(n-1)];λ.append(cj(gp(λ)))
        req(gp(λ)==O,'prefix-wrap')
        d=[O]
        for q in λ:d.append(m(d[-1],q))
        req(d[-1]==O,'prefix-closure')
        # choose d_j as prefix through lambda_j, so d_{-1}=d_{n-1}=1.
        ds=d[1:]
        D=diag(ds);Di=diag([cj(x) for x in ds])
        req(mm(mm(mm(D,Cmat),Di),CmInv)==diag(λ),'diagonal-cyclic-commutator')
reject(gp([(0,1),O])==O,'nonunit-determinant-wrap')
# Exact L1 normed-space model of sequential survival and a metric word.
for _ in range(250):
    n=5
    y=[F(rng.randrange(1,8),10) for j in range(n)];tot=sum(y);y=[v/tot for v in y];x=y[:]
    e=F(0)
    for k in range(6):
        p=list(range(n));rng.shuffle(p)
        y=[y[p[j]] for j in range(n)];x=[x[p[j]] for j in range(n)]
        mask=[bool(rng.randrange(2)) for j in range(n)]
        e+=sum(y[j] for j in range(n) if not mask[j])
        x=[x[j] if mask[j] else F(0) for j in range(n)]
        req(sum(abs(u-v) for u,v in zip(x,y))<=e,'sequential-survival')
        req(sum(map(abs,x))>=1-e,'retained-state')
    y=[F(rng.randrange(-6,7),10) for j in range(n)];x=y[:];steps=[]
    for k in range(5):
        p=list(range(n));rng.shuffle(p);steps.append(p)
    e=max(sum(abs(x[p[j]]-x[j]) for j in range(n)) for p in steps)
    for p in reversed(steps):y=[y[p[j]] for j in range(n)]
    req(sum(abs(u-v) for u,v in zip(x,y))<=len(steps)*e,'isometry-word')
print('PASS exact controls' ,sum(C.values()),dict(sorted(C.items())))
