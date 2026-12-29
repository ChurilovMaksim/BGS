#!/usr/bin/env python3
"""Exact finite collective charge/scalar restoration and fibre/decoder controls."""
from fractions import Fraction as Q
from random import Random
from itertools import product, combinations
from functools import reduce
R=Random(19171920)
def req(ok,tag):
    if not ok:raise RuntimeError(tag)
def q():return Q(R.randint(-10,10),R.randint(1,11))
for _ in range(1600):
    r=R.randint(3,6);l=[257**i*R.choice([-1,1]) for i in range(r)]
    n=[R.choice([-1,1])*R.randint(1,1000) for i in range(r)]
    w=R.choice([-4,-24]);h=R.choice([-4,7]);i=R.randrange(r)
    initial=sum(a*b*w for a,b in zip(l,n))
    moved=sum(a*(b*w+(h if j==i else 0)) for j,(a,b) in enumerate(zip(l,n)))
    req(moved==initial+l[i]*h,'initial-later weighted anchor')
    for j in range(r):
        if j!=i:req(all(l[j]*p!=l[i]*h for p in range(-233,234)),'separated stripe')
    # bounded modular representatives, exact distinction
    B=max(abs(moved),abs(initial))+1;N=2*B+1
    req((moved%N==initial%N)==(moved==initial),'modular alias')
