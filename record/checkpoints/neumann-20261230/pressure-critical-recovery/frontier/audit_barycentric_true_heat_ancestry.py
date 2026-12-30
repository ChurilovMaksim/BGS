"""Finite independent controls for angular ancestry, not a proof of the limiting law."""
import math,json,sys
if not __debug__ or sys.flags.optimize:raise SystemExit("unoptimized Python required")
import numpy as np
from scipy.optimize import brentq
from collections import Counter
cnt=Counter();worst={}
def ck(k,x):
 if not x:raise ArithmeticError(k)
 cnt[k]+=1
def err(k,x,b):
 v=float(np.max(np.abs(x)));worst[k]=max(worst.get(k,0),v);ck(k,v<b)
xs=[np.array([.19]),np.array([.06,.06,2.4]),np.array([.11,.75,1.3,1.6,4.0,4.9]),np.array([.17,1.27,1.27003,1.2701,5.17])]
def free(ang,t,z):
 a=np.exp(1j*ang); z=np.atleast_1d(z)
 def F(w):return ((a+w[:,None])/(a-w[:,None])).mean(axis=1)
 if t==0:return F(z)
 w=z*np.exp(-t/2)
 for _ in range(90):
  f=F(w);fp=(2*a/(a-w[:,None])**2).mean(axis=1);ex=np.exp(-t*f/2)
  change=(w-z*ex)/(1+t/2*z*ex*fp)
  if np.max(abs(change))<4e-15:break
  w=w-change
 err('subordination-implicit-residual',w-z*np.exp(-t*F(w)/2),5e-14)
 return F(w)
def rad(ang,s,y):
 return (np.sinh(y)/(2*np.sin((s-ang)/2)**2+2*np.sinh(y/2)**2)).mean()
for a in xs:
 for t0,t1,t2 in [(0,.17,.43),(.12,.25,.71),(.19,.42,.90),(.31,.43,.65)]:
  for q in [.29,.50,.68]:
   theta=np.arange(1024)*2*np.pi/1024; z=q*np.exp(1j*theta)
   f2=free(a,t2,z); w12=z*np.exp(-(t2-t1)*f2/2); w02=z*np.exp(-(t2-t0)*f2/2)
   f1=free(a,t1,w12);f0=free(a,t0,w02)
   err('nested-Herglotz-values',f1-f2,8e-13);err('composed-analytic-maps',w12*np.exp(-(t1-t0)*f1/2)-w02,8e-14)
   for k in range(1,12):
    err('exact-Cauchy-Fourier-unconditional',np.mean((w02/z)**k)-np.exp(-(t2-t0)*k/2),1e-12)
    err('Haar-output-marginal',(w02**k).mean(),1e-12)
   ck('conditional-increment-not-independent',np.abs(w02/z-np.exp(-(t2-t0)/2)).max()>1e-5)
  for s in np.linspace(.002,2*np.pi-.001,73):
   target=2/t2;threshold=(1/(2*np.sin((s-a)/2)**2)).mean()
   b=0 if threshold<=target else brentq(lambda y:rad(a,s,y)/y-target,8e-13,max(3.,t2+2),xtol=5e-15)
   for h in [.000023,.041,.18]:
    r=rad(a,s,b+h)
    ck('true-ancestral-smoothed-error' if b else 'true-vacuum-error',abs(r-2*b/t2)<=2*h/t2+1e-12)
    if b:ck('radial-positive-saddle-ratio',r+1e-13>=b/(b+h)*2*b/t2 and r<= (b+h)/b*2*b/t2+1e-13)
# Exact model of non-uniform integrability, conditional Jensen, strict concavity and loss at a fixed mark.
from fractions import Fraction as Q
for n in [3,5,11,101,503]:
 for p in [Q(1,9),Q(1,3),Q(4,5)]:
  for i0,i1 in [(0,1),(Q(1,2),Q(5,2)),(2,0)]:
   d=p*i0+(1-p)*i1+Q(1,3);rn=3*n;hi=Q(rn,3)
   ck('rare-tail-retains-finite-barycenter',p*i0+(1-p)*i1+hi/rn==d)
   for c in [Q(1,100),Q(1,2),Q(1),Q(10)]:
    ck('all-bounded-cap-orders-after-loss',p*min(i0,c)+(1-p)*min(i1,c)<=min(d,c))
   ck('sole-strict-statistic-detects-lost-mass',p*(-math.expm1(-float(i0)))+(1-p)*(-math.expm1(-float(i1)))< -math.expm1(-float(d)))
print(json.dumps({'total':sum(cnt.values()),'cases':dict(sorted(cnt.items())),'worst':worst,'scope':'independent subordination harmonic identities, conditional first moment including deterministic vacuum arcs and non-UI negative controls; no finite validation of ergodicity or microscopic Sine'},indent=2,sort_keys=True))
