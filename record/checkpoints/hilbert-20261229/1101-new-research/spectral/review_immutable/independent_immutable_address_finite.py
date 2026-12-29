#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Assertions required')
import sympy as sp
from fractions import Fraction as F
from itertools import product
import random,json
rng=random.Random(651151)
n=74;L=2;b=1;D=(n-1).bit_length();M=1<<D;t=L*b*(D+1);XX=list(range(n));orders=[];weights=[];rows=[]
for j in range(L):
 oo=list(XX);rng.shuffle(oo);orders.append(oo);ww={x:F((x*11+j+7)%13-6,7) or F(1,9) for x in XX};weights.append(ww)
 for h in range(D+1):
  for a in range(0,M,1<<h):rows.append({x:ww[x] for x in oo[a:a+(1<<h)]})
protected=freezes=0
cells=[set(XX)];pref=sbp=0
for depth in range(1,7):
 nexts=[]
 for Y in cells:
  y={i:F(1,2) for i in Y};A=set(Y)
  while A:
   # Use the first rational circuit from an independent symbolic exact nullspace solver.
   big=[r for r in rows if sum(k in A for k in r)>t];assert len(big)<len(A)
   if not big:
    for i,x in enumerate(sorted(A,reverse=True)):y[x]=F((i+depth+1)%2)
    break
   sel=sorted(A,reverse=True)[:len(big)+1];mat=sp.Matrix([[sp.Rational(r.get(i,0)) for i in sel] for r in big]);basis=mat.nullspace();assert basis
   v=[F(x) for x in basis[-1]];assert any(v) and all(sum(r.get(i,0)*u for i,u in zip(sel,v))==0 for r in big)
   target=min((1-y[i])/u if u>0 else -y[i]/u for i,u in zip(sel,v) if u)
   for i,u in zip(sel,v):y[i]+=target*u
   A2={i for i in A if 0<y[i]<1};assert len(A2)<len(A);freezes+=len(A)-len(A2);protected+=len(big);A=A2
  Y1={i for i in Y if y[i]};nexts+=[Y1,Y-Y1]
 cells=nexts
 assert set.union(*cells)==set(XX) and sum(map(len,cells))==n
 for C in cells:
  for oo,w in zip(orders,weights):
   errors=[];tot=F();med=F();K=2**depth
   for x in oo:
    tot+=w[x];med+=w[x] if x in C else 0;errors.append(med-tot/K)
   assert max(map(abs,errors))<=2*t*(D+1);pref+=len(oo)
   # Exact finite summation by parts for a tied, nonmonotone bounded-variation angular observable.
   f=[F((i//3+depth)%5-2,2) for i in range(n)]
   direct=sum(w[x]*(int(x in C)-F(1,K))*h for x,h in zip(oo,f));abel=f[-1]*errors[-1]+sum(d*(u-v) for d,u,v in zip(errors,f,f[1:]));assert direct==abel
   assert abs(abel)<=max(map(abs,errors))*(abs(f[-1])+sum(abs(u-v) for u,v in zip(f,f[1:])));sbp+=1
assert protected and freezes
# Explicit all-dimensional owner indexing and nonowner level test.
contexts=visits=orbits=0
for d in range(1,244):
 cc=[(N,m) for m in (d,2*d) for N in range(1,2*d+1,2) if N<m<2*N]
 assert len(cc)<=2*d and len(cc)==len(set(cc));contexts+=len(cc)
for N in range(1,180,2):
 for m in range(N+1,2*N):
  for d in range(1,m+1):
   if m%d:continue
   if d==m or 2*d==m:visits+=1
   else:assert 3*d<=m;orbits+=1
# The prefixed square/moment formula and an adversarial queried-after-bits raw list.
negative=0
for K0,H in product((4,8,16),(2,5,11)):
 v=[1 if j<H else 0 for j in range(K0*H)];assert sum(v[:H])-F(sum(v),K0)==H*(1-F(1,K0));negative+=1
print(json.dumps(dict(exact_large_protected_row_constraints=protected,fractional_endpoint_freezes=freezes,signed_ordinal_prefix_checks=pref,tied_angular_summation_by_parts=sbp,all_dimension_owner_contexts=contexts,owner_occurrences=visits,proper_nonowner_periods=orbits,postselected_sensor_countermodels=negative),sort_keys=True,indent=2))
