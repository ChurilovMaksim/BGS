#!/usr/bin/env python3
"""Exact piecewise-polynomial spectral normalization, first moment, and discrete mask controls."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product,combinations
from functools import lru_cache
import json,sys

def need(c,s):
 if not c:raise AssertionError(s)
def moment(j,s,r):
 # Integrate the displayed density after multiplying by z^r via the elementary beta integral.
 c=1-s; t=max(Q(0),1-j*c);acc=t**(j+r)
 for h in range(1,j):
  l=j-h-1;m=h+r;pref=Q(comb(j,h)*factorial(j-1)*factorial(m),factorial(h-1)*factorial(j+r))
  acc+=pref*sum((-1)**a*comb(j-h,a)*max(Q(0),1-(h+a)*c)**(j+r) for a in range(j-h+1))
 return acc/s**j

def density(j,s,z):
 c=1-s;out=Q(0)
 for h in range(1,j):
  l=j-h-1;a0=Q(comb(j,h)*factorial(j-1),factorial(h-1)*factorial(l));s0=Q(0)
  for a in range(j-h+1):
   x=1-(h+a)*c-z;s0+=(-1)**a*comb(j-h,a)*(x**l if x>0 else 0)
  out+=a0*z**(h-1)*s0
 return z*out/s**j

def meanover(s,j):
 r=lambda t:(max(Q(0),s-t)+max(Q(0),s+t-1))/s
 grid=sorted({Q(0),s,1-s,Q(1)});re=0
 for l,h in zip(grid,grid[1:]):
  a,b=r(l),r(h);re+=(h-l)*(a**j if a==b else (b**(j+1)-a**(j+1))/((j+1)*(b-a)))
 return re
norm=first=pdf=neg=0
for j in range(2,10):
 for den in range(3,14):
  for num in range(1,den):
   s=Q(num,den);need(moment(j,s,0)==1,'normalized spectral type');norm+=1
   need(moment(j,s,1)==meanover(s,j),'first spectral moment from independent Hermite circular overlap');first+=1
   for m in (1,5,13,23,41,49,60,78,83,98):
    z=Q(m,99)*s;v=density(j,s,z);need(v>=0,'piecewise law nonnegativity');pdf+=1
    if z<1-j*(1-s):need(v==0,'density leaks beneath interval band');neg+=1
if '--negative-control' in sys.argv:
 s=Q(4,5);j=2;wrong=(1-j*(1-s))**(j-1);truth=((1-j*(1-s))/s)**j;need(wrong==truth,'unweighted gap-simplex atom is not the observed positive spectral atom')
# Direct finite enumeration of irregular masks; integral w = s^j with the anchored coordinate.
mask=0
for n in range(2,9):
 for k in range(1,n):
  for ids in list(combinations(range(n),k))[:8]:
   E=set(ids);s=Q(k,n)
   for j in (2,3,4):
    v=[Q(sum(all((t+u)%n in E for u in y) for t in E),n) for y in product(range(n),repeat=j-1)];need(sum(v)/len(v)==s**j and min(v)<=s**j<=max(v)==s,'arbitrary-mask positive powers and average bound');mask+=1
print(json.dumps(dict(status='PASS',density_integrals=norm,Hermite_first_moments=first,exact_density_evaluations=pdf,lower_band_checks=neg,irregular_grid_masks=mask),sort_keys=True))
