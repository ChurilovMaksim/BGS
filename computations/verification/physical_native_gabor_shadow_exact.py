#!/usr/bin/env python3
"""Exact finite integer/rational guards for cyclic determinants, corrected
winding transport, subgroup injection, Fourier phase character and the
literal hyperbolic/packet scale. Standard library only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from random import Random
from math import gcd
import json
I=((1,0),(0,1));L=((3,-4),(-2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))for j in range(2))for i in range(2))
def add(A,B):return tuple(tuple(a+b for a,b in zip(u,v))for u,v in zip(A,B))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(u,v))for u,v in zip(A,B))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,v):return tuple(sum(a*b for a,b in zip(q,v))for q in A)
def inv(A):
    a,b=A[0];c,d=A[1];t=det(A)
    return ((F(d,t),F(-b,t)),(F(-c,t),F(a,t)))
def power(A,k):
    if k<0:return power(inv(A),-k)
    out=I
    while k:
        if k%2:out=mul(out,A)
        A=mul(A,A);k//=2
    return out
def bareiss(a):
    a=[row.copy() for row in a];s=1;pr=1;n=len(a)
    for k in range(n-1):
        j=next((i for i in range(k,n)if a[i][k]),None)
        if j is None:return 0
        if j!=k:a[k],a[j]=a[j],a[k];s=-s
        z=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=a[i][j]*z-a[i][k]*a[k][j]
                assert num%pr==0
                a[i][j]=num//pr
            a[i][k]=0
        pr=z
    return s*a[-1][-1]
def main():
    rng=Random(170110);jac=chars=subgroups=0
    for k in range(1,9):
        for _ in range(40):
            B=[mul(((1,rng.randint(-3,3)),(0,1)),((1,0),(rng.randint(-3,3),1)))for j in range(k)]
            H=[[0]*(2*k)for _ in range(2*k)];prod=I
            for j,b in enumerate(B):
                prod=mul(b,prod)
                for x in range(2):
                    H[2*j+x][2*((j+1)%k)+x]+=1
                    for y in range(2):H[2*j+x][2*j+y]-=b[x][y]
            assert bareiss(H)==det(sub(I,prod));jac+=1
    for m in range(2,61):
        G=power(L,m);D=sub(G,I)
        for d in range(1,m+1):
            if m%d:continue
            H=((0,0),(0,0))
            for j in range(0,m,d):H=add(H,power(L,j))
            assert mul(H,sub(power(L,d),I))==D and det(H)*det(sub(power(L,d),I))==det(D)
            subgroups+=1
        for tr in range(4):
            q=(rng.randint(-7,7),rng.randint(-7,7));Did=inv(D)
            theta=tuple(sum(q[i]*Did[i][j] for i in range(2))for j in range(2))
            t=0;v=(0,0);ex=F()
            while t<m:
                s=min(m-t,rng.randint(1,4)); n=(rng.randint(-3,3),rng.randint(-3,3));v=tuple(a+b for a,b in zip(mv(power(L,s),v),n));t+=s
                b=mv(power(L,-t),n);ex+=sum(x*y for x,y in zip(theta,b))
            assert (ex-sum(x*y for x,y in zip(theta,v))).denominator==1;chars+=1
    # Fixed hyperbolic envelope, exact determinants for the native sign.
    Lt=tuple(zip(*L));assert det(add(I,mul(L,Lt)))==40
    assert F(2)**4*40/4==160 # (2/c_L)^4
    assert F(29,5)**3>36    # lambda<6; sqrt(5.8)>lambda^(1/3).
    # All finite character masks restricted to a subgroup or its coset:
    # number of nonzero Fourier coefficients = group size / |H|.
    for n in range(2,180):
        for d in range(1,n+1):
            if n%d:continue
            supp=[q for q in range(n)if (q*d)%n==0]
            assert len(supp)*(n//d)==n
    print(json.dumps(dict(cyclic_block_determinants=jac,transported_winding_character_identities=chars,subgroup_injections=subgroups,cyclic_dual_supports_through_order=179,absolute_gaussian_mass_fourth_power=160),indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without optimization')
    main()
