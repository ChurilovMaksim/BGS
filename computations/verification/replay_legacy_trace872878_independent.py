if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd, factorial, comb
from itertools import product
# Guard implication: h > 4R (R≥1) excludes both nearest and next-nearest;
# generic condition excludes them at j=1. Self guard excludes translate of
# either full physical short interval.
n=0
for k in range(8,151):
 for l in range(1,k):
  dist=min(l,k-l)
  h=gcd(k,l)
  for R in range(1,6):
   if h>4*R:
    assert dist>=h>4*R
    for L in range(1,min(10,h-2*R)):
     J=set(x%k for x in range(-R,L+R))
     assert not (J & {(x+l)%k for x in J})
     assert not (J & {(x-l)%k for x in J})
     n+=1
   if all(min((j*l)%k,(-j*l)%k)>4*R for j in range(1,5)):
    assert dist>4*R
print('full guarded lag configurations:',n)
# Exact forced-double + witness rank for tested cycle. A minimal witness cover
# of dirt-ineligible forced endpoints cannot make complete cycle.
n=0
for q in range(3,11):
 edges=[{i,(i+1)%q} for i in range(q)]
 for x in product(range(3),repeat=q):
  forced=[i for i,v in enumerate(x) if v==1]; witnesses=[i for i,v in enumerate(x) if v==2]
  if any(edges[i]&edges[j] for i in forced for j in forced if i<j):continue
  if not witnesses:continue
  blocked=set().union(*(edges[i] for i in forced)) if forced else set()
  W=set().union(*(edges[i] for i in witnesses))-blocked
  if any(not ((edges[i]-blocked)-set().union(*(edges[j] for j in witnesses if j!=i))) for i in witnesses):continue
  assert len(forced)+len(witnesses)<q
  n+=1
print('minimal witness/forced matching cases:',n)
# 877 exact factorial identity for binomial upper, termwise.
n=0
for r in range(1,9):
 for t in range(r,40):
  assert F(comb(t-1,r-1),factorial(t))<=F(1,factorial(r)*factorial(t-r))
  n+=1
print('run quota binomial/factorial controls:',n)
