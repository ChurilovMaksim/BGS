#!/usr/bin/env python3
"""Finite exact checks for separated stripes, r-shore tensor masks, and the
coarse-window obstruction's error arithmetic; not a native asymptotic fit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import factorial,prod


def stripe_selection():
    controls=0
    for r in range(3,7):
        lam=[257**i for i in range(r)]
        assert sum(lam)<=2*10**12
        for i,j in product(range(r),repeat=2):
            if i==j:continue
            assert not ({lam[i]*k for k in range(-233,234) if k}&{lam[j]*k for k in range(-233,234) if k})
            controls+=1
        for i,wi in enumerate(lam):
            for weights in (lam,[(-1)**j*w for j,w in enumerate(lam)]):
                mixed=[(j,a,b) for j,w in enumerate(weights) for a,b in product(range(-1,2),range(-9,10)) if w*(3*a-4*b)==7*weights[i]]
                p1=[(j,a,b) for j,w in enumerate(weights) for a,b in product(range(-1,2),range(-9,10)) if w*(3*a-4*b)==-4*weights[i]]
                p2=[(j,a,b) for j,w in enumerate(weights) for a,b in product(range(-1,2),range(-9,10)) if w*(17*a-24*b)==-4*weights[i]]
                assert mixed==[(i,1,-1)] and p1==[(i,0,1)] and not p2
                controls+=3
    print(f"Separated native stripe controls: {controls} exact noncollision/solo-source tests, 3..6 shores incl signed weights.")


def eye(n):return tuple(tuple(F(int(i==j)) for j in range(n)) for i in range(n))
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def pr(n,c):return tuple(tuple(F(int(i==j==c)) for j in range(n)) for i in range(n))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def kron(A,B):return tuple(tuple(A[i][j]*B[k][l] for j,l in product(range(len(A)),range(len(B)))) for i,k in product(range(len(A)),range(len(B))))
def tensor(xs):
    A=((F(1),),)
    for X in xs:A=kron(A,X)
    return A

def partitions(n):
    if n==0:yield ()
    else:
        for p in partitions(n-1):
            yield p+((n-1,),)
            for j in range(len(p)):yield p[:j]+(p[j]+(n-1,),)+p[j+1:]

def mu(p):return prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in p)


def tensor_masks():
    Q=((F(3,5),F(-4,5)),(F(4,5),F(3,5)));n=2;ct=distinct=0
    for r in (3,4):
        N=7;lam=[257**i for i in range(r)];coords=list(product(range(n),repeat=r));lookup={x:j for j,x in enumerate(coords)}
        V=tensor([Q]*r);R=len(coords)
        for d in (1,2):
            words=list(product(range(n),repeat=d));A={}
            for w in words:
                J=eye(n)
                for c in w:J=mm(pr(n,c),mm(Q,J))
                A[w]=J
            cal=[tuple(0 for _ in range(d)),tuple((i+1)%N for i in range(d))]
            for a in cal:
                def good(ws):return all(-sum(lam[i]*ws[i][t] for i in range(r))%N==a[t] for t in range(d))
                allseq=[]
                for ws in product(words,repeat=r):
                    if good(ws):
                        T=eye(n)
                        for w in ws:T=mm(A[w],T)
                        allseq.append((ws,tr(T)))
                want=sum(w for ws,w in allseq if len(set(ws))==r);val=0
                for p in partitions(r):
                    direct=sum(w for ws,w in allseq if all(len({ws[j] for j in B})==1 for B in p))
                    W=eye(R)
                    for aa in a:
                        X=mm(V,W)
                        # exact subprojection onto phase relation and equality constraints
                        allowed=[(-sum(lam[i]*c[i] for i in range(r))%N==aa and all(len({c[j] for j in B})==1 for B in p)) for c in coords]
                        W=tuple(row if permitted else (F(0),)*R for row,permitted in zip(X,allowed))
                    cyclic=sum(W[lookup[x[1:]+x[:1]]][j] for j,x in enumerate(coords))
                    assert cyclic==direct
                    val+=mu(p)*cyclic;ct+=1
                assert val==want;distinct+=1
    print(f"Multishore subprojections: {ct} exact cyclic tensor equality masks, {distinct} full distinct Möbius sums.")


def cyclic_obstruction():
    # The permutation tensor coefficient on r distinct basis indices is all
    # offdiagonal, so each local scalar-orthogonal projection fixes it.
    checked=0
    for r in (2,3,4,5,6):
        idx=tuple(range(r));row=idx[1:]+idx[:1]
        assert all(a!=b for a,b in zip(row,idx))
        # Pairwise commutation with arbitrary same-operator tensor powers is
        # scalar product invariance under the same cyclic permutation.
        for a,b in product(product(range(-1,2),repeat=r),repeat=2):
            left=prod(x*y for x,y in zip(a,b));right=prod(x*y for x,y in zip(a[1:]+a[:1],b[1:]+b[:1]))
            assert left==right;checked+=1
            if checked>50000:break
        if checked>50000:break
    print(f"Equal-weight cyclic obstruction algebra: {checked} exact equal-product controls and all-offdiagonal cycle witness.")


def coarse_arithmetic():
    # Pure algebra of sequential losses, with no simulation of asymptotic native spreading.
    count=0
    for n in range(1,100):
        e=F(1,n)
        for a,b in product(range(5),repeat=2):
            l1=e*a/4;l2=e*b/2
            assert l1*l1+l2*l2<=5*e*e;count+=1
    print(f"Coarse sequential loss bound: {count} exact rational budget tests.")

if __name__=='__main__':stripe_selection();tensor_masks();cyclic_obstruction();coarse_arithmetic()
