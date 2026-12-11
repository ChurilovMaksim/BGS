#!/usr/bin/env python3
"""Exact two-variable mixed trace-log and Jacobi recovery tests with complex rationals."""
from fractions import Fraction as Q
from itertools import product
from math import prod
def plus(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def bar(a): return a[0],-a[1]
def scale(a,c):return a[0]*c,a[1]*c
Z=(0,0);I=(1,0)
def sm(A):
    r=Z
    for a in A:r=plus(r,a)
    return r
def mm(A,B):return [[sm(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def ma(A,B):return [[plus(x,y) for x,y in zip(a,b)]for a,b in zip(A,B)]
def tr(A):return sm(A[i][i] for i in range(len(A)))
def poly(A,B,m):
    r={}
    for (x,y),a in A.items():
        for (u,v),b in B.items():
            k=x+u,y+v
            if max(k)>m:continue
            val=mm(a,b)
            r[k]=ma(r[k],val) if k in r else val
    return r
def log(A,m):
    r={}
    for k in range(1,2*m+1):
        for d,a in A.items():
            r[d]=plus(r.get(d,Z),scale(tr(a),Q((-1)**(k+1),k)))
        if k==1:B=A
        A=poly(A,B,m)
    return r
def one(N,m,rev):
    U=[[((3*i+5*j+i*j+i*i+2)%7-3,(i+2*j+j*j)%5-2) for j in range(N)] for i in range(N)]
    V=[[bar(U[j][i] if rev else U[i][j]) for j in range(N)]for i in range(N)]
    def powers(U):
        r=[[[I if i==j else Z for j in range(N)]for i in range(N)]]
        for j in range(m):r.append(mm(r[-1],U))
        return r
    PU=powers(U);PV=powers(V)
    T={(a,b):[[mul(PU[a][i][j],PV[b][i][j])for j in range(N)]for i in range(N)]
       for a,b in product(range(m+1),repeat=2) if a or b}
    R=log(T,m)
    off=[(i,j)for i,j in product(range(N),repeat=2) if i!=j]
    A={(a,b):[[scale(mul(PU[a][i][k],PV[b][j][l]),(-1)**(a+b))for k,l in off]for i,j in off]
       for a,b in [(1,0),(0,1),(1,1)]}
    C=log(A,m)
    if any(R[(a,b)]!=C[(a,b)] for a,b in product(range(1,m+1),repeat=2)):
        raise ArithmeticError('Jacobi mixed log coefficient mismatch')
    return len(off),R[m,m]

for N,m in ((2,1),(2,3),(3,2),(3,3),(4,2)):
    for reverse in [False,True]:
        print(N,m,reverse,*one(N,m,reverse))
