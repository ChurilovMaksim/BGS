"""Finite Edgeworth identities and centered binomial regressions; no limit certified by finite data."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from decimal import Decimal as D,getcontext
from fractions import Fraction as Q
from math import factorial as fac,comb
from itertools import product
import json
C=Counter();getcontext().prec=72
def dec(x):return D(x.numerator)/D(x.denominator)
def cpolys(k):
 p=[0,1];out=[None,p]
 while len(out)<=k:
  d=[i*p[i] for i in range(1,len(p))]
  p=[0]+d+[0]
  for j,v in enumerate(d):p[j+2]-=v
  out.append(p)
 return out
def ev(v,x):return sum(c*x**i for i,c in enumerate(v))
P=cpolys(10)
for x in [Q(i,29) for i in range(1,29)]:
 for j in range(2,11):
  assert ev(P[j],x)==(-1)**j*ev(P[j],1-x)
  C['centered_Bernoulli_conjugate_cumulants']+=1
def oddm(k):return fac(k)//(2**(k//2)*fac(k//2))
def B(m,cr):
 lev=[(0,0,Q(1))]
 for j in range(3,2*m+3):
  lev=[(w+(j-2)*n,d+j*n,z*(cr[j]/fac(j))**n/fac(n))
       for w,d,z in lev for n in range((2*m-w)//(j-2)+1)]
 return sum((-1)**(d//2)*oddm(d)*z for w,d,z in lev if w==2*m and d%2==0)
for x in [Q(i,31) for i in range(1,31)]:
 cr=[0,0]+[ev(P[j],x)/(x*(1-x))for j in range(2,11)]
 assert B(1,cr)==cr[4]/8-Q(5,24)*cr[3]**2
 C['Gaussian_monomial_first_correction']+=1
for n in (16,20,40,64,100,128,256,512,1000,4000):
 x=Q(1,2);v=Q(n,4);cr=[0,0]+[ev(P[j],x)/(x*(1-x))for j in range(2,11)]
 pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078164')
 true=dec(Q(comb(n,n//2),2**n))*(2*pi*dec(v)).sqrt()
 for m in range(5):
  est=sum(B(i,cr)/v**i for i in range(m+1))
  assert abs(true-dec(est))*D(n)**(m+1)<D(10)
  C['exact_lattice_binomial_all_orders_to_four']+=1
assert B(1,[0,0,1,Q(1),Q(1)])==-Q(1,12)
assert 2*B(1,[0,0,1,Q(1,2),Q(1,4)])==-Q(1,24)
for h in [Q(i,29) for i in range(1,200)]:
 v=h*h+h/2
 assert v/(2*h+Q(1,2))-h/2==h/(4*(2*h+Q(1,2)))>0
 C['strict_Riccati_crossing_algebra']+=1
print(json.dumps(C,sort_keys=True,indent=2))
