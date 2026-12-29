#!/usr/bin/env python3
"""Independent nonprobabilistic tests for the three-word native adjoint expansion note."""
from fractions import Fraction as Q
import cmath,math,json
if not __debug__:raise RuntimeError('Assertions required.')
e=lambda x:cmath.exp(2j*math.pi*x)
S=(0,1,-1,6,-6,7,-7,8,-8)
co={0:Q(1,200),1:-Q(1,400),-1:-Q(1,400),6:-Q(1,800),-6:-Q(1,800),7:Q(1,400),-7:Q(1,400),8:-Q(1,800),-8:-Q(1,800)}
target=lambda K:[(1,0),(1,1)] if K>9 else [(1,0),(1,6),(1,7)]
tot={};ncal=0;nproj=0;worst=0
for K in range(9,600,2):
 for j,k in target(K):
  key=lambda a,b:((-3*a+4*b)%K,-a%K)
  assert [(p,q) for p in (1,-1) for q in S if key(p,q)==key(j,k)]==[(j,k)]
  assert K//math.gcd(K,-3*j+4*k)>=3 and K//math.gcd(K,j)>=3 and abs((3*j-4*k)*co[k])*3>=Q(3,400)
  ncal+=1
 for x,y in ((1,6),(1,7)) if K==9 else ((1,0),(1,1)):
  assert x==1
for K in (9,11,15,41):
 for j,k in target(K):
  A=(-3*j+4*k); b=-j
  s=max(range(K),key=lambda n:abs(e(n*b/K)-1))/K
  t=max(range(K),key=lambda n:abs(e(n*A/K)-1))/K
  def coeff(x,y):return 1j*(3*x-4*y)*co[y]*e(-x*.391)*(e(-x*s)-1)*(e((-3*x+4*y)*t)-1)
  ytar=coeff(j,k);assert abs(ytar)>=.00749
  # G-positive translation of f; Fourier weight negative must retain +target, not -target.
  for x in (-1,1):
   for y in S:
    val=coeff(x,y)/ytar*sum(e(((x-j)*(-3*u-v)+(y-k)*4*u)/K) for u in range(K) for v in range(K))/K**2
    er=abs(val-int((x,y)==(j,k)));worst=max(worst,er);assert er<8e-13;nproj+=1
tot.update(exact_grid_singleton_multiplier_cases=ncal,finite_double_fourier_orientation_tests=nproj,maximum_numerical_fourier_error=worst)
n=0;wrong=0
for a in range(-10,11):
 for b in range(-9,10):
  # Scaled toy physical phases only (not the underflow-sized literal tau).
  x,y=a/87,b/67
  lhs=abs(e(x)-e(y))**2;rhs=2-2*(e(x)*e(y).conjugate()).real
  assert abs(lhs-rhs)<2e-15
  wrong+=int(abs(lhs-(2-2*(e(x)*e(y)).real))>1e-4);n+=1
tot.update(pair_incoming_conjugation_tests=n,wrong_sum_orientation_rejections=wrong)
bare=0
for N in (9,11,13,15,21,41,71):
 counts=[0,0,0,0]
 for x in range(N):
  for y in range(N):
   if x==0 and y==0:continue
   a=(x%N==0);b=((-3*x-4*y)%N==0);counts[int(a)+2*int(b)]+=1
 assert counts[3]==0 and counts[2]>0 and Q(2,3)+Q(8,3)*Q(79,50)*N/Q(10**80)<Q(67,100)
 bare+=N*N-1
tot['exact_bare_adjoints_with_literal_finite_margin']=bare
print(json.dumps(tot,indent=2,sort_keys=True))
