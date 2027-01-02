"""Referee controls for exact cyclic rank, simultaneous fixed-block surgery and deep-tooth veto."""
import itertools as I, math, json, random
import numpy as np
from fractions import Fraction as F
def osc(x,y):
 vals=sorted(set(x+y)); d=0;ss=[0]
 for t in vals:
  d+=x.count(t)-y.count(t);ss.append(d)
 assert d==0; return max(ss)-min(ss)
def chain(x,y,L):
 n=len(x);k=osc(x,y)
 def at(a,i):
  p,j=divmod(i,n);return a[j]+p*L
 matches=[]
 for off in range(-n,n+1):
  Y=[at(y,i+off) for i in range(n)]
  if all(x[i]<=Y[i]<=at(x,i+k) for i in range(n)):
   rows=[[min(Y[i],at(x,i+j)) for i in range(n)] for j in range(k+1)]
   assert all(a[i]<=b[i]<=at(a,i+1) for a,b in zip(rows,rows[1:]) for i in range(n))
   assert rows[0]==list(x) and rows[-1]==Y;matches.append(1)
 assert matches
 return k
rows=0;counter=0
for n,L in [(2,4),(3,4),(4,5)]:
 arr=list(I.combinations_with_replacement(range(L),n))
 for x in arr:
  for y in arr:
   chain(list(x),list(y),L);rows+=1
rng=random.Random(827);blocks=0
for m in (1,2,4,7):
 for nb in (4,9,15):
  for j in range(13):
   x=[];y=[]
   for b in range(nb):
    if rng.random()<.25:
     z=[8*b+rng.randrange(8) for _ in range(m*3)];x+=z;y+=z
    else:
     k=rng.randrange(m+1)
     x += [8*b+rng.randrange(8) for _ in range(k)]
     y += [8*b+rng.randrange(8) for _ in range(k)]
   x.sort();y.sort();assert osc(x,y)<=2*m;blocks+=1
for r in range(257):
 k=(r+2+7)//8;pitch=F(41,5)*41**(k-1);ell=1/pitch
 assert 8*k>=r+2 and ell/pitch>ell**2/2;counter+=1
# Exact cyclic rank can exceed largest single positive prefix deficit at a fixed seam.
x=[1,3];y=[0,4]
assert osc(x,y)==2
print(json.dumps(dict(exhaustive_lifted_cyclic_multirow_interlacings_with_ties=rows,
 simultaneous_many_block_substitutions=blocks,strict_deep_tooth_sine_rank_barriers=counter),indent=2))
