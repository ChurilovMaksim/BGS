#!/usr/bin/env python3
"""Finite scope: exact rational compression identities / Hall / periodic shadow.
No finite computation proves the native holonomy or one-copy analytic gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from random import Random
from itertools import combinations
from math import ceil

def need(ok,msg):
    if not ok: raise ArithmeticError(msg)

def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]
def neg(A):return [[-x for x in a]for a in A]
def sub(A,B):return add(A,neg(B))
def tr(A):return [list(x)for x in zip(*A)]
def norm2(A):return sum(x*x for a in A for x in a)
def mv(A,v):return [x[0]for x in mm(A,[[x]for x in v])]
def vadd(a,b):return [x+y for x,y in zip(a,b)]
def vmax(v):return max(map(abs,v))
def inv2(A):
    a,b=A[0];c,d=A[1];t=a*d-b*c
    return [[d/t,-b/t],[-c/t,a/t]]

def rot(n,i,j,t):
    A=eye(n);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t);A[i][i]=A[j][j]=c;A[i][j]=-s;A[j][i]=s;return A

def orth(r,n):
    U=eye(n)
    for _ in range(10):
        i,j=r.sample(range(n),2);U=mm(U,rot(n,i,j,F(r.randint(-6,6),r.randint(1,11))))
    need(mm(U,tr(U))==eye(n),'orthogonal rational seed')
    return U

def block(A,rows,cols):return [[A[i][j]for j in cols]for i in rows]

def hall(U):
    n=len(U);neigh=[{i for i in range(n)if abs(U[i][j])>=F(1,2*n)}for j in range(n)];count=0
    for k in range(1,n+1):
        for cols in combinations(range(n),k):
            need(len(set.union(*(neigh[j]for j in cols)))>=k,'Hall neighbor threshold');count+=1
    return count

def solve_shadow(e,L):
    # d_(j+1) = L d_j - e_j; exact unique p-periodic solution.
    P=eye(2);b=[F(0),F(0)]
    for v in e:
        P=mm(L,P);b=vadd(mv(L,b),[-x for x in v]);
    d=mv(inv2(sub(eye(2),P)),b);first=d[:];out=[]
    for v in e:
        out.append(d);d=vadd(mv(L,d),[-x for x in v]);
    need(d==first,'periodic solve');return out

def main():
    rng=Random(31871);nc=nh=ns=0
    for n in range(2,8):
        for _ in range(20):
            U=orth(rng,n);V=orth(rng,n);nh+=hall(U)
            for k in range(1,n):
                I=list(range(k));C=list(range(k,n));Tu=block(U,I,I);Tv=block(V,I,I);A=block(U,I,C);B=block(V,C,I);need(sub(block(mm(U,V),I,I),mm(Tu,Tv))==mm(A,B),'compression product exact');need(norm2(mm(A,B))<=norm2(A)*norm2(B),'Frobenius product upper guard');need(norm2(A)==norm2(block(U,C,I)),'square leakage spectra mass equality');need(sub(eye(k),mm(Tu,tr(Tu)))==mm(A,tr(A)),'backward Gram');need(sub(eye(k),mm(tr(Tu),Tu))==mm(tr(block(U,C,I)),block(U,C,I)),'forward Gram');nc+=5
    L=[[F(3),F(-4)],[F(-2),F(3)]]
    for p in range(1,65):
        for _ in range(20):
            e=[[F(rng.randint(-9,9),rng.randint(1,17))for _ in range(2)]for j in range(p)];d=solve_shadow(e,L);M=max(vmax(v)for v in e)
            for j in range(p):
                need(vadd(d[(j+1)%p],[-x for x in mv(L,d[j])])==[-x for x in e[j]],'exact Green recurrence');need(vmax(d[j])<=5*M,'uniform period-independent shadow bound');ns+=2
    print('PASS rational compression/Gram controls',nc,'Hall subsets',nh,'exact periodic shadow controls',ns)
if __name__=='__main__':main()
