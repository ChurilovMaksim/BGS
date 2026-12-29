"""Independent exact controls for once-counted true-sector combinatorics (not asymptotics)."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from itertools import product, permutations
from collections import Counter
from fractions import Fraction as Q
from math import prod, factorial,comb
import json
C=Counter()
def ck(k,y):
 if not y:raise ArithmeticError(k)
 C[k]+=1
for d in ([1,2,3],[2,3],[1,1,1]):
 a=[d[i]**2*(1+i)**2 for i in range(len(d))];q=[Q(v,sum(a)) for v in a]
 for r in range(1,5):
  tuples=list(product(range(len(q)),repeat=r));W=Counter();iid=Counter();corr=Counter()
  for x in tuples:
   for y in tuples:
    if sorted(x)==sorted(y):W[x]+=prod(a[i] for i in x)
   iid[x]=prod(q[i] for i in x);corr[x]=iid[x]/prod(factorial(n) for n in Counter(x).values())
   counts=Counter(permutations(x));ck('uniformly hidden matching despite repeated orbit labels',len(set(counts.values()))==1)
  zw=sum(W.values());zr=sum(corr.values())
  for x in tuples: ck('once-counted density exact',Q(W[x],zw)==corr[x]/zr)
  div=sum(abs(Q(W[x],zw)-iid[x]) for x in tuples)/2;collision=sum(iid[x] for x in tuples if len(set(x))<r)
  ck('true vs iid pair-shuffle TV at most collision',div<=collision)
for m in range(3,14):
 for d in range(1,m+2):
  for k in (2,3,4):
   ok=0
   for x in product(range(m),repeat=k):
    y=sorted(x); ds=[(y+[y[0]+m])[j+1]-y[j] for j in range(k)]
    if min(ds)>=d:ok+=1
   target=0 if k*d>m else m*factorial(k-1)*comb(m-k*d+k-1,k-1)
   ck('circular hard rods count simultaneous iid starts',ok==target)
print(json.dumps(dict(C),sort_keys=True))
