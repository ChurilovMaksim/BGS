#!/usr/bin/env python3
"""Exact once-counted/tilt controls, numerical saddle, birthday, and Gaussian TV controls."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from itertools import product
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import factorial as fa,comb,prod,exp,log,sqrt,lgamma,pi,erf
from decimal import Decimal as D, getcontext
import json
getcontext().prec=55
C=Counter()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
def comps(r,n):
 if n==1:yield (r,);return
 for j in range(r+1):
  for h in comps(r-j,n-1):yield (j,)+h
for w in ((1,1),(2,3),(1,3,5),(2,1,1,3)):
 n=len(w);q=tuple(F(v,sum(w)) for v in w);prev=F(1)
 for r in range(1,6):
  ids=Counter(tuple(sorted(X)) for X in product(range(n),repeat=r));M=sum(F(z*z)*prod(q[g] for g in gset) for gset,z in ids.items());coef=F();qsum=F();ee=F()
  for h in comps(r,n):
   prob=F(fa(r),prod(fa(a) for a in h))*prod(v**a for v,a in zip(q,h));entropy=F(1,prod(fa(a) for a in h));qsum+=prob*entropy
   x=prod(v**a/(fa(a)**2) for v,a in zip(q,h));coef+=x
   for t in (F(1,3),F(2),F(17,5)):
    ck(x*t**r==prod((t*v)**a/(fa(a)**2) for v,a in zip(q,h)),'conditional-count-tilt-cancellation')
   ee+=prob*sum(comb(a,2) for a in h)
  ck(M==fa(r)**2*coef and M/fa(r)==qsum,'direct-once-only-vs-Bessel-coefficient');ck(qsum<=prev,'factorial-penalty-monotone');prev=qsum
  ck(ee==comb(r,2)*sum(v*v for v in q),'true-iid-energy-pair-count')
# r-scaled coefficients of F(x/D)^D, no evaluation/type or proximity imposed on Bessel roots.
def uniformW(n,r):
 W=[D(1)];d=D(n)
 for m in range(1,r+1):
  s=sum(D((n+1)*j-m)/D(m)*D(comb(m,j))/(d**j*D(fa(j)))*W[m-j] for j in range(1,m+1));W.append(s)
 return W[-1]
for lam in (0.25,1,4,9):
 deviations=[]
 for r in (12,30,60,120):
  n=round(r*r/lam);W=uniformW(n,r);deviations.append(abs(-log(float(W))-lam/4));ck(0<float(W)<1,'finite-dilute-penalty-positive')
 ck(deviations[-1]<deviations[0] and deviations[-1]<.05,'critical-exp-minus-lambda-over-four')
# Float diagnostics only. Bessel probabilities are evaluated by positive recurrence around their mode.
def bdist(v):
 n=max(0,int(sqrt(v)));a={n:1.};cur=1.
 for j in range(n,0,-1):cur*=j*j/v;a[j-1]=cur
 cur=1.;j=n
 while cur>1e-18 or j<n+3:
  j+=1;cur*=v/(j*j);a[j]=cur
 Z=sum(a.values());return [a.get(i,0)/Z for i in range(j+1)]
def avar(p):
 m=sum(i*x for i,x in enumerate(p));return m,sum((i-m)**2*x for i,x in enumerate(p))
def conv(p,q):
 t=[0.]*(len(p)+len(q)-1)
 for i,u in enumerate(p):
  if u>1e-22:
   for j,v in enumerate(q):t[i+j]+=u*v
 return t
def power(p,n):
 a=[1.]
 for i in range(n):a=conv(a,p)
 return a
def normalTV(t):
 if t==0:return 0.
 if t==1:return 1.
 x=sqrt(-(1-t)*log(1-t)/t);return erf(x/sqrt(2*(1-t)))-erf(x/sqrt(2))
for n,r in ((3,24),(12,36),(24,48),(60,120),(96,192)):
 lo,hi=0.,max(2,4*(r/n+1)**2)
 for _ in range(60):
  v=(lo+hi)/2;p=bdist(v)
  if avar(p)[0]*n<r:lo=v
  else:hi=v
 p=bdist((lo+hi)/2);mean,var=avar(p);g=power(p,n);V=n*var;ck(.46*r<V<=r*(1+1e-12),'saddle-variance-comparable-to-order');ck(abs(g[r]*sqrt(2*pi*V)-1)<.025,'direct-lattice-probability-vs-unrestricted-saddle')
 for k in sorted({0,1,n//3,n//2,n-1,n}):
  a,b=power(p,k),power(p,n-k);tv=sum(max((b[r-j]/g[r] if 0<=r-j<len(b) else 0)-1,0)*x for j,x in enumerate(a));target=normalTV(k/n)
  ck(0<=tv<=1+1e-12,'conditioned-count-likelihood-TV')
  if r>=48 and .2<k/n<.8:ck(abs(tv-target)<.035,'intermediate-observed-variance-gaussian-TV-limit')
  if k==n:ck(abs(tv-(1-g[r]))<1e-12,'observing-all-counts-is-not-independent')
print(json.dumps(dict(C),sort_keys=True,indent=2))
