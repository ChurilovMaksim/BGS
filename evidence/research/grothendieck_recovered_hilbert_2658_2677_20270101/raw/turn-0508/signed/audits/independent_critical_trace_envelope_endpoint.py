#!/usr/bin/env python3
if not __debug__: raise RuntimeError('No optimized mode')
import math,json,numpy as np
from scipy.special import logsumexp
from scipy.optimize import brentq
R=np.random.default_rng(62572027); twopi=2*math.pi
narc=nvar=ncov=nquant=nall=ndet=0;worst=0
def req(t,s):
 if not t: raise ValueError(s)
for L in (1,3,7):
 for n in (16,32,64,128,256):
  js=np.arange(L,n+1); sinc=np.sinc(js/(n*math.pi));H=np.sum(1/js);bias=sum((1-sinc)/js);var=np.sum(2*(1-sinc)**2/js)
  req(0<=bias<.11 and 0<=var<.025,'uniform off-sinc drift and Gaussian variances');nvar+=1
  for rep in range(5):
   th=R.uniform(-math.pi,math.pi);g=(R.normal(size=len(js))+1j*R.normal(size=len(js)))/math.sqrt(2);w=g+np.exp(-1j*js*th)/np.sqrt(js)
   z0,v0=np.polynomial.legendre.leggauss(24);X=2*np.real(np.sum(w[:,None]*np.exp(1j*js[:,None]*(th+z0[None,:]/n))/np.sqrt(js[:,None]),axis=0))-H
   logarc=logsumexp(X+np.log(v0/2))-math.log(math.pi*n);ld=-H-math.log(math.pi*n)+2*np.sum(sinc/js)+2*np.real(np.sum(sinc*g*np.exp(1j*js*th)/np.sqrt(js)));req(logarc>=ld-2e-10,'true planted-arc Jensen normalizations');narc+=1
  for a in (1.11,1.4,1.9):
   v=a**(-2*js);kl=np.sum(-v-np.log1p(-v));req(kl<=sum(v*v)/(1-max(v)) and kl>=0,'variance perturbation cost');ncov+=1
# Explicit simple midpoint quantiles and true high-mode all-order BV control, including determinant targeting near branch cut.
for a,L,m in ((1.38,4,8),(1.6,3,8),(2.,3,7)):
 for n in (1501,2053,3011):
  j=np.arange(L,m+1); bn=1-1/(1+math.log(m));dm=2*bn*a**j/n;req(dm.sum()<.5,'smooth positive density floor');
  def cdf(x):return (x+np.sum((dm/j)*np.sin(j*x)))/twopi
  pts=np.array([brentq(lambda x:cdf(x)-(k+.5)/n,0,twopi,xtol=6e-15) for k in range(n)]);req(np.min(np.diff(pts))>0,'simple quantiles');prof=[]
  for k in range(1,64):
    p=np.exp(1j*k*pts).sum();ex=bn*a**k if k in j else 0;req(abs(p-ex)<=twopi*k and abs(p)<=a**k+1e-8,'finite exact all-mode BV ceiling');req(abs(p-ex)<5e-8 if k<=m else True,'finite unnormalized low moment convergence');nall+=1
  nquant+=1; des=R.uniform(-math.pi,math.pi);old=pts.sum();rot=np.angle(np.exp(1j*(des-old)))/n;req(abs(np.exp(1j*n*rot+1j*old)-np.exp(1j*des))<5e-12 and abs(rot)<=math.pi/n,'det fix');ndet+=1
print(json.dumps(dict(status='PASS finite tests only',proper_critical_planted_arc_Jensen=narc,sinc_bias_and_error_variance=nvar,circular_product_KL=ncov,simple_quantile_stages=nquant,all_mode_cap_spot_checks=nall,exact_determinant_rotations=ndet),sort_keys=True,indent=2))
