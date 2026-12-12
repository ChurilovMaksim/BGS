#!/usr/bin/env python3
"""Exact rational interface checks, not a proof of analytic asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
import json


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]


def madd(A,B,s=1):
    return [[A[i][j]+s*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def det(A):
    A = [list(map(Q,row)) for row in A]
    f = Q(1)
    for i in range(len(A)):
        k = next((k for k in range(i,len(A)) if A[k][i]), None)
        if k is None:
            return Q(0)
        if i!=k:
            A[i],A[k]=A[k],A[i]
            f=-f
        a=A[i][i]
        f*=a
        for k in range(i+1,len(A)):
            b=A[k][i]/a
            for j in range(i+1,len(A)):
                A[k][j]-=b*A[i][j]
    return f


def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def power(A,n):
    out=[[1,0],[0,1]]
    for _ in range(n): out=mm(out,A)
    return out


def main():
    NW=ND=NG=0
    for x,y,v,t,r,s in product(range(-4,5),range(-4,5),range(-4,5),range(-4,5),(5,7,25),(5,11,125)):
        U,V=(x,y),(v,t)
        w=((0,t-Q(y,s)),(Q(v,r),y),(0,Q(y,r)-t),(-Q(v,s),-y))
        jumps=((-v,-t),(-x,-y),V,U)
        assert -sum(wedge(a,b) for a,b in zip(w,jumps))/2 == -x*y-v*t+v*y*(Q(1,r)+Q(1,s))
        NW+=1
    # Coarea normalization for several exact positive determinant-one hyperbolic linear maps.
    I=[[1,0],[0,1]]
    for a,b in product(range(1,13),repeat=2):
        A=mm([[1,a],[0,1]],[[1,0],[b,1]])
        for k,l in product(range(1,11),repeat=2):
            X,Y=power(A,k),power(A,l)
            F=[[-1,0,1,0],[0,-1,0,1]]+[[*[-u for u in X[i]],*Y[i]] for i in range(2)]
            assert abs(det(F))==abs(det(madd(I,power(A,abs(k-l)),-1)))
            ND+=1
    for R4 in map(Q,range(1,31)):
        for h in (Q(0),Q(1,125),Q(1,10),Q(1,5),Q(2,5)):
            B=[[-1,0],[h,-1]]
            G=mm(B,list(zip(*B)))
            assert det(madd(I,G,R4))==1+R4*(2+h*h)+R4*R4
            NG+=1
    print(json.dumps({"ribbon_four_jumps":NW,"coarea_jacobians":ND,"gaussian_determinants":NG,"scope":"exact rational interfaces; not physical trajectory sampling, asymptotics or Lean"},sort_keys=True))

if __name__=='__main__': main()
