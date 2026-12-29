#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, statistics, itertools as it
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp
import numpy as np
from scipy.special import gammaln
# Fourier inversion for *all* two-angle hidden completions on an irregular finite circle,
# not a surrogate assertion of a continuous estimate on a non-prime grid.
graph=bad=0
for mod,out in ((7,(0,1,3)),(11,(1,3,7,8,10)),(13,(0,2,4,5,9,12))):
 f=np.array([int(x in out)/len(out) for x in range(mod)]);h=f.copy();rho=max(abs(np.fft.fft(f)[1:]));assert rho<1
 for n in range(2,16):
  h=np.array([sum(f[i]*h[(j-i)%mod] for i in range(mod)) for j in range(mod)]);fb=np.fft.ifft(np.fft.fft(f)**n).real
  assert np.max(abs(fb-h))<1e-14 and np.max(abs(mod*h-1))<=(mod/len(out))*rho**(n-2)+2e-14;graph+=mod
for m in (8,12,16):
 # Atomic subgroup countercontrol: nonzero finite character is identically 1 on a half-mass hidden subgroup.
 f=np.array([2/m if j%2==0 else 0 for j in range(m)]);assert abs(np.fft.fft(f)[m//2]-1)<1e-14;bad+=1
# Direct derivative of the Poisson MGF at zero gives all required polynomial moments.
t,k,x=sp.symbols('t k x');C=(k-t)**2-k;mg=sp.exp(t*(sp.exp(x)-1));T=sp.series(mg,x,0,9).removeO().expand();mom=[sp.expand(T.coeff(x,j)*sp.factorial(j)) for j in range(9)]
def E(f):return sp.factor(sum(c*mom[e[0]] for e,c in sp.Poly(f,k).terms()))
assert E(C)==0 and E(C**2)==2*t**2 and E(C**4)==4*t**2*(15*t**2+36*t+2)
# Orthogonality remainder via direct binomial square/norm: high precision at both vanishing/growing means.
mp.mp.dps=75;rr=[]
for n in (6,17,50,91):
 for rat in (Q(1,n**2+1),Q(1,2),Q(1,7),Q(5,16)):
  p=mp.mpf(rat.numerator)/rat.denominator; lam=n*p;r2=mp.mpf(0)
  for j in range(n+1):
   den=mp.exp(-lam)*lam**j/mp.factorial(j);num=mp.binomial(n,j)*p**j*(1-p)**(n-j);r2+=num**2/den
  error=r2-1-p*p/2;assert -mp.mpf('1e-61')<=error<=4*p**3;rr.append(float(error/p**3))
# Entire migration experiment: one 80% atom, one 35% atom, disjoint vanishing mean widths (lambda=1)
# pooled as Vdust, normal approximation for nothing except explicitly compared limit.
rng=np.random.default_rng(2026122905);tests=[]
for n in (40,80,140):
 s=n*n//2;trials=16000;lam=1.; ks=np.arange(21);probs=np.r_[[math.exp(-1)/math.factorial(int(j)) for j in ks],0.];probs/=probs.sum();hist=rng.multinomial(s,probs,trials);assert not hist[:,-1].any();logv=hist[:,:-1]@np.array([sum(math.log1p(-i/n) for i in range(j))+(n-j)*math.log1p(-1/n)+1 for j in ks]);Z=-.125+np.sqrt(.25)*rng.standard_normal(trials)
 for a in (.8,.35):
  u=rng.poisson(n*a,trials);valid=u<=n;lv=np.full(trials,-np.inf);lv[valid]=gammaln(n+1)-gammaln(n-u[valid]+1)-u[valid]*np.log(n)+(n-u[valid])*np.log1p(-a)+n*a;logv+=lv
  Z+=-.5*np.log1p(-a)-a*rng.standard_normal(trials)**2/(2*(1-a))
 score=lambda v:float(np.mean(-np.expm1(np.minimum(v,0))))
 tv=score(logv);pred=score(Z);assert abs(tv-pred)<.035;tests.append([n,round(tv,6),round(pred,6)])
a=.8; norm=statistics.NormalDist();cut=math.sqrt(-(1-a)*math.log1p(-a)/a)
macro=2*(norm.cdf(cut/math.sqrt(1-a))-norm.cdf(cut));dust=2*norm.cdf(a/math.sqrt(8))-1;assert abs(macro-dust)>.1
print(json.dumps({'status':'PASS','all_hidden_densities':graph,'finite_subgroup_negative':bad,'Poisson_MGF_moment_identities':3,'mean_uniform_L2_remainders':len(rr),'max_scaled_remainder':round(max(rr),6),'centered_square_vs_pooled_dust_same_V':[round(macro,6),round(dust,6)],'independent_macro_plus_dust_simulations':tests},sort_keys=True,indent=2))
