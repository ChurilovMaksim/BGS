#!/usr/bin/env python3
"""Exact finite rational Gauss--Radau moment guards; no root approximations."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import comb, factorial

def ck(p,msg):
    if not p:raise AssertionError(msg)

def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for j,x in enumerate(a):c[j]+=x
    for j,x in enumerate(b):c[j]+=x
    return trim(c)
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return trim(c)
def sc(a,t):return [t*x for x in a]
def integ(a):return sum(x*factorial(j) for j,x in enumerate(a))
def lag(k):return [F((-1)**j*comb(k,j),factorial(j)) for j in range(k+1)]
def mon(k):return [F(0)]*k+[F(1)]
def divrem(a,b):
    a=trim(a[:]);q=[F(0)]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b) and a!=[0]:
        j=len(a)-len(b);t=a[-1]/b[-1];q[j]+=t
        for h,x in enumerate(b):a[h+j]-=t*x
        trim(a)
    return trim(q),a

n=0
Q=[F(1)]
for k in range(1,41):
    Q=add(Q,lag(k));p=sc(Q,F(1,k+1))
    # Independently summed cardinal coefficients by hockey-stick.
    ck(Q==[F((-1)**j*comb(k+1,j+1),factorial(j)) for j in range(k+1)],"sum coefficients")
    ck(Q[0]==k+1 and -Q[-2]/Q[-1]==k*(k+1),"endpoint and root sum")
    ck(integ(mul(p,p))==F(1,k+1),"endpoint weight")
    n+=3
    for j in range(k+1):
        ck(integ(mul(Q,mon(j)))==int(j==0),"reproducing monomial")
        n+=1
    R=mul(mon(1),Q)
    for j in range(2*k+1):
        q,rem=divrem(mon(j),R)
        ck(add(mul(R,q),rem)==mon(j),"exact polynomial division")
        ck(len(rem)<=k+1,"remainder degree")
        ck(integ(mul(R,q))==0,"quotient integral zero")
        ck(integ(rem)==factorial(j),"quadrature moment via remainder")
        n+=4
    gap=integ(mul(mon(1),mul(Q,Q)))
    ck(gap==k+1,"first missing moment Dirichlet integral")
    q,rem=divrem(mon(2*k+1),R)
    ck(factorial(2*k+1)-integ(rem)==(k+1)*factorial(k)**2,"first missing moment exact gap")
    n+=2
print(f"PASS {n} exact rational endpoint, orthogonality, division, exactness and first missing moment guards, k=1..40")
