"""Exact Weyl symbol, split residues and finite 7-power Floquet variance."""
from collections import defaultdict
from fractions import Fraction as Q
def req(b):
    if not b:
        raise ArithmeticError
def cj(x): return x[0],-x[1]
def plus(x,y): return x[0]+y[0],x[1]+y[1]
def times(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def q(x): return (Q(x),Q(0))
def s(x): return (Q(0),Q(x))
def power2(z): return times(z,cj(z))[0]
def add(x,y):
    z=x.copy()
    for k,c in y.items():
        z[k]=plus(z.get(k,q(0)),c)
    return z
def mul(x,y):
    z={}
    for (a,b),c in x.items():
        for (u,v),d in y.items():
            k=(a+u,b+v)
            z[k]=plus(z.get(k,q(0)),times(c,d))
    return z
def scl(x,v):
    return {k:times(c,q(v)) for k,c in x.items()}
I={(0,0):q(1)}
def cos(b): return {(0,b):q(Q(1,2)),(0,-b):q(Q(1,2))}
sin={(0,1):s(Q(-1,2)),(0,-1):s(Q(1,2))}
r=mul(add(I,scl(cos(7),-1)),add(I,cos(1)))
rhalf={k:times(c,q((-1)**(abs(k[1])%2))) for k,c in r.items()}
mixed={(1,0):(Q(-3,10),Q(-2,5)),(-1,0):(Q(-3,10),Q(2,5))}
G=add(add(add(add(cos(7),scl(r,Q(1,10))),scl(mul(r,sin),Q(1,100))),scl(mul(rhalf,mixed),Q(1,100))),scl(I,Q(-1,10)))
G={k:times(c,q((-1)**(abs(k[0]*k[1])%2))) for k,c in G.items() if c!=q(0)}
req((0,0) not in G)
req(all(c==cj(G[-a,-b]) for (a,b),c in G.items()))
req(G[0,7][0]==Q(9,20))
def splitclass(a,b):
    v=7 if a%7==b%7==0 else 1
    a,b=a//v,b//v
    x,y=(a+3*b)%7,(a-3*b)%7
    req(x or y)
    color=lambda z: 1 if z in (1,2,4) else -1
    return v,a*a-2*b*b, bool(x), color(x if x else y)
S=defaultdict(lambda:q(0))
for k,c in G.items():
    u=splitclass(*k)
    S[u]=plus(S[u],c)
M=sum(v*power2(z) for (v,_,_,_),z in S.items())*Q(7,3)
if __name__ == '__main__':
    print('support',len(G),'orbit classes',len(S),'N tr(barA^2)=',M, '≈',float(M))
    for n in range(3,6):
        N=7**n
        T=3*N//7
        seen={}
        for a,b in G:
            v=(a%N,b%N)
            start=v
            orbit={v}
            while True:
                v=((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
                if v==start: break
                req(v not in orbit)
                orbit.add(v)
            seen[a,b]=orbit
            req(len(orbit)==T//splitclass(a,b)[0])
        for u in G:
            for v in G:
                req(((v[0]%N,v[1]%N) in seen[u])==(splitclass(*u)==splitclass(*v)))
        ent={}
        for u in G:
            t=splitclass(*u)[0]
            for v in seen[u]:
                ent[v]=plus(ent.get(v,q(0)),times(G[u],q(Q(t,T))))
        req(sum(power2(z) for z in ent.values())*N==M)
    print('three exact modular dimensions and orbit class variance checked')
    req(M==Q(79596181,12000000))
    req(Q(9,49)*M==Q(238788543,196000000))
    req(M-Q(1323,200)==Q(216181,12000000))
    print('exact curvature and split dominant variance constants checked')
