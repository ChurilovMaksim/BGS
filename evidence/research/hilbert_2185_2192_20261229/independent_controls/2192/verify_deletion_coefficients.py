"""Finite exact marked coefficient derivatives, deletion bounds, and witness count. No asymptotic inference."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from math import comb,factorial
from itertools import permutations,product
from collections import Counter
import json
from functools import lru_cache
C=Counter()
def guard(k,x):
 if not x:raise ArithmeticError(k)
 C[k]+=1
@lru_cache(None)
def P(p,q,A,S):
 a=[Q(0)]*(min(p,q)+1)
 for d in range(len(a)):
  v=comb(p,d)*comb(q,d)*factorial(d)*A**d*S**(p+q-2*d)
  for j in range(d+1):a[j]+=v*comb(d,j)*(-1)**(d-j)
 return tuple(a)
def nr(f,w):return sum(abs(a)*w**j for j,a in enumerate(f))
for r in range(1,9):
 for S,A,w in product((Q(0),Q(1,17),Q(1),Q(3)),(Q(1),Q(4)),(Q(1,10),Q(1),Q(7))):
  base=nr(P(r,r,A,S),w);guard('full variation always positive even at scalar zeros',base>0)
  for p,q in product(range(r+1),repeat=2):
   f=P(p,q,A,S);a=2*r-p-q; a0=nr(f,w)/factorial(p)/factorial(q); b0=base/factorial(r)**2;H2=Q(32**2*(1+r)**3,A)*(1+1/w)**2
   guard('squared tilted deletion bound all indices exact',a0**2<=H2**a*b0**2)
   if p:
    prev=P(p-1,q,A,S)
    for j in range(len(f)):
     a1=prev[j] if j<len(prev) else 0;f1=f[j+1] if j+1<len(f) else 0
     guard('signed shifted factorial derivative including zero S',p*S*a1==(p-j)*f[j]+(j+1)*f1)
   if a==0:guard('zero cost when clock untouched',a0==b0)
for orders in [(2,1),(3,2),(2,2,1),(2,1,1,1)]:
 cl=sum(([j]*r for j,r in enumerate(orders)),[]);R=len(cl);counts=Counter(sum(cl[i]!=cl[x] for i,x in enumerate(z)) for z in permutations(range(R)))
 for b in range(R+1):guard('cross permutation count dominated by formula',counts[b]<=comb(R,b)*R**b*__import__('math').prod(factorial(r) for r in orders))
print(json.dumps(dict(C),sort_keys=True))