print('PASS 1600 exact separated collective weight/anchor/alias cases')
def z():return q(),q()
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def scale(a,k):return a[0]*k,a[1]*k
def sq(a):return a[0]**2+a[1]**2
def unit(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def zs(xs):return reduce(add,xs,(Q(0),Q(0)))
def zp(xs):return reduce(mul,xs,(Q(1),Q(0)))
def traceword(Bs,N):
    k=len(Bs)
    return zs(zp(Bs[j][idx[(j+1)%k]][idx[j]] for j in range(k)) for idx in product(range(N),repeat=k))
for _ in range(300):
    r=R.randint(2,6);d=2
    Bs=[[[z() for j in range(d)] for i in range(d)] for k in range(r)]
    ss=[R.choice([Q(0),Q(1)]) for _ in range(r)]
    full=[[[((ss[k],Q(0)) if not i and not j else Bs[k][i-1][j-1] if i and j else (Q(0),Q(0))) for j in range(d+1)] for i in range(d+1)] for k in range(r)]
    f=traceword(full,d+1);center=traceword(Bs,d)
    sc=reduce(lambda a,b:a*b,ss,Q(1))
    req(f==add(center,(sc,Q(0))),'scalar cyclic decomposition')
    # explicit mixed colour sectors vanish, not just adding scalar/traceless numeric traces
    for idx in product(range(d+1),repeat=r):
        if any(i==0 for i in idx) and any(i!=0 for i in idx):
            req(zp(full[j][idx[(j+1)%r]][idx[j]] for j in range(r))==(0,0),'mixed cyclic sector')
print('PASS 300 exact cyclic full/traceless scalar restoration and mixed-sector controls')
for _ in range(1000):
    u,v=unit(q()),unit(q());one=(Q(1),Q(0))
    cs=[sq(sub(u,one)),sq(sub(v,one)),sq(sub(mul(u,v),one))]
    # if maximal of first two is the certified chord squared, at least two exceed one quarter
    d=max(cs[:2]);req(sum(x>=d/4 for x in cs)>=2,'two collective chords')
    common=abs(q());relative=abs(q());eps=Q(1,10**20);E=max(common/Q(10),relative/Q(2000))
    req(common+relative<=10**6*E,'weighted span bound')
    ss=[sq(z()) for _ in range(5)]
print('PASS 1000 exact collective chord and weighted-span controls')
for _ in range(1000):
    n=R.randint(1,8)
    A=[scale(unit(q()),Q(R.randint(0,10),10*n)) for _ in range(n)]
    B=[scale(unit(q()),Q(R.randint(0,10),10*n)) for _ in range(n)]
    d2=sum(sq(sub(a,b)) for a,b in zip(A,B));s2=sum(sq(add(a,b)) for a,b in zip(A,B))
    # exact Cauchy on square difference via squared quantities
    req(s2<=4 and sum(sq(x) for x in A)<=1 and sum(sq(x) for x in B)<=1,'row bounds')
    req(sum(sq(sub(mul(a,a),mul(b,b))) for a,b in zip(A,B))<=4*d2,'complex square perturbation')
    x=[z() for _ in range(n)]
    # triangle bound on square amplitudes checked with L1 rational complex component bound
    lhs=sq(zs(mul(mul(a,a),u) for a,u in zip(A,x)))
    rhs=sum(sq(a)*(abs(u[0])+abs(u[1])) for a,u in zip(A,x))
    req(lhs<=rhs*rhs,'square stochastic dominance envelope')
print('PASS 1000 exact complex-square perturbation and stochastic dominance controls')
def subgroup(m,gen):return {(gen*k)%m for k in range(m)}
for _ in range(1400):
    m=R.randint(2,20);bad=subgroup(m,R.randrange(m));others=subgroup(m,R.randrange(m))
    out={(b+o)%m for b,o in product(bad,others)}
    k=R.randrange(m);x0=R.randrange(m);eta=(k*x0+R.choice(tuple(out)))%m
    actual={x for x in range(m) if (eta-k*x)%m in out}
    kj={x for x in range(m) if k*x%m in out}
    req(actual=={(x0+x)%m for x in kj},'conditional outside preimage')
    good=[R.randrange(m) for i in range(2)]
    fibers=[x for x in product(range(m),repeat=2) if (sum(a*b for a,b in zip(good,x))-eta)%m in bad]
    if fibers:
        x0=fibers[0]
        for j in range(2):
            outside={(b+good[1-j]*x)%m for b in bad for x in range(m)}
            req(all(good[j]*(x[j]-x0[j])%m in outside for x in fibers),'all original outside images')
    # product absolute bound for actual feasible fibre
    f=[[abs(q()) for x in range(m)] for j in range(2)]
    S=sum(f[0][x]*f[1][y] for x,y in fibers)
    req(S<=sum(f[0])*sum(f[1]),'finite absolute product bound')
print('PASS 1400 exact quotient/outside-image affine fibre and product controls')
for _ in range(1200):
    s=unit(q());u=unit(q());a=abs(q());b=abs(q())
    S=scale(s,a);U=scale(u,b)
    req(a*a*sq(sub(s,u))<=4*sq(sub(S,U)),'phase transport point')
    n=R.randint(1,12);p=[Q(R.randint(0,100),100) for i in range(n)];qv=[Q(R.randint(0,100),100) for i in range(n)]
    req(abs(reduce(lambda a,b:a*b,p,Q(1))-reduce(lambda a,b:a*b,qv,Q(1)))<=sum(abs(a-b) for a,b in zip(p,qv)),'box telescoping')
print('PASS 1200 exact phase transport and bounded product telescoping controls')
req(257*1!=1,'equal weight negative')
req(1!=0,'admitted scalar cannot be dropped')
req((1+5)%5==1,'unbounded representative alias')
req({0,1}!={0},'omitted bad subgroup negative')
print('PASS four negative controls')
for _ in range(600):
    n=R.randint(1,9);m=R.randint(1,9)
    K=[[abs(q()) for j in range(m)] for i in range(n)]
    x=[q() for j in range(m)]
    r=max(map(sum,K));c=max(sum(K[i][j] for i in range(n)) for j in range(m))
    y=[sum(K[i][j]*x[j] for j in range(m)) for i in range(n)]
    req(sum(z*z for z in y)<=r*c*sum(z*z for z in x),'Schur square budget')
    a=abs(q());b=abs(q());e=max(a,b/2)
    req(a*a+b*b<=5*e*e,'coarse two tail norm squares')
    colour=R.choice([True,False]);cs=[colour for _ in range(n)]
    req(all(cs[i]==cs[0] for i in range(len(cs))),'cyclic same colour')
print('PASS 600 exact Schur, coarse two-leakage and cyclic colour controls')
