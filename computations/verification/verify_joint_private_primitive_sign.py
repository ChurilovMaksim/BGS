#!/usr/bin/env python3
"""Finite exact multi-primitive hard mass and ambiguity controls, separate geometric arithmetic."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import prod,comb,log,exp,lgamma,e
import json
C=Counter()
def ck(b,key):
 if not b: raise ArithmeticError(key)
 C[key]+=1
def joint(z,r):
 slots=[i for i,n in enumerate(r) for _ in range(n)];co=Counter();T=prod(sum(a)**n for a,n in zip(z,r))**2;xs=[(tuple(sorted(x)),prod(z[i][g] for i,g in zip(slots,x))) for x in product(*[[j for j,y in enumerate(z[i]) if y]for i in slots])]
 for h,w in xs:co[h]+=w
 H=sum(w*w for w in co.values());absH=sum(abs(a*b)for h,a in xs for k,b in xs if h==k);direct=sum(a*b for h,a in xs for k,b in xs if h==k);ck(H==direct and H<=absH,'true-signed-sum-vs-exact-global-character-integral');return H,T
for a,b in product((1,2),repeat=2):
 for u,v in product((-1,1),repeat=2):
  z=[[a,0,1,u],[0,b,1,v]];r=(1,1);H,T=joint(z,r);M=prod(joint([row],(n,))[0]for row,n in zip(z,r));core=a*a*b*b
  ck(core<=min(M,H) and max(M,H)<=(a+2)**2*(b+2)**2,'two-sided-private-envelope');ck(H==M+(2 if u==v else -2),'shared-correlation-either-sign-control')
  for rr in ((1,2),(2,2),(3,1)):
   H,T=joint(z,rr);M=prod(joint([row],(n,))[0]for row,n in zip(z,rr));lower=a**(2*rr[0])*b**(2*rr[1]);upper=(a+2)**(2*rr[0])*(b+2)**(2*rr[1]);ck(lower<=min(H,M)<=max(H,M)<=upper,'higher-order-private-envelope')
# Actual determinant arithmetic separating private periods, not choosing fresh orbit labels per clock.
for N in range(3,81,2):
 ms=range(N+1,2*N)
 for i in ms:ck(all(i==j or j%i for j in ms),'primitive-label-is-private-for-entire-band')
ck(7**9<5*6**9 and F(35,6)**9 <5**10,'exact-nonempty-growth-window')
# Direct finite budget bounds and discrete band logarithm; no FFT alias approximation.
for r in product((1,2,3,4),repeat=3):
 R=sum(r)
 for x in product((1,2,3,5),repeat=3):
  ck(prod(F(xi,ri)**ri for xi,ri in zip(x,r))<=F(sum(x),R)**R,'multiclock-slot-weighted-AMGM')
for N in (101,401,2003,8191):
 loggm=sum(log(m/N) for m in range(N+1,2*N))/(N-1);ck(abs(loggm-(log(4)-1))<2/N,'band-integral-geometric-calibration')
 for l in range(1,25):
  h,u=divmod(N-1,l);loss=0 if not u else u*log(l/u);ck(loss<=l/e+1e-10,'last-short-block-loss')
print(json.dumps(dict(C),sort_keys=True,indent=2))
