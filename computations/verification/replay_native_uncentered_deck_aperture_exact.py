"""Finite exact replay for the uncentered cyclic winding aperture."""
from fractions import Fraction as Q
from itertools import product

A=((3,2),(4,3))
I=((1,0),(0,1))
def ck(b):
    if not b:
        raise RuntimeError("Uncentered winding identity failed")
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def sc(k,a): return tuple(k*x for x in a)
def mv(M,x): return tuple(sum(u*v for u,v in zip(row,x)) for row in M)
def mm(M,T): return tuple(tuple(mv(M,c)[i] for c in zip(*T)) for i in range(2))
def solve(M,v):
    (a,b),(c,d)=M
    p,q=v
    D=a*d-b*c
    return (Q(d*p-b*q,D),Q(a*q-c*p,D))
def rnd(x): return (x+Q(1,2))//1
def ctr(a): return tuple(x-rnd(x) for x in a)
def integ(a): return all(Q(x).denominator==1 for x in a)
def inf(a): return max(map(abs,a))
def om(x,y): return x[0]*y[1]-x[1]*y[0]
def sg(w,k,N): return (N*k[0]*k[1]+om(w,k))%2

cases=edges=projected=nontrivial_gauge=missed_by_old=0
for m,N,k0,k1,j0 in product(
    (12,18,24,40,64),(3121,16807,19683,65521),
    (-3,-1,0,1,3),(-3,-1,0,1,3),(0,1,2,3)):
    if k0==k1==0: continue
    P=[I]
    for _ in range(m): P.append(mm(A,P[-1]))
    D=tuple(sub(x,y) for x,y in zip(P[-1],I))
    a0=ctr(solve(D,mv(P[m//2],(k0,k1))))
    a0=ctr(mv(P[j0],a0))
    k=mv(D,a0)
    ck(integ(k) and a0!=(0,0))
    bare=[ctr(mv(T,a0)) for T in P]
    w=[add(tuple(rnd(x) for x in sc(N,mv(T,a0))),
           ((7*j%m)%3-1,(11*j%m)%3-1)) for j,T in enumerate(P)]
    r=[sub(wj,sc(N,mv(T,a0))) for j,(wj,T) in enumerate(zip(w,P))]
    c=[sc(N,sub(b,mv(T,a0))) for b,T in zip(bare,P)]
    ell=[add(x,y) for x,y in zip(w,c)]
    ck(bare[0]==bare[-1] and r[0]==r[-1] and ell[0]==ell[-1])
    ck(sub(w[-1],w[0])==sc(N,k) and c[-1]==sc(-N,k))
    dig=[sub(bare[j+1],mv(A,bare[j])) for j in range(m)]
    J=28
    for j in range(m):
        u=sub(w[j+1],mv(A,w[j]))
        ck(integ(u) and inf(u)<J and integ(dig[j]))
        ck(r[j+1]==add(mv(A,r[j]),u))
        ck(c[j+1]==add(mv(A,c[j]),sc(N,dig[j])))
        ck(ell[j+1]==add(add(mv(A,ell[j]),u),sc(N,dig[j])))
        ck(ell[j]==add(sc(N,bare[j]),r[j]) and integ(sc(Q(1,N),c[j])))
        edges+=1
        if not all(dig[t%m]==(0,0) for t in range(j-3,j+4)): continue
        ck(inf(ell[j])<=Q(N,32) and inf(ell[j+1])<=Q(N,32))
        gauge=sc(Q(1,N),c[j]); gauge_end=sc(Q(1,N),c[j+1])
        ck(gauge_end==mv(A,gauge))
        ck((sg(w[j],gauge,N)+sg(w[j+1],gauge_end,N))%2==om(u,gauge_end)%2)
        ck(ell[j+1]==add(mv(A,ell[j]),u))
        nontrivial_gauge+=gauge!=(0,0)
        missed_by_old+=inf(sc(N,bare[j]))>Q(1,2)
        projected+=1
    cases+=1
ck(cases==1920 and edges==60672 and projected>1000 and nontrivial_gauge>0 and missed_by_old>0)
print(f"uncentered cycles={cases} edges={edges} aperture={projected} nontrivial gauges={nontrivial_gauge} not centered after scaling={missed_by_old}")
