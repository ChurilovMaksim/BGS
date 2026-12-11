#!/usr/bin/env python3
"""Independent exact mixed-clock Ward phase check outside chronological seams."""
from random import Random
def check(q):
    if not q:raise ArithmeticError('mixed-clock Ward identity')
def predecessors(L,C):
    out=[(i-1)%L for i in range(L)]
    a=0
    for m in C:
        out[a]=a+m-1
        a+=m
    check(a==L)
    return out
def exponent(N,x,pred,ins):
    a=0;c=pow(2,-1,N);h=pow(8,-1,N)
    for i,edge in enumerate(ins):
        z=0
        for ell,k in edge:
            a+=k*(x[i]+z+c*ell);z+=ell
        p=x[i]+z;q=x[pred[i]]
        a-=h*(3*p*p-2*p*q+3*q*q)
    return a%N
def composition(L,rng):
    cut=[0]+sorted(rng.sample(range(1,L),rng.randrange(min(L,7))))+[L]
    return [b-a for a,b in zip(cut,cut[1:])]
def test(L,N,rng):
    p=predecessors(L,composition(L,rng));q=predecessors(L,composition(L,rng))
    J={a for i in range(L) for a in (i,p[i],q[i],(i-1)%L) if p[i]!=(i-1)%L or q[i]!=(i-1)%L}
    S=[i for i in range(L) if i not in J]
    X=[rng.randrange(N) for _ in range(L)];Y=[rng.randrange(N) for _ in range(L)]
    W=[];K=[]
    for _ in range(2):
        ins=[]
        for i in range(L):
            blocks=[]
            for _ in range(rng.randrange(4)):
                l=rng.choice((-1,0,1));hi=8 if l else 9
                blocks.append((l,rng.randrange(-hi,hi+1)))
            ins.append(blocks)
        (K if W else W).extend(ins)
    D=[x-y for x,y in zip(X,Y)]
    v=[-6*D[i]+D[i-1]+D[(i+1)%L] for i in range(L)]
    for sign,pred,ins in ((1,p,W),(-1,q,K)):
        for i,edge in enumerate(ins):
            for l,k in edge:
                v[i]+=sign*(4*k-3*l);v[pred[i]]+=sign*l
    a0=exponent(N,X,p,W)-exponent(N,Y,q,K)
    for _ in range(7):
        u=[rng.randrange(N) if i in S else 0 for i in range(L)]
        x=[a+4*b for a,b in zip(X,u)];y=[a+4*b for a,b in zip(Y,u)]
        check((exponent(N,x,p,W)-exponent(N,y,q,K)-a0-sum(x*y for x,y in zip(u,v)))%N==0)
    return len(S),len(J)
rng=Random(238813)
for N in (5,7,9,21,35):
    q=s=0
    for L in (5,7,12,23):
        for _ in range(140):
            a,b=test(L,N,rng);q+=a;s+=b
    print(N,q,s)
