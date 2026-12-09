#!/usr/bin/env python3
"""Rational guards for the finite ternary one-spacing unmarked pair witness."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as Q
from math import factorial as fac

a, z = Q(".055875"), Q(".127039")
d = Q(1, 7) + Q(1, 8192)
sqrt7, invsqrt2, sqrtd = Q("2.645752"), Q(".707107"), Q(".378127")
assert a*a > Q(".010753")**2*27
assert z*z > Q(".004684")**2*27**2*Q(223,221)
assert sqrt7**2>7 and invsqrt2**2>Q(1,2) and sqrtd**2>d
p=Q(".94161")
assert 1-(a*sqrt7+z*invsqrt2)**2/2-10*a*z*sqrtd-Q(10,7)*z*z*d > p

pil, pih = Q(333,106), Q(355,113)
profile=(0,0,0,0,0,0,0,0,0,0,0,0,0,3,7,11,16,21,27,32,36,40,43,45,45,45,43,39,35,30,25,20)
w=[profile[abs(j)] for j in range(-31,32)]
dx=Q(1,64)
norm=dx*sum(q*q for q in w)
def cos_mid(n):
    k=n%48
    x=pih*min(k,48-k)/24
    return sum((-1)**j*x**(2*j)/fac(2*j) for j in range(10))
def sinc_lo(x):
    return sum((-1)**j*x**(2*j)/fac(2*j+1) for j in range(6))
coserr=pih-pil+pih**20/fac(20)
T=[Q(1),p]
for k in range(2,5):
    T.append(2*p*T[-1]-T[-2])
assert min(T)>0 and p*p>Q(1,2) and T[4]>0
phys=Q(0)
for k in range(1,5):
    re=sum(v*cos_mid(k*j) for j,v in zip(range(-31,32),w))
    f=dx*(abs(re)-sum(w)*coserr)*sinc_lo(pih*k/48)*(1-2*(pih*Q(4*k,3*8192))**2)
    assert f>0
    phys+=2*(T[k]*f)**2
auto=[sum(x*y for x,y in zip(w,w[k:]))*(1 if k==0 else 2) for k in range(len(w))]
assert (2*pih*len(w)*dx)**2 < 7*8
sinc_arc=Q(0)
for j in range(12):
    n=2*j+2
    v=dx**n*sum(wt*((k+1)**n+(k-1)**n-2*k**n) for k,wt in enumerate(auto))/((n-1)*n)
    sinc_arc+=2*(-1)**j*(2*(pil if j%2==0 else pih))**(2*j)*v/fac(n)
assert (phys+sinc_arc-norm)/norm>Q(".053")
print("PASS: fixed smooth positive factorial pair excess >53/1000 within one spacing.")
