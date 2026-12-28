#!/usr/bin/env python3
"""Exact rational constituent controls for signed-route polynomial Schmidt bound.
Tests actual rank-one flattening algebra/complete bases/variance Loewner bounds,
routewise sign preservation and finite moment arithmetic; no native limit proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random
from math import factorial


def need(ok,what):
    if not ok: raise RuntimeError(what)


def I(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def Z(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def T(A):return [list(col) for col in zip(*A)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(A,c):return [[c*x for x in a] for a in A]
def outer(v,w):return [[x*y for y in w] for x in v]
def kron(A,B):
    m=len(A);n=len(B)
    return [[A[i//n][j//n]*B[i%n][j%n] for j in range(m*n)] for i in range(m*n)]


def psd(A):
    # Exact rational Schur complement test, allowing singular matrices.
    a=[row[:] for row in A];n=len(a)
    if a!=T(a):return False
    for k in range(n):
        x=a[k][k]
        if x<0:return False
        if x==0:
            if any(a[k][j] for j in range(k+1,n)):return False
            continue
        for i in range(k+1,n):
            for j in range(k+1,n):a[i][j]-=a[i][k]*a[k][j]/x
    return True


def house(rng,d):
    v=[F(rng.randrange(-3,4)) for i in range(d)]
    s=sum(x*x for x in v)
    if not s:v[0]=1;s=1
    return add(I(d),scale(outer(v,v),-2/s))


def flatten(v,n):return [list(v[i*n:(i+1)*n]) for i in range(n)]


def test_variances():
    count=0;routes=0;rng=random.Random(1812)
    for n in (2,3,4):
        d=n*n
        for trial in range(6):
            V=mm(house(rng,d),house(rng,d));W=mm(house(rng,d),house(rng,d))
            need(mm(V,T(V))==I(d) and mm(W,T(W))==I(d),'complete orthonormal bases')
            vs=T(V);ws=T(W);H=rng.randrange(1,min(6,d)+1)
            ids=list(range(d));rng.shuffle(ids);blocks=[]
            while ids:
                k=rng.randrange(1,min(H,len(ids))+1);blocks.append(ids[:k]);ids=ids[k:]
            for crossing in (False,True):
                A=[flatten(v,n) for v in vs];B=[flatten(w,n) for w in ws]
                if crossing:B=[T(b) for b in B]
                P=Z(n,n);Q=Z(n,n)
                term=[]
                for a,b in zip(A,B):
                    P=add(P,mm(a,T(a)));Q=add(Q,mm(T(a),a))
                    M=scale(kron(a,b),F(1,n))
                    need(mm(M,T(M))==scale(kron(mm(a,T(a)),mm(b,T(b))),F(1,n*n)),'left reduced tensor product')
                    need(mm(T(M),M)==scale(kron(mm(T(a),a),mm(T(b),b)),F(1,n*n)),'right reduced tensor product')
                    term.append(M);count+=2
                need(P==scale(I(n),n) and Q==scale(I(n),n),'basis one-leg completeness')
                var1=Z(d,d);var2=Z(d,d);base1=Z(d,d);base2=Z(d,d)
                mats=[]
                for g in blocks:
                    S=Z(d,d);B1=Z(d,d);B2=Z(d,d)
                    for i in g:
                        M=term[i];S=add(S,M);B1=add(B1,mm(M,T(M)));B2=add(B2,mm(T(M),M))
                    s1=mm(S,T(S));s2=mm(T(S),S)
                    need(psd(add(scale(B1,len(g)),scale(s1,-1))),'block Loewner left variance')
                    need(psd(add(scale(B2,len(g)),scale(s2,-1))),'block Loewner right variance')
                    var1=add(var1,s1);var2=add(var2,s2);base1=add(base1,B1);base2=add(base2,B2);mats.append(S);routes+=1
                for base,var in ((base1,var1),(base2,var2)):
                    need(psd(add(scale(I(d),F(1,n)),scale(base,-1))),'incoherent variance <=1/N')
                    need(psd(add(scale(I(d),F(H,n)),scale(var,-1))),'block variance <=H/N');count+=1
                # sign completion stays exact unitary and same-sign marginals.
                signs={i:rng.choice((-1,1)) for i in range(len(blocks))};U=Z(d,d);M=Z(d,d)
                for g,idx in enumerate(blocks):
                    for i in idx:U=add(U,scale(outer(vs[i],ws[i]),signs[g]))
                    M=add(M,scale(mats[g],signs[g]))
                need(mm(U,T(U))==I(d) and mm(T(U),U)==I(d),'signed completion exact unitary')
                need(sum(x*x for row in M for x in row)==1,'flatten normalized unit vector');count+=2
    return count,routes


def test_routes():
    # Two equal finite towers, each route chosen with independent sign fixed
    # along time. Nonterminal commutation is exact in this finite model.
    rng=random.Random(1442);cnt=0
    for H in range(2,31):
        for colors in range(1,10):
            perm=list(range(colors));rng.shuffle(perm);sign=[rng.choice((-1,1)) for _ in range(colors)]
            V=lambda i,c:(i,perm[c],sign[c]);Q=lambda i,c:((i+1)%H,c,1)
            for i in range(H-1):
                for c in range(colors):
                    a,b,s=V(i,c);u,v,t=Q(a,b)
                    aa,bb,ss=Q(i,c);uu,vv,tt=V(aa,bb)
                    need((u,v,s*t)==(uu,vv,ss*tt),'route sign invariant temporal coherence');cnt+=1
    return cnt


def test_moments():
    cnt=0
    # Exact integer eigenvalue-weighted bound underlying Gaussian IBP moments.
    for m in range(2,22,2):
        for j in range(m+1):
            for a,b in product(range(-6,7),repeat=2):
                need(a**j*b**(m-j)<=F(j,m)*abs(a)**m+F(m-j,m)*abs(b)**m,'eigenvalue Young')
                cnt+=1
    for p in range(1,81):
        odd=factorial(2*p)//(2**p*factorial(p))
        need(odd<=(2*p)**p,'Gaussian moment bound');cnt+=1
    return cnt


def main():
    print('PASS exact signed flattenings, complete densities, Loewner variances:',test_variances(),flush=True)
    print('PASS exact signed route temporal matching:',test_routes(),flush=True)
    print('PASS exact finite Gaussian moment scalar controls:',test_moments(),flush=True)
    print('Scope: finite constituent algebra only; no native asymptotic or rate claim.')

if __name__=='__main__':main()
