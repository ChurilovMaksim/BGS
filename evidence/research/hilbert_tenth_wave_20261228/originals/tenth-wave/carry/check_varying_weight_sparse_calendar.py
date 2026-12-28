#!/usr/bin/env python3
"""Exact finite anchor stripe, mixed calendar and disjoint triple budget checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
import random


def anchors():
    rng=random.Random(1914);count=0
    for r in range(3,7):
        base=[257**i*(-1)**i for i in range(r)]
        for trial in range(25):
            v=[rng.choice([k for k in range(-23,24) if k]) for _ in range(r)]
            for w in (-4,-24):
                label=[x*w for x in v]
                s=sum(a*b for a,b in zip(base,label))
                assert s==w*sum(a*b for a,b in zip(base,v))
                for i in range(r):
                    for h in (-233,-4,-1,1,7,233):
                        other=label[:];other[i]+=h
                        assert sum(a*b for a,b in zip(base,other))==s+base[i]*h
                        count+=1
    print(f"Varying-weight anchors: {count} exact initial-stripe/independent-later-weight identities.")


def eye(n):return tuple(tuple(F(int(a==b)) for b in range(n)) for a in range(n))
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def pr(n,c):return tuple(tuple(F(int(i==j==c)) for j in range(n)) for i in range(n))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def kron(A,B):return tuple(tuple(A[i][j]*B[k][l] for j,l in product(range(len(A)),range(len(B)))) for i,k in product(range(len(A)),range(len(B))))
def tensor(xs):
    T=((F(1),),)
    for X in xs:T=kron(T,X)
    return T


def masks():
    # Generic rational finite instrument confirms exact algebra of mixed
    # weights/coarse/free projections (not a numerical native norm-gap test).
    Q=((F(3,5),F(-4,5)),(F(4,5),F(3,5)));coords=list(product(range(2),repeat=3));ix={x:j for j,x in enumerate(coords)};V=tensor([Q]*3)
    controls=0
    for d in (3,4):
        words=tuple(product(range(2),repeat=d));A={}
        for w in words:
            X=eye(2)
            for c in w:X=mm(pr(2,c),mm(Q,X))
            A[w]=X
        cs=[(1,257,257**2),(2,2,-1),(-1,4,4),(1,3,-2)][:d]
        for sets in [(set([0]),set([1]),set([2]),set(range(7)))[:d],(set([0]),set(range(7)),set([0,2,4]),set([1]))[:d],(set(range(7)),)*d]:
            for equal in (False,True):
                def good(row,t):return -sum(a*b for a,b in zip(cs[t],row))%7 in sets[t] and (not equal or row[0]==row[1])
                direct=F(0)
                for ws in product(words,repeat=3):
                    if not all(good(tuple(w[t] for w in ws),t) for t in range(d)):continue
                    X=eye(2)
                    for w in ws:X=mm(A[w],X)
                    direct+=tr(X)
                W=eye(8)
                for t in range(d):
                    W=tuple(row if good(c,t) else (F(0),)*8 for c,row in zip(coords,mm(V,W)))
                cyclic=sum(W[ix[x[1:]+x[:1]]][j] for j,x in enumerate(coords))
                assert cyclic==direct;controls+=1
    print(f"Mixed weight/coarse/free mask: {controls} exact rational cyclic tensor equalities incl narrowed projections.")


def budgets():
    rng=random.Random(191411);count=0
    for d in range(3,30):
        for _ in range(150):
            exact=[rng.randrange(2)==0 for j in range(d)]
            used=set();M=0
            for j in range(d-2):
                if all(exact[t] and t not in used for t in range(j,j+3)):
                    used.update(range(j,j+3));M+=1
            assert len(used)==3*M<=d
            q=F(rng.randrange(1,8),8);p=F(1)
            # one factor per good triple, and each left-over gate <=1
            for _ in range(M):p*=q*F(rng.randrange(0,6),5)
            for _ in range(d-3*M):p*=F(rng.randrange(0,6),5)
            assert p<=q**M;count+=1
    print(f"Sparse triple multiplication: {count} exact rational disjoint-window budget tests.")

if __name__=='__main__':anchors();masks();budgets()
