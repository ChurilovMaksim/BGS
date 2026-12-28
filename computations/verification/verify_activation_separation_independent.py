#!/usr/bin/env python3
"""Independent exact scalar Green-envelope, toral pulse and eligibility checks,
not a computation of the true nonlinear activation constant."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
from math import floor
import json
def ck(q,m):
 if not q:raise ValueError(m)
def green():
 a=F(1,3)
 def clusters(b,R):
  js=[i for i,z in enumerate(b) if z];m=len(b)
  if not js:return []
  gaps=[js[0]+m-js[-1]]+[j-i for i,j in zip(js,js[1:])]
  start=[i for i,g in enumerate(gaps) if g>R]
  if not start:return []
  out=[]
  for s in start:
   C=[js[s]];i=(s+1)%len(js)
   while i not in start:C.append(C[-1]+gaps[i]);i=(i+1)%len(js)
   l=C[0]-gaps[s];u=C[-1]+gaps[i]
   lo=(l+C[0])//2+1;hi=(C[-1]+u)//2
   out.append((lo,hi,C))
  return out
 ct=cuts=0;worst=F(0);pow3=[a**i for i in range(50)]
 for m in range(3,10):
  ker=[(pow3[d]+pow3[m-d])/(1-pow3[m]) for d in range(m)]
  for b in product((0,1),repeat=m):
   js=[j for j,t in enumerate(b) if t]
   for R in range(1,5):
    cc=clusters(b,R)
    if not cc:
     ck(not js or len(js)*R>=m,"no long gap forces density")
     continue
    ids=[]
    for lo,hi,C in cc:
     term=sum(sum(ker[(t-j)%m] for j in js)-sum(pow3[abs(t-j)] for j in C) for t in range(lo,hi+1))
     tails=sum((pow3[r-lo+1]+pow3[hi-r+1])/(1-a) for r in C)
     ck(term>=0 and tails>=0 and term+tails <= 20*pow3[R//2],"diameter-free two-sided Green tail")
     worst=max(worst,(term+tails)/pow3[R//2]);ct+=1;ids.extend(t%m for t in range(lo,hi+1))
    ck(sorted(ids)==list(range(m)),"midpoint cells cover a cyclic clock without multiplicity")
    cuts+=1
 return [ct,cuts,str(worst)]
def pulses():
 def mm(A,B):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*B)) for row in A)
 I=((1,0),(0,1));L=((3,-4),(-2,3));pw=[I]
 for _ in range(38):pw.append(mm(L,pw[-1]))
 cnt=tot=0
 for m in range(6,37):
  A=pw[m];D=((1-A[0][0],-A[0][1]),(-A[1][0],1-A[1][1]));det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
  J=4;grid=list(range(0,(m//J)*J,J));seen=set()
  for w in product((0,1),repeat=len(grid)):
   S={r for r,z in zip(grid,w) if z};u=sum(pw[m-1-r][0][0] for r in S);v=sum(pw[m-1-r][1][0] for r in S)
   x=F(D[1][1]*u-D[0][1]*v,det)%1;y=F(-D[1][0]*u+D[0][0]*v,det)%1
   ck((A[0][0]*x+A[0][1]*y)%1==x and (A[1][0]*x+A[1][1]*y)%1==y,"exact true periodic toral displacement")
   ck((x,y) not in seen,"separated subsets inject, centered summed pulses not needed");seen.add((x,y));cnt+=1
  tot+=len(grid)
 # Integer-valued Green solution zero on the torus can arise from arbitrary carries.
 es=[(1,0),(-3,2)];z=(0,0);visited=[]
 for u,v in es:
  z=(L[0][0]*z[0]+L[0][1]*z[1]+u,L[1][0]*z[0]+L[1][1]*z[1]+v);visited.append(z)
 ck(z==(0,0) and all(x%1==y%1==0 for x,y in visited),"ghost negative control")
 return [cnt,tot,1]
def visits():
 n=0
 # Rotations of a deterministic repeated word, not independent samples.
 for m in range(3,11):
  for bits in product((0,1),repeat=m):
   grid=range(0,(m//3)*3,3);v=[sum(bits[(r+t)%m] for r in grid) for t in range(m)]
   ck(sum(v)==len(grid)*sum(bits),"cyclic base occupancy")
   y=F(9,8);e=sum(y**h for h in v)/m
   ck(e**m>=y**sum(v),"Jensen without independent forcing");n+=1
 return n
print(json.dumps({"proof_sha256":"72296cfe2e2250f121ecce1785c3ffd3446923efa96690e53c9dd07f718ce614","cluster_envelopes_cyclic_covers_worst_ratio":green(),"exact_toral_pulse_subsets_grid_ghost_control":pulses(),"dependent_eligible_grid_jensen":visits(),"status":"PASS"},sort_keys=True))
