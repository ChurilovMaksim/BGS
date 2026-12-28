#!/usr/bin/env python3
"""Finite diagnostics of p-adic weighted Fourier sum and positive squared
Fejer kernel; scalar charge theorem's native dynamics are not simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import math, numpy as np
checks=[0,0,0]
maxrat=0.;maxfirst=0.
def v(k,p):
 s=0
 while k%p==0:k//=p;s+=1
 return s
for p in (3,5,7,41):
 s=F(0)
 for H in range(1,1401):
  s+=F(p**(2*v(H,p)),H)
  if H in (1,2,3,7,40,41,42,80,81,82,120,400,700,1400):
   regroup=F(0);powp=1
   while powp<=H:
    regroup+=powp*sum((F(1,a) for a in range(1,H//powp+1) if a%p),F(0));powp*=p
   assert regroup==s
   assert s<=H*F(8,1)
   maxrat=max(maxrat,float(s/H));checks[0]+=1
for H in range(2,81):
 f={j:F(H-abs(j),H) for j in range(1-H,H)}
 c={k:sum((f[j]*f.get(k-j,F(0)) for j in f),F(0)) for k in range(2-2*H,2*H-1)}
 assert c[0]==F(2*H*H+1,3*H)
 assert all(F(0)<=x<=c[0] for x in c.values());checks[1]+=len(c)
 if H in (2,3,4,8,12,16,24,32,48,64,80):
  theta=np.linspace(-np.pi,np.pi,8193);ff=np.ones_like(theta)*H;ok=np.abs(theta)>1e-14
  ff[ok]=(np.sin(H*theta[ok]/2)/np.sin(theta[ok]/2))**2/H
  K=ff**2/float(c[0]);mass=np.trapezoid(K,theta)/(2*np.pi);first=np.trapezoid(np.abs(theta)*K,theta)/(2*np.pi)
  assert abs(mass-1)<1e-10 and first*H<10
  maxfirst=max(maxfirst,first*H);checks[2]+=1
print('PASS exact p-adic regrouping/linear bound, exact Fejer-square coefficients, numerical normalized first moment:',checks,'max ratios',maxrat,maxfirst)
