#!/usr/bin/env python3
"""Compute the all-unit combined residue over Q, without the dilogarithm formula."""
from math import comb,factorial
from fractions import Fraction as Q
D=27
J=[Q(1,factorial(k)**2) for k in range(D+1)]
B=[]
for k in range(D):
    B.append((k+1)*J[k+1]-sum(J[i]*B[k-i] for i in range(1,k+1)))
def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(D)]
F=mul(B,B)
v=[Q(1)]+[Q(0)]*(D-1)
H=Q(0);C=[Q(0)]*(D+1)
for h in range(1,D+1):
    H+=Q(1,h)
    v=mul(v,F)
    gh=Q(comb(2*h,h),2*h)*(H-1)
    for k in range(h,D+1):
        C[k]+=gh*v[k-h]
for m in range(2,D+1):
    R=C[m]*factorial(m)**2
    if R.denominator!=1 or R<=0 or R>(sum(Q(1,j) for j in range(1,m+1))*(2*m)**(2*m+1)):
        raise ArithmeticError('positive-integral aggregate residue guard')
    print(m,R)
