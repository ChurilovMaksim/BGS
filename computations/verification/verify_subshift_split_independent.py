#!/usr/bin/env python3
"""Independent finite chronology, graph and transfer controls; not a FUP proof."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from itertools import product
from math import gcd
import json
def ck(x,s):
 if not x:raise ValueError(s)
def dft():
 n=0
 for q in range(2,70):
  for r in range(q):
   a={(r*q+1)*j%(q*q) for j in range(q)}
   ck(len(a)==q and gcd(r*q+1,q*q)==1,"rephased exact circular residues")
   n+=q
 return n
def graphs():
 n=0
 for k in range(1,4):
  for mask in range(1<<(k*k)):
   edges=[(i,j) for i in range(k) for j in range(k) if mask>>(i*k+j)&1]
   a=[[int((i,j) in edges) for j in range(k)] for i in range(k)]
   d=[[int(i==j) for j in range(k)] for i in range(k)]
   cycle=False
   for m in range(1,k+1):
    d=[[sum(d[i][u]*a[u][j] for u in range(k)) for j in range(k)] for i in range(k)]
    cycle |= any(d[i][i] for i in range(k))
   ck(cycle==any(v for row in d for v in row),"clear cycle iff a path with k clear edges")
   n+=1
 return n
def graph_transform():
 n=0;bad=0;depth=0
 # 2x2 central guiding blocks / 2x2 inner blocks; sparse cross-coupling leads
 # to an exactly controlled noncommuting invariant graph along an aperiodic prefix.
 I=((F(1),F(0)),(F(0),F(1)));Z=((F(0),F(0)),(F(0),F(0)))
 def mm(a,b):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b)) for row in a)
 def add(a,b,z=1):return tuple(tuple(u+z*v for u,v in zip(x,y)) for x,y in zip(a,b))
 def inv(a):
  (x,y),(z,w)=a;det=x*w-y*z
  return ((w/det,-y/det),(-z/det,x/det))
 def norm(a):return max(sum(map(abs,row)) for row in a)
 for stem in product((0,1),repeat=5):
  Ts=[Z];Ds=[];Cs=[];Hs=[];Ls=[]
  for t,b in enumerate(stem):
   v=((F(0),F(1)),(F(1-2*b),F(0))) if t%2 else ((F(1-2*b),F(0)),(F(0),F(1)))
   c=((F(1,200),F(0)),(F(b,300),F(1,500)))
   l=((F(1,1000),F(1,3000)),(F(0),F(1+b,4000)))
   h=((F(1,4),F(b,20)),(F(0),F(1,5)))
   p=Ts[-1];d=add(v,mm(c,p));X=mm(add(l,mm(h,p)),inv(d))
   ck(mm(X,d)==add(l,mm(h,p)) and norm(X)<F(1,10) and norm(inv(d))<=F(102,100),"exact noncommuting forward graph")
   if t:
    prod0=Z
    wrong=Z
    for i in range(t):
     block=c
     for u in reversed(range(i+1,t)):block=mm(block,Hs[u])
     block=mm(block,Ls[i]);ba=block;bb=block
     for j in range(i,t):ba=mm(ba,inv(Ds[j]))
     for j in reversed(range(i,t)):bb=mm(bb,inv(Ds[j]))
     prod0=add(prod0,ba);wrong=add(wrong,bb)
    ck(prod0==mm(c,p),"ordered unfolded return and right inverse chronology")
    bad+=int(wrong!=prod0);depth+=t
   Ds.append(d);Cs.append(c);Ls.append(l);Hs.append(h);Ts.append(X);n+=1
  X=Z
  for i in reversed(range(len(stem))):
   s=add(Hs[i],mm(Ts[i+1],Cs[i]),-1);m=mm(inv(Ds[i]),add(mm(X,s),Cs[i],-1))
   ck(add(mm(Ds[i],m),Cs[i])==mm(X,s) and norm(s)<F(401,1000) and norm(m)<F(2,100),"exact backward invariant graph")
   X=m
 ck(bad>0,"reversing noncommuting inverses can fail")
 return [n,depth,bad]
print(json.dumps({"proof_sha256":"fb1e1efd0c7f6b9e4548ed592e82ceade76c5cc7e72e981eefd198f0b5e0f138","graphs":graphs(),"dft_residues":dft(),"noncommuting_clear_splits_unfolding_wrong_order_witnesses":graph_transform(),"status":"PASS"},sort_keys=True))
