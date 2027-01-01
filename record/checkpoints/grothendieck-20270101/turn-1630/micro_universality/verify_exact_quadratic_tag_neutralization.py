#!/usr/bin/env python3
'''Exact finite formal class algebra and toy tuning only.''' 
import json, random
from fractions import Fraction as Q
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
# Product of exponentials and degree cancellation exactly in truncated rational series.
def exp_series(a,n):
 s=[Q(1)]+[Q(0)]*n
 for k in range(1,n+1):s[k]=sum(j*a[j]*s[k-j] for j in range(1,k+1))/k
 return s
for _ in range(1000):
 n=R.randrange(3,14);u=Q(R.randrange(0,20),37);v=Q(R.randrange(0,20),37)
 Z=[Q(0),Q(0)]+[Q(R.randrange(-100,101),j) for j in range(2,n+1)]
 C=[Z[j]*(u**j-(-v)**j)/j if j else Q(0) for j in range(n+1)];T=[Q(0)]*(n+1);T[2]=-C[2]
 E=exp_series(C,n);H=exp_series(T,n);F=exp_series([C[j]+T[j] for j in range(n+1)],n)
 ck('exact_quadratic_cancellation',F[1]==F[2]==0 and F[0]==1)
 for k in range(n+1):ck('exact_linked_degree_product',sum(E[j]*H[k-j] for j in range(k+1))==F[k])
 # actual tag class nonzero subtraction algebra, not physical identity proof
 ck('zero_tag_core_subtraction',E[2]+sum(E[j]*H[2-j] for j in range(2))==0)
# Relative exponent threshold arithmetic with D<=CN.
for z in [Q(1,n) for n in range(2,300)]:
 ck('cubic_subcritical_power',1+3*(Q(2,3)-z-1)<0)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite formal degree cancellation and scale exponents only'},sort_keys=True))
