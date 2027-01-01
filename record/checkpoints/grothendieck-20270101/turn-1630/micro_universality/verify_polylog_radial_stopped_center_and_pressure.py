#!/usr/bin/env python3
'''Finite discrete stopped-map multiplicity and power-parameter checks; no physical trajectory proof.''' 
import json, random
from fractions import Fraction as Q
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
for _ in range(500):
 n=R.randrange(2,80);perm=list(range(n));R.shuffle(perm);r=[Q(R.randrange(500,601),100) for j in range(n)];T=Q(5)**R.randrange(1,32)
 out={i:[] for i in range(n)}
 for x in range(n):
  y=x;P=Q(1);m=0
  while P<T:P*=r[y];y=perm[y];m+=1
  out[y].append((x,m,P));ck('stop_band_exact',T<=P<6*T)
 for y,L in out.items():
  ck('stop_at_most_two_preimages',len(L)<=2)
  if len(L)==2:ck('distinct_stop_times',[x[1] for x in L][0]!=[x[1] for x in L][1])
 # finite uniform measure pullback domination
 B=set(R.sample(range(n),R.randrange(1,n+1)))
 ck('stopped_measure_domination',sum(len(out[y]) for y in B)<=2*len(B))
for B in [2+Q(1,i) for i in range(1,300)]+[2+Q(1,10**20)]:
 v=Q(1,2);w=Q(1,2)+(B-2)/2
 ck('polylog_entropy_exponents_strict',w>v and v+w+1<B)
 ck('log_squared_pressure_strict',2-B<0)
# Actual graph path algebra at tiny gaps; finite rational proxy as earlier.
for gamma in [Q(3,4),Q(9,10),Q(99,100)]:
 for q in range(2,30):
  A=4;ck('tiny_gap_restore_exponent',-A*q+gamma*q<0)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite stopped map and exponent algebra only'},sort_keys=True))
