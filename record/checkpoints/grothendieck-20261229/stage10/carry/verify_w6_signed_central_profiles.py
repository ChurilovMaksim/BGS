#!/usr/bin/env python3
"""Exact transfer identities, stable-angle budgets, true Laguerre recurrences,
and central negative controls; no artificial x is a purported native clock."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
from math import comb,factorial,sqrt,cos,sin,exp,erf,pi
import json
def ck(q,s):
 if not q:raise ValueError(s)
def exact():
 nrec=nh=0
 for x in (F(0),F(1,19),F(5,2),F(17,4),F(30)):
  vals=[sum(F(comb(n,j)*(-x)**j,factorial(j)) for j in range(n+1)) for n in range(31)]
  for n in range(1,30):
   a,b,v=vals[n],vals[n-1],vals[n+1];c=1-x/(2*(n+1))
   ck((n+1)*v==(2*n+1-x)*a-n*b and (n+1)*(v-2*c*a+b)==b-a,"literal three-term rotation with residual")
   ck(a!=0 or v!=0,"consecutive-root backward obstruction");nrec+=1
 for n in range(9,43):
  for x in (F(1,10**12),F(1,7),F(2),F(n,3),F(n,2)):
   c=1-x/(2*(n+1));d=1-x/(2*(n+2));s2=1-c*c;t2=1-d*d
   for a,b in product(range(-3,4),repeat=2):
    if a==b==0:continue
    cur=F(a*a+b*b-2*c*a*b,s2);f=((2*n+1-x)*a-n*b)/(n+1)
    nxt=F(f*f+a*a-2*d*a*f,t2)
    ck(abs(nxt-cur)<=F(5,n)*cur,"O(1/n) exact squared metric defect despite possibly tiny sin theta")
    nh+=1
 return {"exact_series_recursions":nrec,"adversarial_rotating_norm_budgets":nh}
def lag(m,x):
 a=[1.,1.-x]
 for n in range(1,m):a.append(((2*n+1-x)*a[-1]-n*a[-2])/(n+1))
 return a
def node(n):
 lo,hi=0.,2./n;ck(lag(n,hi)[-1]<0,"genuine low moving-zero bracket")
 for _ in range(56):
  z=(lo+hi)/2
  if lag(n,z)[-1]>0:lo=z
  else:hi=z
 return (hi+lo)/2
def distribution(r,x):
 n=r//2;L=lag(r,x);b=[0.]*(r+1);b[n]=1.
 for i in range(n,r):b[i+1]=b[i]*(r-i)/(i+1)
 for i in range(n,0,-1):b[i-1]=b[i]*i/(r-i+1)
 norm=sum(b);b=[u/norm for u in b]
 scale=sqrt(r);s=[(q-n)/scale for q in range(r+1)]
 pos=[max((1 if q%2==0 else -1)*l,0.)*v for q,(l,v) in enumerate(zip(L,b))]
 neg=[max((-1 if q%2==0 else 1)*l,0.)*v for q,(l,v) in enumerate(zip(L,b))]
 def summary(w):
  t=sum(w)
  return [sum(v for v,z in zip(w,s) if z<=cut)/t for cut in (-1.,-.5,0.,.5,1.)],sum(v*z*z for v,z in zip(w,s))/t,t
 return summary(pos),summary(neg),L[n],L[n-1]
def compare():
 samples=[];tests=0;worst=0.
 for r,x,kind in [(2048,0.,"zero"),(4096,0.,"node"),(8192,.15,"bounded"),(4096,2.4,"bounded"),(16384,3.8,"bounded"),(16384,64.,"large"),(65536,170.,"large")]:
  if kind=="node":x=node(r//2)
  p,n,v,w=distribution(r,x);M=sqrt(v*v+r*(v-w)**2);a=v/M;b=sqrt(r)*(v-w)/M
  if kind=="large":
   c=1-x/(2*(r//2+1));R=sqrt(v*v+(c*v-w)**2/(1-c*c));target=[(1+erf(s*sqrt(2)))/2 for s in (-1.,-.5,0.,.5,1.)]
   ck(abs((p[2]+n[2])/R-2/pi)<.025,"normalized rotating |cos| mass")
  else:
   omega=sqrt(2*x);grid=[j/500 for j in range(-2500,2501)]
   weight=[exp(-2*t*t)*abs(a*cos(omega*t)+(b*sin(omega*t)/omega if omega else b*t)) for t in grid]
   target=[sum(q for t,q in zip(grid,weight) if t<=cut)/sum(weight) for cut in (-1.,-.5,0.,.5,1.)]
   if kind=="node":
    ck(abs(a)<1e-7 and min(p[1],n[1])>.47 and max(p[1],n[1])<.53,"true moving zero gives |s| Gaussian, not Gaussian variance")
   if kind=="zero":ck(abs(p[1]-.25)<1e-9 and abs(n[1]-.25)<1e-9,"exact binomial parity variance")
  err=max(abs(y-z) for yy in (p[0],n[0]) for y,z in zip(yy,target));ck(err<.06,"both signed measures agree with central profile within finite tolerance")
  ck(max(abs(z-y) for y,z in zip(p[0],n[0]))<.055,"parity split negative control")
  worst=max(worst,err);tests+=2*len(target);samples.append([r,kind,round(x,10),round(err,6),round(p[1],5),round(n[1],5)])
 return {"cdf_tests":tests,"worst_absolute_cdf_error":round(worst,6),"orders_parameters_and_computed_second_moments":samples}
print(json.dumps({"proof_sha256":"be41f53c3538d0af091af4d239f2d0bcdefd2c364bdbb6fa0629d499eab030a2","algebra":exact(),"central_examples":compare(),"status":"PASS"},sort_keys=True))
