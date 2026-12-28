#!/usr/bin/env python3
"""Finite exact algebra controls: phase-robust ratios/monitors, position separation,
relative-history tensor expansion and distinct partition masks. Not an analytic
W6 norm-gap simulation (the native semiclassical proof is separate)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
import random

z=(F(0),F(0));one=(F(1),F(0));i4=(z,one)

def Z(x,y=0): return (F(x),F(y))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def cj(a):return (a[0],-a[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sq(a):return a[0]*a[0]+a[1]*a[1]
def scale(c,a):return (c*a[0],c*a[1])
def gp(a,n):
    out=one
    for _ in range(n):out=mul(out,a)
    return out

def gs(xs):
    ans=z
    for x in xs:ans=add(ans,x)
    return ans


def eye(n):return tuple(tuple(one if a==b else z for b in range(n)) for a in range(n))
def zeros(n):return tuple(tuple(z for _ in range(n)) for _ in range(n))
def ma(A,B):return tuple(tuple(add(a,b) for a,b in zip(p,q)) for p,q in zip(A,B))
def ms(A,B):return tuple(tuple(sub(a,b) for a,b in zip(p,q)) for p,q in zip(A,B))
def sm(c,A):return tuple(tuple(mul(c,a) for a in p) for p in A)
def mm(A,B):return tuple(tuple(gs(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def adj(A):return tuple(tuple(cj(a) for a in row) for row in zip(*A))
def hs(A):return sum(sq(x) for row in A for x in row)
def tr(A):return gs(A[j][j] for j in range(len(A)))
def kron(A,B):return tuple(tuple(mul(A[a][c],B[b][d]) for c,d in product(range(len(A)),range(len(B)))) for a,b in product(range(len(A)),range(len(B))))
def proj(n,idx):return tuple(tuple(one if a==b==idx else z for b in range(n)) for a in range(n))
def rot(n,a,b):
    Q=[list(row) for row in eye(n)];Q[a][a]=Q[b][b]=Z(F(3,5));Q[a][b]=Z(F(-4,5));Q[b][a]=Z(F(4,5));return tuple(map(tuple,Q))
def mat_sum(xs,n):
    out=zeros(n)
    for X in xs:out=ma(out,X)
    return out


def point(t):return (F(1-t*t,1+t*t),F(2*t,1+t*t))
def position():
    rng=random.Random(1912);r=Z(F(99,101),F(20,101));ri=cj(r)
    assert sq(r)==1 and 2*gp(ri,7)[0]<1 and abs(gp(ri,2)[1])==F(3960,10201)
    pts=[point(F(a,b)) for a in range(-9,10) for b in (1,3,7)]+[Z(-1)]
    count=0;worst=F(0)
    for k in range(1200):
        x,y=rng.choice(pts),rng.choice(pts)
        if k%4==0:xp,yp=mul(r,y),mul(ri,x) # exact swapped H1
        elif k%4==1:y=neg(mul(ri,x));xp,yp=neg(x),neg(y) # H1,H2 collision
        elif k%4==2:xp,yp=mul(x,point(F(1,10000))),mul(y,point(F(-1,20000))) # close
        else:xp,yp=rng.choice(pts),rng.choice(pts)
        assert all(sq(a)==1 for a in (x,y,xp,yp))
        ds=[sub(add(x,mul(r,y)),add(xp,mul(r,yp))),sub(sub(gp(x,2),gp(y,2)),sub(gp(xp,2),gp(yp,2))),sub(add(gp(x,7),gp(y,7)),add(gp(xp,7),gp(yp,7)))]
        rhs=max(map(sq,ds));lhs=max(sq(sub(x,xp)),sq(sub(y,yp)))
        assert lhs<=1001**2*rhs
        if rhs:worst=max(worst,lhs/rhs)
        count+=1
    # Classical gradients: a,b real. Test no bare/product field needed.
    deriv=0
    for p in pts:
        for a,b in product(range(-7,8),repeat=2):
            v1=add(Z(a),scale(b,mul(r,p)));v2=sub(Z(a),scale(b,gp(p,2)))
            assert max(a*a,b*b)<=101**2*max(sq(v1),sq(v2));deriv+=1
    print(f"Joint position: {count} exact circle-pair checks incl swap/antipodal/near, {deriv} exact real-gradient tests.")


def ratios():
    phases=(one,Z(0,1),Z(-1),Z(0,-1));n=4;count=0
    D=tuple(tuple(phases[a] if a==b else z for b in range(n)) for a in range(n))
    # D_j is exact unitary, anchor its diagonal stripe (invertible).
    for a,b in ((0,1),(0,2),(0,3),(1,3)):
        U=rot(n,a,b);assert mm(U,adj(U))==eye(n)
        E=tuple(tuple(U[i][j] if i==j else z for j in range(n)) for i in range(n))
        Ei=tuple(tuple(Z(1/U[i][i][0]) if i==j else z for j in range(n)) for i in range(n));assert mm(E,Ei)==eye(n)
        for u,v in product(range(n),repeat=2):
            X=tuple(tuple(one if (j,k)==(u,v) else z for k in range(n)) for j in range(n))
            assert mm(mm(D,X),adj(D))==sm(phases[(u-v)%4],X)
            for theta in phases:
                defect=hs(ms(mm(X,U),sm(theta,mm(U,X))))
                for s in range(n):
                    B=tuple(tuple(U[j][k] if (j-k)%n==s else z for k in range(n)) for j in range(n))
                    twisted=hs(ms(mm(X,B),sm(theta,mm(B,X))))
                    assert twisted<=defect
                    ratio=mm(B,Ei);assert hs(ms(mm(X,ratio),mm(ratio,X)))<=36*defect;count+=1
    print(f"Projective stripes/ratio: {count} exact Gaussian-rational phase-sector defect controls.")


def monitor_loss():
    phases=(one,Z(0,1),Z(-1),Z(0,-1));n=4;D=tuple(tuple(phases[a] if a==b else z for b in range(n)) for a in range(n))
    V=mm(rot(n,0,1),mm(rot(n,1,2),rot(n,2,3)));assert mm(V,adj(V))==eye(n)
    count=0
    for a,b,c in product(range(n),repeat=3):
        X=proj(n,a);Y1=mm(proj(n,b),mm(V,X));Y2=mm(proj(n,c),mm(V,Y1));L1=hs(ms(mm(V,X),Y1));L2=hs(ms(mm(V,Y1),Y2));loss=L1+L2
        assert 1-hs(Y2)==loss
        # Left-action analogue of eigenspace projective observation; all powers exact.
        for j in range(3):
            Vj=eye(n)
            for _ in range(j):Vj=mm(V,Vj)
            for p in range(4):
                Dp=eye(n)
                for _ in range(p):Dp=mm(D,Dp)
                Dj=mm(adj(Vj),mm(Dp,Vj));rhs=sm(gp(phases[(a,b,c)[j]],p),X)
                assert hs(ms(mm(Dj,X),rhs))<=8*loss;count+=1
    print(f"Arbitrary monitor phases: {count} exact all-power loss inequalities, 64 eigenspace triples.")


def partitions(n):
    if n==0:yield ()
    else:
        for p in partitions(n-1):
            yield p+((n-1,),)
            for j in range(len(p)):yield p[:j]+(p[j]+(n-1,),)+p[j+1:]

def moeb(p):return prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in p)


def histories():
    Q=rot(2,0,1);n=2;V=kron(Q,Q);count=pat=0
    for d in (1,2,3):
        ws=tuple(product(range(2),repeat=d));A={}
        for w in ws:
            op=eye(n)
            for c in w:op=mm(proj(n,c),mm(Q,op))
            A[w]=op
        for a in ws:
            def shift(w):return tuple((x+y)%2 for x,y in zip(w,a))
            K=mat_sum((kron(A[w],A[shift(w)]) for w in ws),4);W=eye(4)
            for aa in a:
                P=mat_sum((kron(proj(n,c),proj(n,(c+aa)%2)) for c in range(2)),4)
                W=mm(P,mm(V,W))
            assert K==W;count+=1
            for k in (2,3,4):
                for u,v in ((0,k-1),(0,1)):
                    seq=[]
                    for data in product(ws,repeat=k):
                        if data[v]!=shift(data[u]):continue
                        T=eye(n)
                        for w in data:T=mm(A[w],T)
                        seq.append((data,tr(T)))
                    expected=gs(w for data,w in seq if len(set(data))==k)
                    inv=gs(scale(moeb(p),gs(w for data,w in seq if all(len({data[j] for j in B})==1 for B in p))) for p in partitions(k))
                    assert inv==expected;pat+=1
    print(f"Relative block history: {count} exact tensor calendar sums, {pat} exact all-distinct Möbius masks with shifted pair.")

if __name__=='__main__':position();ratios();monitor_loss();histories()
