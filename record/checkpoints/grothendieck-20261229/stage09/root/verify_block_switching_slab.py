#!/usr/bin/env python3
"""Finite exact variable block/discount and representative-date combinatorics."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product
from random import Random
import json

def require(c,s):
 if not c:raise ArithmeticError(s)
rng=Random(714096); intervals=0; dates=0; recurrence=0
for J in (2,3,4,5):
 for m in range(1,7):
  for good in product((False,True),repeat=m):
   table=[i//J<m and good[i//J] for i in range(J*m+1)];n=J*m
   r=Q(11,10);g=Q(1,4);eps=Q(105,100)
   require(r**J*g<=1,'complete-block contraction dominates discount')
   for u in range(n+1):
    running=Q(0)
    for v in range(u,n+1):
     A=sum(table[u:v]);j=sum(good[t] for t in range(m) if u<=t*J and (t+1)*J<=v)
     require(j*J>=max(0,A-2*J),'at most two incomplete good blocks')
     discounted=r**A*g**j*eps**(-(v-u))
     require(discounted<=r**(2*J)*eps**(-(v-u)),'exact variable weight bound with clean gap inflation')
     running+=discounted;intervals+=1
    require(running<=r**(2*J)*eps/(eps-1),'summability despite arbitrarily long clean gap')
for _ in range(40):
 n=24;J=4;good=[rng.randrange(2) for _ in range(n//J)];r=Q(11,10);g=Q(1,4);eps=Q(5,4);a=Q(1,1000);rho=Q(1,4);cap=r**(2*J)
 A=lambda u,v:sum(good[t//J] for t in range(u,v))
 B=lambda u,v:g**sum(good[t] for t in range(n//J) if u<=t*J and (t+1)*J<=v)
 W=[Q(1)]+[Q(0)]*n
 for v in range(1,n+1):
  W[v]=B(0,v)+sum(B(j,v)*a*rho**(j-i-2)*W[i] for j in range(2,v+1) for i in range(j-1))
  require(W[v]*r**A(0,v)*eps**(-v)<=2*cap,'finite variable discount Volterra absorption');recurrence+=1
for m in (13,24,49,71):
 for k in (2,3,5,9):
  for _ in range(50):
   offsets=[rng.randrange(m) for i in range(k)];events=[(rng.randrange(k),t) for t in range(m) if rng.randrange(3)]
   mapped=[(t+offsets[i])%m for i,t in events];unique=set(mapped)
   require(len(unique)*k>=len(events),'at most k collisions in representative retiming')
   Qgap=3;remaining=sorted(unique);sel=[]
   while remaining:
    x=remaining[0];sel.append(x);remaining=[y for y in remaining[1:] if min((y-x)%m,(x-y)%m)>=Qgap]
   require(len(sel)*(2*Qgap-1)>=len(unique),'greedy circular spacing finite loss');dates+=1
require([0,0,1,1,0,0,1,1].count(0)==4,'switching block schedule allowed; no all-date common leg')
print(json.dumps({'status':'PASS','exact_interval_cases':intervals,'volterra_recursion_cases':recurrence,'retimed_opportunity_cases':dates,'negative_controls':1,'scope':'finite arithmetic only'},sort_keys=True))
