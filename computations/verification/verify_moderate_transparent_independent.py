#!/usr/bin/env python3
"""Independent finite algebra audit for moderate Fourier-word tests and transparent chronological graphs."""
if not __debug__: raise RuntimeError("fail closed")
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
cnt=Counter()
def ck(v,k):
 if not v: raise ValueError(k)
 cnt[k]+=1
# Exact cyclic row phase separation, including every would-be constant row and general varying pair.
for q in range(2,27):
 for r in range(q):
  ck((2*r+1)%(2*q)!=0,"shifted_pair_each_Fourier_row")
  u=[(r*q+1)*j%(q*q) for j in range(q)]
  ck(len(set(u))==q,"unannounced_pair_distinct_all_rows")
  u0=[r*j%q for j in range(q)]
  if r==0:ck(len(set(u0))==1,"unrephased_constant_row_negative")
# Gaussian-integer tensor Parseval; z-dependent row phases retain all rows.
for m in range(1,9):
 ws=list(product((0,1),repeat=m))
 val={w:complex((sum((j+2)*x for j,x in enumerate(w))**2+3)%17-7,(sum(w)+1)**3%11-4) for w in ws}
 mass=sum(int(a.real*a.real+a.imag*a.imag) for a in val.values())
 total=0
 for r in ws:
  unit=lambda w:(1j)**sum(w)*((-1)**sum(x*y for x,y in zip(r,w)))
  z=sum(unit(w)*a for w,a in val.items())
  total+=int(z.real*z.real+z.imag*z.imag)
 ck(total==len(ws)*mass,"exact_complete_Parseval")
# Chronological graph identity: block matrices noncommute; signs/inverse order checked rationally.
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def mult(a,b):
 A,B,C,D=a;E,F,G,H=b
 return (A*E+B*G,A*F+B*H,C*E+D*G,C*F+D*H)
I=(Q(1),Q(0),Q(0),Q(1)); O=sc(0,I)
def inv(a):
 A,B,C,D=a;e=A*D-B*C
 return sc(1/e,(D,-B,-C,A))
def series(pairs):
 r=I
 for k in pairs:r=mult(r,k)
 return r
wrong=0
for n in range(2,15):
 L={}; H={}; D={}; T={0:O}
 for j in range(1,n+1):
  L[j]=tuple(Q(k,111) for k in (j%3,1,j%2,-1))
  H[j]=tuple(Q(k,17) for k in (3,j%3,j%2,4))
  D[j]=tuple(Q(k,103) for k in (103+j%3,(j+1)%5,j%2,104-j%2))
  T[j]=mult(add(L[j],mult(H[j],T[j-1])),inv(D[j]))
 for j in range(1,n+1):
  r=O;w=O
  for i in range(1,j+1):
   core=mult(series([H[k] for k in range(j,i,-1)]),L[i])
   seq=[inv(D[k]) for k in range(i,j+1)]
   r=add(r,mult(core,series(seq))); w=add(w,mult(core,series(seq[::-1])))
  ck(r==T[j],"all_past_inverse_ordered_return")
  wrong+=w!=T[j]
  # Future stable graph equation and exact post-conjugation blocks.
  X1=tuple(Q(k,103) for k in (2,j%5,1,-1));C=L[j];S=H[j]
  X0=mult(inv(D[j]),add(mult(X1,S),sc(-1,C)))
  ck(add(mult(D[j],X0),C)==mult(X1,S),"backwards_stable_graph_shear")
ck(wrong>=70,"wrong_inverse_order_negative")
ck((Q(1,100)+Q(4,10)*Q(1,10))*Q(102,100)<Q(1,10) and (Q(4,10)+Q(1,10)*Q(1,100))*Q(102,100)<Q(42,100),"exact_fixed_graph_contraction")
ck(Q(102,10000)/(1-Q(102,100)*Q(401,1000))<Q(2,100),"exact_future_graph_radius")
print(json.dumps(dict(sorted(cnt.items())),indent=2))

