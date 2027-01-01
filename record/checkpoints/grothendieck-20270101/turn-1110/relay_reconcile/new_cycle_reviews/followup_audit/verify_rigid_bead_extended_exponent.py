#!/usr/bin/env python3
"""Exact rational exponent-region and dyadic aligned-decomposition controls only."""
if not __debug__: raise RuntimeError('refuse optimized mode')
from fractions import Fraction as F
import json, random
count=0;rows=[]
for v in [F(i,1000) for i in range(586)]+[F(1,2),F(5857,10000),F(58578,100000),F(585786,1000000)]:
 assert (1-v)*(3-v)>1
 for n in range(4,100):
  eps=F(1,2**n);p=3-v-eps;q=F(5,4) if v<F(1,2) else (3-v)/2-eps
  eta=q-(q+1)/p
  lo=v/2;hi=min(eta,q/4)
  if p>2 and 1<q<=F(5,4) and 2*q<3-v and q<2-v and hi>lo:
   m=(hi+lo)/2
   assert p+v-3<0 and eta>m>v/2 and 2*m<q/2
   count+=1
   if v in [F(0),F(1,2),F(585786,1000000)]:rows.append({'v':str(v),'p':str(p),'q':str(q),'m':str(m),'eta':str(eta)})
   break
 else:raise AssertionError(v)
adverse=0
for v in [F(i,1000) for i in range(586,1000)]:
 assert (1-v)*(3-v)<1
 limeta=1-v/2-1/(3-v)
 assert limeta<=v/2;adverse+=1
# Every j in aligned max decomposition uses at most one increment per scale.
rng=random.Random(20270101);decomp=0
for n in range(2,12):
 R=2**n;d=[F(rng.randrange(-1000,1001),17) for j in range(2*R+1)]
 for j in range(2*R+1):
  current=0;terms=[];lengths=[]
  for l in range(n+1,-1,-1):
   step=2**l
   if j & step:
    assert current%step==0 and current+step<=2*R
    terms.append(d[current+step]-d[current]);lengths.append(step);current+=step
  assert current==j and len(lengths)==len(set(lengths)) and sum(terms,F(0))==d[j]-d[0]
  decomp+=1
print(json.dumps({'status':'PASS','scope':'exact rational parameter conditions and finite binary aligned increment identities, no infinite invariant-law proof','positive_parameter_controls':count,'limiting_region_adverse':adverse,'aligned_decompositions':decomp,'sample_params':rows},sort_keys=True,indent=2))
