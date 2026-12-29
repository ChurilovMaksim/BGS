#!/usr/bin/env python3
"""Finite exact and 90-digit adversarial controls, not proofs of asymptotic BGS."""
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter
from math import comb, factorial as fac
from random import Random
import json
import mpmath as mp
mp.mp.dps=90
rng=Random(17029101)
angular=expmean=wick=overlaps=forward=polarity=negative=gauss_error=0
for j in range(31):
 c=Q(comb(2*j,j),4**j)
 assert c*4**j/fac(2*j)==Q(1,fac(j)**2)
 angular+=1
 for n,d in product(range(13),range(1,8)):
  v=Q(n,d)
  assert (v**j*fac(j))/fac(j)**2==v**j/fac(j)
  expmean+=1
for j in range(1,5):
 for k in range(1,5):
  # enumerate distinct row/column pairings on 2-sites, preserving self/cross
  coeff=Counter(sum(pi[i]>=j for i in range(j)) for pi in permutations(range(j+k)))
  for r in range(min(j,k)+1):
   assert coeff[r]==fac(j)*fac(k)*comb(j,r)*comb(k,r)
   wick+=1
  for va,vb,c in product(range(1,5),range(1,5),range(4)):
   if c*c>va*vb:continue
   full=sum(n*va**(j-r)*vb**(k-r)*c**(2*r) for r,n in coeff.items())
   connected=full-fac(j)*fac(k)*va**j*vb**k
   assert connected==sum(fac(j)*fac(k)*comb(j,r)*comb(k,r)*va**(j-r)*vb**(k-r)*c**(2*r) for r in range(1,min(j,k)+1))
   wick+=1
for n in range(2,22):
 for trial in range(15):
  x=[rng.randrange(n) for _ in range(n)] if trial>1 else ([0]*n if trial==0 else list(range(n)))
  # signed filters; rotation makes inner-product absolute values integer
  g=[rng.randrange(-3,4) for _ in range(n)]; h=[rng.randrange(-4,5) for _ in range(n)]
  total=sum(abs(sum(g[(xi-a)%n]*h[(xi-b)%n] for xi in x)) for a,b in product(range(n),repeat=2))
  budget=n*sum(map(abs,g))*sum(map(abs,h)); assert total<=budget
  assert sum(sum(g[(xi-a)%n]**2 for xi in x) for a in range(n))==n*sum(y*y for y in g)
  overlaps+=2
# Actual diagonal Weyl unitaries for arbitrary repeated fourth-root eigenphases.
roots=(1,1j,-1,-1j)
for xx in product(range(4),repeat=4):
 for b in range(4):
  for a in range(4):
   f=[0,2-1j,3+1j,-2j,1,1+2j,0,2-3j,2]
   times=[sum(roots[(h*x+i*b)%4] for i,x in enumerate(xx)) for h in range(len(f))]
   left=sum(v*roots[-a*h%4]*times[h] for h,v in enumerate(f))/2
   right=sum(2*roots[i*b%4]*sum(v*roots[((x-a)*h)%4] for h,v in enumerate(f))/4 for i,x in enumerate(xx))
   assert left==right;forward+=1
# Exact expectation + r=2 Weingarten covariance on arbitrary integer weight rows.
for n in range(2,28):
 for _ in range(5):
  a,b=[[rng.randrange(-3,4) for _ in range(n)] for _ in range(2)]
  va=sum(x*x for x in a);vb=sum(x*x for x in b); c=sum(x*y for x,y in zip(a,b)); s=sum(x*x*y*y for x,y in zip(a,b))
  haar=Q(n*n*(va*vb+c*c)-2*n*s,n*n-1)
  assert Q(abs(haar-(va*vb+c*c)))<=Q(4*va*vb,n)
  gauss_error+=1
for z in [mp.mpf(i)/7 for i in range(125)]+list(map(mp.mpf,[33,51,75,122,155,201])):
 actual=mp.besselj(0,2*mp.sqrt(z))
 for m in range(13):
  hi=sum((-z)**j/fac(j)**2 for j in range(2*m+1));lo=hi-z**(2*m+1)/fac(2*m+1)**2
  assert lo-mp.mpf('1e-80')<=actual<=hi+mp.mpf('1e-80')
  polarity+=1
 if actual<0:negative+=1
assert negative>0
# Exact scale negative guard: E |unit-vector Gaussian aggregate|^2=v;
# omitting averaging over angular phase would test one marked configuration, not e^-v.
assert abs(mp.besselj(0,2)-mp.exp(-1))>mp.mpf('0.1')
print(json.dumps(dict(angular_rational_coefficients=angular,gaussian_factorial_terms=expmean,exact_wick_cancellations=wick,repeat_collision_uniform_overlap_and_energy=overlaps,actual_forward_clock_signed_gates=forward,actual_haar_fourth_moment_bounds=gauss_error,high_precision_global_bessel_sandwiches=polarity,positive_only_false_Bessel_points=negative),sort_keys=True,indent=2))
