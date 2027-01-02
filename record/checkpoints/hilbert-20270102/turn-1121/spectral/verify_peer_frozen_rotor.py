#!/usr/bin/env python3
"""Independent constituents and adverse-tail controls for 680807fb. No stochastic limit from simulation."""
from fractions import Fraction as R
from itertools import combinations
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
import math,json,collections
if not __debug__: raise RuntimeError("fail closed")
cnt=collections.Counter()
def ck(k,y):
 if not y:raise AssertionError(k)
 cnt[k]+=1
# Exact drift comparison over every pair of two- to four-label ordered configurations, including ties in the maximizing difference.
for n in (2,3,4):
 xs=list(combinations(range(-5,5),n))
 def dr(v):return [sum(R(1,v[j]-v[k]) for k in range(n) if k!=j)/n for j in range(n)]
 d={v:dr(v) for v in xs}
 for x in xs:
  for a in xs:
   z=[a[j]-x[j] for j in range(n)]
   ck('exact_synchronous_max_and_min_drift',all((d[a][j]<=d[x][j] if z[j]==max(z) else True) and (d[a][j]>=d[x][j] if z[j]==min(z) else True) for j in range(n)))
# cot(·/2) drift remainder in interior chart; avoid direct float cancellation at machine zero.
import mpmath as mp
mp.mp.dps=65
for k in range(-400,401):
 if not k:continue
 y=mp.mpf(k)/400;ck('cot_vs_linear_generator',abs(mp.cot(y/2)/2-1/y)<=mp.mpf('.086')*abs(y))
rng=np.random.default_rng(202701024)
def haar(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*np.diag(r)/np.abs(np.diag(r))
def angles(U):return np.sort(np.angle(np.linalg.eigvals(U))%(2*np.pi))
def match(a,b):return min(np.max(np.abs(np.angle(np.exp(1j*(a-np.roll(b,k)))))) for k in range(len(a)))
for n in (3,7,13,22):
 quant=lambda x: .5+(x*np.sqrt(max(0,4-x*x))/4+np.arcsin(x/2))/np.pi
 q=np.r_[[brentq(lambda x:quant(x)-j/n,-2,2) for j in range(1,n)],2.]
 ck('exact_semicircle_center_shift',abs(sum(q)-2)<1e-10)
 for _ in range(8):
  V=haar(n);W=expm(1j*.002*(V+V.conj().T))@V;U=haar(n);s=.035; t=4*np.pi*np.pi*s/n
  d=np.exp(1j*np.sqrt(t)*(q-2/n));B=(V*d)@V.conj().T;C=(W*d)@W.conj().T
  l,r=angles(B@U),angles(C@U);a=match(l,r);cb=2*np.linalg.norm(d-1,np.inf)*np.linalg.norm(V-W,'fro')*np.pi/2
  ck('all_label_match_relative_generator',a<=cb+1e-12);dist=a*n/(2*np.pi)
  yy=np.arange(1024)*n/1024
  ker=lambda h:(np.exp(-h)+np.exp(-(n-h)))/(1-np.exp(-n))
  Z=lambda ang:ker(((ang[:,None]*n/(2*np.pi)-yy[None,:])%n)).sum(0)
  zu,zv=Z(l),Z(r)
  for p in (1,2.4,5):
   for K in (1,3,1e3):
    H=lambda z:z**p*np.minimum(1,z/K)
    a0=abs(np.log(H(zu).mean()/H(zv).mean()))
    ck('exact_frozen_positive_tail_log_Lipschitz',a0<=(p+1)*dist+1e-11)
print(json.dumps({'counts':cnt,'seed':202701024,'status':'bounded constituent replay only'},sort_keys=True,indent=2))
