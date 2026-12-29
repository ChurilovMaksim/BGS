#!/usr/bin/env python3
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
from itertools import product
from collections import Counter
from hashlib import sha256
from pathlib import Path
getcontext().prec=85
s=Path(__file__).parent.parent/'handoff/pressure29/native_native_band_local_pressure_and_cubic_cancellation.md'
if sha256(s.read_bytes()).hexdigest()!='ac234e5a6e80047c39a791084a5e577e98f375f81349ccf2086e7fa41bef2d2d':raise RuntimeError('source changed')
C=Counter()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
# Every arbitrary atomic input, with optimal terminal-interval excess, then a monotone test.
for n in range(1,7):
 for m in product((0,1,2),repeat=n):
  e=max([0]+[sum(m[i:])-(n-i) for i in range(n)])
  for h in range(1,n+1):
   x=[max(F(0),F(1,n)-F(1,2*h+i+1)) for i in range(n)]
   actual=sum(a*b for a,b in zip(m,x));ck(actual<=sum(x)+e*x[-1],'localized-terminal-majorant-no-pointwise-domination')
# Exact scalar pressure versus independent Taylor integral bound, including ridiculously shrinking eps.
for digits in range(1,23):
 for num in (1,3,7):
  ep=D(num)/D(10)**digits;I=(1+ep/2)*(1+ep).ln()-ep
  ck(ep**3/(12*(1+ep)**2)-D('1e-82')<=I<=ep**3/12+D('1e-82'),'exact-integrated-cubic-rational-envelope')
# Direct mark signs with genuine h-tail truncation, independent of assumed h=0.
for data in product((-3,-1,0,2,4),repeat=4):
 V=sum(map(abs,data));J=sum(data)
 if J<=0:continue
 neg=sum(max(-x,0) for x in data);pos=sum(max(x,0)for x in data)
 ck(pos-neg==J and pos+neg==V and F(pos,V)==(1+F(J,V))/2,'true-variation-positive-negative-normalization')
 for h in range(1,len(data)):
  ck(abs(F(sum(data[:h]),J)-1)<=F(sum(abs(x)for x in data[h:]),J),'relative-truncation-needs-true-nonzero-J')
print(dict(C))
