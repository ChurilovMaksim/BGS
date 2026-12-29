from fractions import Fraction as Q
from itertools import product
from random import Random
import json
from sympy import I, Rational as R, Matrix, simplify, conjugate
import mpmath as mp
mp.mp.dps=55;rng=Random(17029103)
meromorphic=negative=tail=phase=budget=sobolev=0
# Exact opposite value and leading principal coefficients at every putative pole.
for a in [R(1,2),R(1),R(3,2)]:
 for count in range(1,7):
  x=[R(3*j-4,2) for j in range(count)]; c=[R(1+j)+I*R(j*j-1) for j in range(count)]
  for i,t in enumerate(x):
   reflected=sum((cc/(2*a+I*(t-y))**2 for cc,y in zip(c,x)),R(0)).expand(complex=True)
   assert reflected!=0 and (c[i]*conjugate(reflected)).expand(complex=True)!=0;meromorphic+=1
  # Coupled same phase never changes true positive intensity record.
  for j in range(2,7):
   tt=R(1,j)
   val=sum((cc/(a+I*(tt-y))**2 for cc,y in zip(c,x)),R(0)).expand(complex=True)
   z=R(3,5)+I*R(4,5)
   assert ((z*val)*conjugate(z*val)-val*conjugate(val)).expand(complex=True)==0;phase+=1
 # nonzero deterministic marks can erase an upper double pole completely (value AND derivative vanish reflected)
 x=[0,1,3]; w=[2*a-I*j for j in x]
 mat=Matrix([[1/j**2 for j in w],[1/j**3 for j in w]])
 b=mat.nullspace()[0];assert all(z!=0 for z in b)
 assert all(simplify(sum(b[j]/w[j]**n for j in range(3)))==0 for n in (2,3));negative+=1
 # Source needs probabilistic noncancellation, not just support of the input.
# Direct finite forward periodization: closed geometric / trigamma (avoids slow complex series).
for n in (3,5,7,9,13):
 for a0 in (0.5,1.3):
  a=mp.mpf(a0); x=[mp.mpf((3*j*j+2*j)%n)/2 for j in range(n)]; e=[(j+1)*mp.e**(2j*mp.pi*j/n) for j in range(n)]
  for t in (mp.mpf(0),mp.mpf(1)/3,mp.mpf(2)/5-mp.mpf(1)/6*1j):
   q=mp.e**(-2*mp.pi*(a+1j*t)/n)
   series=(4*mp.pi**2/n**2)*sum(c*q*mp.e**(2j*mp.pi*y/n)/(1-q*mp.e**(2j*mp.pi*y/n))**2 for c,y in zip(e,x))
   # full periodization of (a+i(t-y))^-2 = -π²/N² csc²(π(t-y-ia)/N)
   cot=-(mp.pi/n)**2*sum(c/(mp.sin(mp.pi*(t-y-1j*a)/n)**2) for c,y in zip(e,x))
   assert abs(series-cot)<mp.mpf('1e-48');tail+=1
# Signed complex forms over all cyclic origins + exact compact clipping and Fourier weight summability truncations.
for n in range(3,19):
 for rep in range(8):
  x=[0]*n if rep==0 else [rng.randrange(n) for _ in range(n)]
  g=[rng.randint(-1,1) if i<3 else 0 for i in range(n)]; h=[rng.randint(-2,2) if i<3 else 0 for i in range(n)]
  good=[sum((t-X)%n<3 for t in x)<=3 for X in range(n)]
  for l in range(3):
   k,l2=l-1,2-l
   v=sum(abs(sum(g[(y-X)%n]*h[(y-Y)%n]*(-1)**(k*((y-X)%n)+l2*((y-Y)%n)) for y in x)) for X,Y in product(range(n),repeat=2) if good[X] and good[Y]);budget+=1
   assert v<=n*sum(map(abs,g))*sum(map(abs,h))
  bad=n-sum(good);assert bad*4<=3*n
  weights=[Q(1,1+j*j) for j in range(-10,11)]
  assert (sum(weights))**2==sum(y*z for y,z in product(weights,repeat=2));sobolev+=1
print(json.dumps(dict(exact_poles_nonzero=meromorphic,common_phase_records=phase,exact_canceled_double_pole_nonrandom_controls=negative,independent_csc2_periodizations=tail,clipped_Sobolev_Wick_overlap_budgets=budget,rational_Sobolev_absolute_double_sums=sobolev),sort_keys=True,indent=2))
