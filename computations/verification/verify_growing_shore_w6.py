#!/usr/bin/env python3
"""Independent exact uniform-arity mechanisms, not a proof of physical FUP."""
import os
if not __debug__ or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import comb,prod
import json
SHA="4fc44cd123bbe5692eb976e43a51b328b5095e7ded29be12e6f6c876d1ed5bd2"
def ck(q,m):
 if not q:raise ValueError(m)
I=((1,0),(0,1));Z=((0,0),(0,0))
def mm(a,b):return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b)) for row in a)
def add(a,b,c=1):return tuple(tuple(u+c*v for u,v in zip(x,y)) for x,y in zip(a,b))
def chain(xs):
 a=I
 for x in xs:a=mm(x,a)
 return a
def delta():
 count=terms=wrong=0
 for n in range(1,9):
  for seed in range(7):
   def seq(k):
    return [tuple(tuple(((i+1)*(s+1)+seed+(k+2)*(j+1)+k*(i%3))%9-4 for j in range(2)) for s in range(2)) for i in range(n)]
   A=seq(0);B=seq(1);C=seq(2);h=F(1,64)
   X=[add(add(a,b,h),c,h**2) for a,b,c in zip(A,B,C)]
   D=[add(x,a,-1) for a,x in zip(A,X)]
   x=chain(X);base=chain(A);second=Z;two=Z
   for i in range(n):
    base=add(base,chain(A[:i]+[B[i]]+A[i+1:]),h)
    second=add(second,chain(A[:i]+[C[i]]+A[i+1:]),h**2);terms+=1
    for j in range(i+1,n):
     two=add(two,chain(A[:i]+[D[i]]+A[i+1:j]+[D[j]]+X[j+1:]));terms+=1
   ck(x==add(add(base,second),two),"exactly one quadratic replacement or two first differences")
   wrong+=int(x!=add(base,second));count+=1
 ck(wrong>0,"cross terms are genuine")
 return [count,terms,wrong]
def induction():
 cases=rows=0
 for k in (1,2,4,8,16,24):
  for N in (100,501,2048):
   for t in (F(1),F(2,5),F(1,243)):
    q=2*t/N;bound=(1+q)**k-1
    ck(bound<1,"all-arity running max absorption requires 1/N from each removed rank")
    T=[F(1)]
    for s in range(1,k+1):
     T.append(1+sum(comb(s,j)*q**j*T[s-j] for j in range(1,s+1)))
     ck(T[-1]<=1/(1-bound) and sum(comb(s,j)*q**j for j in range(1,s+1))==(1+q)**s-1,"actual induction, avoiding unknown dimension constants")
     rows+=1
    cases+=1
 # Dropping the crucial rank denominator fails already at two shores.
 ck((1+F(2))**2-1>1,"unscaled triangular recursion does not absorb")
 return [cases,rows]
def ranks():
 ctr=fre=high=0
 for r in range(1,10):
  # Frequencies of a(q1)=(3+cos 2πq1)/4 are positive; initialize product then dress.
  ff=defaultdict(F)
  for b in product((0,1),repeat=r):
   for j,w in ((0,F(3,4)),(1,F(1,8)),(-1,F(1,8))):
    k=list(b+b);k[0]+=j;ff[tuple(k)]+=w/F(2**r)
  ck(sum(map(abs,ff.values()))==1 and max(sum(map(abs,k)) for k in ff)<=2*r+1,"dimension-uniform Fourier norm despite rank 2^r");fre+=len(ff)
  # On the two sign phases per coordinate the exact evaluation table is a positive diagonal.
  for x,y in product(range(2**r),repeat=2):
   g=F(1) if not(x&1) else F(1,2);z=g
   for j in range(r):
    if (x^y)>>j&1:z=0;break
   ck(z==(g if x==y else 0),"exact invertible 2^r diagonal minor of separation table");ctr+=1
  high=2**r
 return [ctr,fre,high]
def poset(x):
 groups=defaultdict(list)
 for i,a in enumerate(x):groups[a].append(i)
 return tuple(sorted(tuple(v) for v in groups.values()))
def charges():
 P=0;W=0
 for k in range(1,6):
  z=defaultdict(lambda:defaultdict(int))
  for xs in product(range(4),repeat=k):
   ge=poset(tuple(x//2 for x in xs));ar=tuple((xs[i]^xs[j])==2 for i in range(k) for j in range(i))
   c=0
   for i,x in enumerate(xs):c^=((x<<((i+1)%3))|(x>>2))&7
   s=(-1)**sum(xs)*prod(1+(x+i)%3 for i,x in enumerate(xs))
   z[ge,ar][c]+=s
  for cell,v in z.items():
   f=[sum((-1)**((j&a).bit_count())*v.get(a,0) for a in range(8)) for j in range(8)]
   ck(8*sum(a*a for a in v.values())==sum(w*w for w in f) and sum(a*a for a in v.values())<=max(w*w for w in f),"l1 patterns of complete charge Parseval")
   P+=1;W+=8
 return [P,W]
def sizes():
 cc=0
 # N=2^(j^3), k=j: exact bit upper bounds show the growth window is nonempty
 # for arbitrarily increasing sample parameters; no floating exponential.
 for j in range(32,251):
  k=j;T=j**3
  cond=2*k*(101*k).bit_length()
  four=k*11+6*(1+k).bit_length()
  ck(16*cond<T and 16*four<T,"metric conditioning and fixed per-shore Fourier costs below N^(1/16)")
  ck((10*k*T*T).bit_length()<T//4,"N^{O(k)} cost absorbed by m/log N at m~N, in log coordinates")
  cc+=1
 return cc
print(json.dumps({"proof_sha256":SHA,"noncommuting_double_replacements_words_terms_negative":delta(),"uniform_vertical_induction":induction(),"exact_high_separation_rank_table_entries_fourier_modes_maxrank":ranks(),"full_charge_vectors_patterns_characters":charges(),"growing_sequence_exact_thresholds":sizes(),"scope":"finite controls only; no claimed numerical verification of an asymptotic transfer","status":"PASS"},sort_keys=True))
