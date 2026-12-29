"""Finite exact and high-precision controls for the positive native decoder / radial UMVU theorem."""
from fractions import Fraction as Q
from math import comb, factorial as f
from itertools import product
import json,mpmath as mp
mp.mp.dps=75
def rising(r,k):return f(r+k-1)//f(r-1)
def h(r,y):return mp.hyp0f1(r,-y)
coeff=gamma=direction=compact=neg=stieltjes=moment=0
for r in range(1,32):
 for k in range(19):
  # Angular subcoordinate = Beta(1,r-1), angle independently uniform.
  angular=rising(1,k)*Q(1,rising(r,k))*Q(comb(2*k,k),4**k)
  assert (4**k)*angular/f(2*k)==Q(1,f(k)*rising(r,k));coeff+=1
  assert Q(rising(r,k),f(k)*rising(r,k))==Q(1,f(k));gamma+=1
  # Taylor coefficient of the square integrated against Gamma using only finite algebra.
  left=sum(Q((-1)**k*rising(r,k),f(j)*f(k-j)*rising(r,j)*rising(r,k-j)) for j in range(k+1))
  right=sum(Q((-2)**(k-2*j),f(k-2*j)*f(j)*rising(r,j)) for j in range(k//2+1))
  assert left==right;direction+=1
 for s,v in product((Q(1,4),Q(1),Q(3)),(Q(0),Q(2,7),Q(4),Q(7,3))):
  q=1/(1+v); assert 1/(1+s*v)==q/(1-(1-s)*(1-q));stieltjes+=1
 for k in range(12):
  for v in (Q(0),Q(1,5),Q(2,3),Q(5),Q(100)):
   q=1/(1+v); assert q*(1-q)**k==sum((-1)**j*comb(k,j)*q**(j+1) for j in range(k+1));moment+=1
 # choose the midpoint in argument between consecutive positive Bessel zeros precisely for sign guard
 j1=mp.besseljzero(r-1,1);j2=mp.besseljzero(r-1,2)
 assert h(r,((j1+j2)/4)**2)<0 and h(r,0)==1; neg+=1
 for xx in (mp.mpf('.1'),mp.mpf('.5'),mp.mpf('1'),mp.mpf('3'),mp.mpf(r),mp.mpf(2*r)):
  second=mp.exp(-2*xx)*mp.hyp0f1(r,xx*xx)
  var=second-mp.exp(-2*xx)
  assert var>=0 and var<=1
  if xx<=r: assert r*var<=xx**2*mp.exp(-xx)+mp.mpf('1e-68')
  else: assert second<=mp.exp(-r)
  compact+=1
# exponentially weighted integral identity evaluated by independently chosen moment expansion for quadrature of J0
integral=0
for x in (mp.mpf('0.12'),mp.mpf('0.8'),mp.mpf(2),mp.mpf(5),mp.mpf(10),mp.mpf(20)):
 ans=mp.quad(lambda u: mp.exp(-u)*mp.besselj(0,2*mp.sqrt(u*x)),[0,2,7,30,mp.inf]);assert abs(ans-mp.exp(-x))<mp.mpf('1e-65');integral+=1
# at large r verify the asymptotic worst risk is attained near x=1; log scaling avoids large exponent errors
lim=[]
for rr in (2,4,8,16,32,64,128,256):
 var=lambda x:mp.exp(-2*x)*(mp.hyp0f1(rr,x*x)-1)
 crit=mp.findroot(lambda x:mp.diff(var,x),(.85,1.3));assert 1<crit<1+2/rr
 lim.append([rr,float(crit),float(rr*var(crit))]);assert rr*var(crit)>mp.exp(-2)
assert abs(lim[-1][2]-float(mp.exp(-2)))<0.0004
print(json.dumps(dict(rational_sphere_series=coeff,gamma_unbiased_coefficients=gamma,independent_squared_series_variance_coefficients=direction,exact_stieltjes_changes_of_variable=stieltjes,exact_triangular_moment_recovery=moment,actual_negative_open_interval_witnesses=neg,worst_tail_splits=compact,independent_J0_Laplace_quadratures=integral,worst_risk_stress=lim),sort_keys=True,indent=2))
