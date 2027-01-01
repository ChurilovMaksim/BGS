#!/usr/bin/env python3
"""Finite positive and signed analytic gamma saddle controls.
Numerics, not proof of actual native Fourier or geometric inputs."""
import numpy as np
from scipy.special import gammaln,digamma,logsumexp
from scipy.optimize import brentq
import mpmath as mp
import math,json
def check(x):
    if not x:raise RuntimeError('failed')
def ell(q,d,x,shift):
    return -x*np.log(q)+gammaln(q-(d-1)*x+shift)-gammaln(q-d*x+shift)
def ellp(q,d,x,shift):
    return -np.log(q)-(d-1)*digamma(q-(d-1)*x+shift)+d*digamma(q-d*x+shift)
poscases=0; pos_ratios=[]; pos_destroy=[]
for W in (1000,4000,16000,64000):
    d=100;q=d*W;D=int(W**.75);u=1.2
    for shift in (0,1):
      y=brentq(lambda y:ellp(q,d,D*u*np.exp(-y),shift)+y,0,.8)
      xs=D*u*np.exp(-y); pred=D*u*np.exp(-y)+ell(q,d,xs,shift)+y*xs
      n=np.arange(0,min(W-2,8*D))
      val=logsumexp(n*np.log(D*u)-gammaln(n+1)+ell(q,d,n,shift))
      ratio=math.exp(val-pred); check(.65<ratio<1.6);pos_ratios.append(ratio);pos_destroy.append(math.exp(val-D*u) if val-D*u>-740 else 0.); poscases+=1
# signed H=exp(-Dz), alternating coefficients direct high precision.
mp.mp.dps=360; negcases=0; neg_ratios=[]; neg_destroy=[]
for W,D in ((1200,80),(3000,120),(8000,200)):
  d=100;q=d*W;u=mp.mpf('1.05')
  for shift in (0,1):
    y=mp.findroot(lambda y:-mp.log(q)-(d-1)*mp.digamma(q-(d-1)*(-D*u*mp.exp(-y))+shift)+d*mp.digamma(q-d*(-D*u*mp.exp(-y))+shift)+y,(-mp.mpf('.4'),mp.mpf('0')))
    xs=-D*u*mp.exp(-y)
    pred=-D*u*mp.exp(-y)-xs*mp.log(q)+mp.loggamma(q-(d-1)*xs+shift)-mp.loggamma(q-d*xs+shift)+y*xs
    # mpmath exact alternating sum via recurrence of coefficient; gamma ratios.
    vals=[];base=mp.mpf(1)
    for n in range(0,min(W-2,8*D+100)):
      if n:base*=(-D*u)/n
      vals.append(base*mp.exp(-n*mp.log(q)+mp.loggamma(q-(d-1)*n+shift)-mp.loggamma(q-d*n+shift)))
    got=mp.fsum(vals);check(got>0);ratio=float(got/mp.exp(pred));check(.65<ratio<1.6);neg_ratios.append(ratio);neg_destroy.append(float(mp.log(got)+D*u));negcases+=1
print(json.dumps(dict(status='PASS',positive_cases=poscases,negative_alternating_cases=negcases,positive_ratios=pos_ratios,negative_ratios=neg_ratios,old_naive_real_ratio_min=min(pos_destroy),negative_log_shift=neg_destroy),sort_keys=True))
