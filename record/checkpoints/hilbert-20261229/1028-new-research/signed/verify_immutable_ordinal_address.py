#!/usr/bin/env python3
"""Independent exact floating-variable implementation, including incompatible phase orders."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
from collections import Counter
from itertools import product
import json
hist=Counter()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 hist[key]+=1
def null(a,n):
 x=[list(map(F,row)) for row in a];piv=[];y=0
 for j in range(n):
  pivot=next((i for i in range(y,len(x)) if x[i][j]),None)
  if pivot is None:continue
  x[pivot],x[y]=x[y],x[pivot];den=x[y][j];x[y]=[v/den for v in x[y]]
  for i in range(len(x)):
   if i!=y and x[i][j]:v=x[i][j];x[i]=[aa-v*bb for aa,bb in zip(x[i],x[y])]
  piv.append(j);y+=1
  if y==len(x):break
 free=next(j for j in range(n) if j not in piv);v=[F()]*n;v[free]=1
 for i,j in enumerate(piv):v[j]=-x[i][free]
 ck(any(v) and all(sum(x*y for x,y in zip(row,v))==0 for row in a),'exact-weighted-nonzero-null-direction');return v

def split(Y,rows,t):
 y={i:F(1,2) for i in Y};active=set(Y)
 while active:
  big=[row for row in rows if sum(row.get(i,0)!=0 for i in active)>t]
  ck(len(big)<len(active),'strict-large-row-incidence')
  if not big:
   for h,i in enumerate(sorted(active)):y[i]=F(h%2)
   break
  col=sorted(active)[:1+len(big)];v=null([[row.get(i,0) for i in col] for row in big],len(col));a=min((1-y[i])/c if c>0 else -y[i]/c for i,c in zip(col,v) if c)
  for i,c in zip(col,v):y[i]+=a*c
  ck(all(0<=y[i]<=1 for i in col),'endpoint-stays-inside-cube');s={i for i in col if y[i] in (0,1)};ck(bool(s),'at-least-one-frozen');active-=s
 C={i for i in Y if y[i]};
 for row in rows:ck(abs(sum(row.get(i,0) for i in C)-F(sum(row.get(i,0) for i in Y),2))<=t,'one-step-all-rank-intervals')
 return C,set(Y)-C
for n in (33,79,127):
 for l in (1,2):
  h=(n-1).bit_length();X=range(n);s=2**h;orders=[sorted(X,key=lambda a:((a*(2*k+5)+7*k)%n,a)) for k in range(l)];weights=[[1+((a*a+2*j*a+7*k)%11) for a in X] for j,k in product(range(l),range(2))];weights=[list(map(lambda x:F(x,11),a)) for a in weights];rows=[]
  for j,order in enumerate(orders):
   for weight in weights[2*j:2*j+2]:
    for lev in range(h+1):
     span=2**lev
     for start in range(0,s,span):rows.append({i:weight[i] for i in order[start:start+span]})
  t=2*l*(h+1);ck(all(sum(i in a for a in rows)<=t for i in X),'column-sparsity-for-all-contexts')
  cells=[set(X)]
  for dep in range(1,5):
   cells=[c for Y in cells for c in split(Y,rows,t)];K=2**dep
   ck(len(set().union(*cells))==n and sum(map(len,cells))==n,'one-dimension-independent-nested-address')
   for c in cells:
    for j,order in enumerate(orders):
     for w in weights[2*j:2*j+2]:
      discrepancy=F()
      for i in order:
       discrepancy+=w[i]*(F(i in c)-F(1,K));ck(abs(discrepancy)<=2*t*(h+1),'every-ordinal-prefix-and-address-depth')
# A phase order not fixed in advance may deliberately reveal signs of addresses.
for n in (16,32,64):
 first=list(range(n));color=[i%2 for i in first];after=sorted(first,key=lambda i:color[i],reverse=True);half=after[:n//2];ck(sum(color[i] for i in half)-F(len(half),2)==F(n,4),'unprescribed-order-counterexample')
print(json.dumps(dict(hist),sort_keys=True,indent=2))
