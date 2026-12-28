#!/usr/bin/env python3
"""Exact Gaussian-rational soft factors, losses and signed pattern polynomials.
Finite algebra fixtures only; the true native gap is a mathematical input."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product,combinations
import random

z=(F(0),F(0));one=(F(1),F(0))
def Z(a,b=0):return (F(a),F(b))
def ad(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mu(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return (a[0],-a[1])
def sq(a):return a[0]*a[0]+a[1]*a[1]
def gp(a,n):
    out=one
    for _ in range(n):out=mu(out,a)
    return out

def gs(xs):
    out=z
    for x in xs:out=ad(out,x)
    return out

def eye(n):return tuple(tuple(one if i==j else z for j in range(n)) for i in range(n))
def zero(n):return tuple(tuple(z for _ in range(n)) for _ in range(n))
def ma(A,B):return tuple(tuple(ad(a,b) for a,b in zip(x,y)) for x,y in zip(A,B))
def ms(A,B):return tuple(tuple(sub(a,b) for a,b in zip(x,y)) for x,y in zip(A,B))
def sm(c,A):return tuple(tuple(mu(c,x) for x in row) for row in A)
def mm(A,B):return tuple(tuple(gs(mu(a,b) for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,x):return tuple(gs(mu(a,b) for a,b in zip(row,x)) for row in A)
def adj(A):return tuple(tuple(cj(a) for a in row) for row in zip(*A))
def trace(A):return gs(A[j][j] for j in range(len(A)))
def kron(A,B):return tuple(tuple(mu(A[i][j],B[k][l]) for j,l in product(range(len(A)),range(len(B)))) for i,k in product(range(len(A)),range(len(B))))
def ten(xs):
    a=((one,),)
    for X in xs:a=kron(a,X)
    return a

def pr(n,t):return tuple(tuple(one if i==j==t else z for j in range(n)) for i in range(n))
def rot(n,a,b):
    Q=[list(row) for row in eye(n)];Q[a][a]=Q[b][b]=Z(F(3,5));Q[a][b]=Z(F(-4,5));Q[b][a]=Z(F(4,5));return tuple(map(tuple,Q))
def diag(xs):return tuple(tuple(a if i==j else z for j in range(len(xs))) for i,a in enumerate(xs))
def pmat(A,d):
    out=eye(len(A))
    for _ in range(d):out=mm(A,out)
    return out

def fixture():
    n=3;Q=mm(rot(n,0,1),rot(n,1,2));assert mm(Q,adj(Q))==eye(n)
    assert max(sq(a) for row in Q for a in row)<1
    return n,Q,[pr(n,c) for c in range(n)]


def factors():
    n,Q,P=fixture();rng=random.Random(1937);ct=losses=0
    for eps in ((1,),(1,-1),(1,1,-1)):
        s=len(eps);V=ten([Q]*s);N=len(V);labels=list(product(range(n),repeat=s));R0=0
        for h in (0,1,2):
            for zz in (Z(0),Z(F(1,2),F(1,3)),Z(F(3,5),F(4,5))):
                # projector sum indexed by c; only identically signed tuples retained
                pos={tuple((a*c)%n for a in eps):c for c in range(n)}
                M=diag([one if x==(0,)*s else gp(zz,h) if x in pos else z for x in labels]);T=mm(M,V)
                for d in (1,2,3):
                    # exact original w-history matrices and signed class tensor sum
                    A={}
                    for w in product(range(n),repeat=d):
                        b=eye(n)
                        for c in w:b=mm(P[c],mm(Q,b))
                        A[w]=b
                    B=zero(N)
                    for w in A:
                        if not any(w):continue
                        ww=ten([A[tuple(a*c%n for c in w)] for a in eps]);B=ma(B,sm(gp(zz,h*sum(c!=0 for c in w)),ww))
                    direct=ms(pmat(T,d),ten([A[(0,)*d]]*s));assert B==direct;ct+=1
                if h:
                    r2=sq(zz);kap2=sq(Q[0][0]);assert kap2<1
                    for j in range(7):
                        x=tuple(Z(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(N));x1=mv(T,x);x2=mv(T,x1)
                        norm=lambda x:sum(sq(a) for a in x)
                        assert norm(x)-norm(x2)>=(1-r2)*(1-kap2)*norm(x)/3;losses+=1
    print(f"Exact complex weighted-class factorization: {ct} tensor identities incl signs/zero subtraction, {losses} rational two-step loss controls.")


def inclusion():
    n,Q,P=fixture();d=2;words=list(product(range(n),repeat=d));words=[w for w in words if any(w)];A={}
    for w in words:
        B=eye(n)
        for c in w:B=mm(P[c],mm(Q,B))
        A[w]=B
    def equiv(a,b,sg):return a==tuple((sg*x)%n for x in b)
    ct=0;bad=0
    for k in (2,3):
        events=[(i,j,sg) for i,j in combinations(range(k),2) for sg in (-1,1)]
        tuples=[]
        for ws in product(words,repeat=k):
            B=eye(n)
            for w in ws:B=mm(A[w],B)
            bits=tuple(equiv(ws[i],ws[j],sg) for i,j,sg in events)
            tuples.append((ws,trace(B),bits))
        direct=[z]*(d+1);ie=[z]*(d+1)
        for ws,v,bits in tuples:
            h=sum(c!=0 for c in ws[0])
            if not any(bits):direct[h]=ad(direct[h],v)
        for cfg in product((False,True),repeat=len(events)):
            sign=(-1)**sum(cfg);nmatch=0
            for ws,v,bits in tuples:
                if all(not e or b for e,b in zip(cfg,bits)):
                    h=sum(c!=0 for c in ws[0]);ie[h]=ad(ie[h],mu(Z(sign),v));nmatch+=1
            bad+=int(nmatch==0)
        assert direct==ie;ct+=len(direct)
    print(f"Signed-distinct activity coefficients: {ct} exact inclusion-exclusion coefficient identities; {bad} inconsistent/nonexistent intersections discarded.")

if __name__=='__main__':factors();inclusion()
