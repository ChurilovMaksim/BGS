#!/usr/bin/env python3
"""Independent exact binomial forward-difference and uniform action controls."""
from fractions import Fraction as Q
from math import comb,factorial,ceil
from functools import lru_cache
from random import Random
import json,sys
if not __debug__: raise RuntimeError('optimized Python prohibited')
def require(c,s):
 if not c:raise AssertionError(s)
@lru_cache(None)
def expon(s):
 # Binary scaling followed by alternating exp(-z) with z in [0,1/2], square positive intervals.
 n=0
 while s>Q(1,2):s/=2;n+=1
 t=Q(1);tot=t
 for j in range(1,22):t*=-s/j;tot+=t
 lo,hi=tot,tot-t
 for _ in range(n):lo,hi=lo*lo,hi*hi
 return 1/hi,1/lo

def poly(q,x):
 # Direct integer coefficient numerator in factorial denominator; not the Laguerre recurrence.
 return sum((-1)**(q+j)*comb(q,j)*x**j/factorial(j) for j in range(q+1))
def hv(r,x):
 a=[comb(r,j)*poly(j,x) for j in range(r+1)]
 return sum(map(abs,a)),sum(a)
xs={}; action=0;zero=0;freeze=0;almost=0;polyroot=0;off=0;strict=0
for r in [1,2,3,4,5,6,7,8,10,12,16,19,24,31]:
 for x in {Q(0), Q(1,10**43),Q(1),Q(10**16)*r,Q(3*r,5),Q(r),Q(39*r,20),Q(2*r)-Q(1,r**2+1),Q(2*r),Q(2*r)+Q(1,r**2+1),Q(21*r,10),Q(3*r),Q(4*r),Q(4*r)+1}:
  H,J=hv(r,x); require(J==x**r/factorial(r),'literal sum identity')
  if x==0: require(H==2**r and J==0,'zero without log');zero+=1;continue
  if x==1:require(poly(1,x)==0 and H>0,'interior polynomial zero');polyroot+=1
  if x>=4*r:require(H==J,'frozen integer equality');freeze+=1
  if x<2*r:
   l,h=expon(Q(r)-x/2);cc=H*factorial(r)/(2*r)**r;l*=cc;h*=cc
  else:l=h=H/J
  D=(1+r)**3*10
  require(l>Q(1,D) and h<D,'nonasymptotic polynomial corridor all scales');xs[(r,x)]=(H,J);action+=1
  if abs(x-2*r)<=1:almost+=1
# The contour and entropy stationary equations from exact nondiagonal rational samples.
for q in range(1,35):
 for j in range(1,13):
  rho=Q(j,13);x=q*(1+rho)**2/rho;p=q*rho
  require(x>4*q and (x*p)==(q+p)**2,'frozen radial saddle equation');off+=1
for u in [Q(j,37) for j in range(19,37)]:
 t=1/(1-u);rho=1/(t-1);require(t>2 and 0<rho<1 and t/4-u==(t-2)**2/(4*t),'maximum in correct cone');require((1-u)/u==rho and u*(1+rho)==1,'optimal derivative and value');strict+=1
rng=Random(376422);pool=list(xs);multi=0;drop=0
for _ in range(220):
 a=rng.choices(pool,k=rng.randint(1,7));R=sum(r for r,x in a);X=sum(x for r,x in a);D=max(0,2*R-X);S=sum(max(0,2*r-x)**2/r for r,x in a);require(R*S>=D**2,'clipping before aggregating');multi+=1
 if R*S>D**2:drop+=1
# Negative control makes the signed sum unequal to variation (anti-cancellation fail) and Jensen not equality.
require(hv(3,Q(1))==(Q(19,6),Q(1,6)),'removing variation is false')
require((max(0,2-Q(1))**2+max(0,2-Q(3))**2)>2*max(0,2-Q(1+3,2))**2,'average cannot determine heterogeneous action')
print(json.dumps(dict(direct_polynomial_actions=action,zero_cases=zero,turning_edge=almost,individual_root=polyroot,strict_freeze=freeze,independent_contour_roots=off,entropy_stationary= strict,heterogeneous=multi,strict_heterogeneous=drop,status='PASS'),sort_keys=True))
