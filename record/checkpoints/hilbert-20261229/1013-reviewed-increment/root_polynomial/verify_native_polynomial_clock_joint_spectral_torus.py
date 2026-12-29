#!/usr/bin/env python3
"""Finite exact arc-cover, polynomial clocks, and joint moment reweight tests.
No computation is evidence for the native asymptotic or external Weyl theorem.
"""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as F
from itertools import product
from math import ceil
from collections import Counter
import json,sys
C=Counter()
def ck(b,key):
    if not b: raise AssertionError(key)
    C[key]+=1
def dist(x):
    v=x%1; return min(v,1-v)
# Independent direct grid check against explicit union of rational arcs.
for A in range(-6,7):
 if not A: continue
 for Q in range(1,8):
  for B in (17,23,41):
   for r in (1,2,3):
    e=F(Q,B**r)
    if e>F(1,2):continue
    for q in range(1,Q+1):
     n=q*abs(A);rad=e/n
     for k in range(0,83,3):
      th=F(k,83)
      ck((dist(q*A*th)<=e)==any(dist(th-F(j,n))<=rad for j in range(n)), 'rational_major_arc_union')
     ck(n*2*rad==2*e,'arc_length_mass')
# Direct finite modular identities for actual polynomial time schedules and
# independent grid of coefficients. Negative dependent schedule included.
for n in (9,17,41):
 for d in range(-4,5):
  for h,k in product(range(-2,3),repeat=2):
   for x in range(n):
    ck((h*d+k*d*d)*x%n==(h*(d*x%n)+k*(d*d*x%n))%n,'joint_polynomial_moment')
for d in range(-30,31):ck((2*d-2*d)==0,'dependent_clock_negative')
# Rational Fourier coefficients of (1-p) Haar grid + p delta0 in s dimensions.
# Direct exact solution of T=(1-p)I+p J and moment residual; positivity is
# controlled by coefficient l1, not a phase-grid inference.
for s,M,p in product((1,2,3),(1,2),(F(1,1000),F(1,10000),F(1,100000))):
 H=list(product(range(-M,M+1),repeat=s));zero=(0,)*s;n=len(H); q=p/((1-p)*(1+(n-1)*p)); y={h:(1/(1-p) if h==zero else 0)-q for h in H}
 for h in H:
  ck(sum((F(1) if h==u else p)*v for u,v in y.items())==(1 if h==zero else 0),'exact_joint_Toeplitz_solution')
 eps=(n-1)*p;l1=sum(abs(v-(1 if h==zero else 0)) for h,v in y.items());ck(eps<1 and l1<=eps/(1-eps),'reweight_l1_positive')
# The rate inequalities are finite rational controls for every allowed exponent
# choice, not a computation of the unspecified Weyl constants.
for b in (F(0),F(1,10),F(1,2),F(99,100)):
 for c in range(1,31):
  k=(1-b)/(8*(c+1))
  for s in range(1,8):
   ck(-1+b+2*c*k+k/(4*s)<=-k,'leading_coeff_rate');ck(2*c*k-1<=-k,'length_rate')
# Explicit failure if leading coefficient is unbounded relative to horizon:
# on the P-th root phases every P*d^r returns at zero phase exactly.
for L in range(2,30):
 P=L+1
 for n in range(1,L+1):ck(n%P!=0,'short_uniform_comb_zero_mode')
 for d,r,x in product(range(1,16),range(1,5),range(P)):
  ck((P*d**r*x)%P==0,'unrestricted_leading_coefficient_negative')
if '--negative-control' in sys.argv:ck(False,'deliberate_bad_control')
print(json.dumps({'status':'PASS','scope':'exact rational and integer finite kernels only','counts':dict(C)},sort_keys=True))
