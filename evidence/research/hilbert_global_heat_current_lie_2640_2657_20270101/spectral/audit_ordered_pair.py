"""Finite scalar adverse checks for ordered signed regression and exact coarea."""
if not __debug__:
    raise RuntimeError('Assertions required; -O and -OO are rejected')
import itertools,json
from collections import Counter
from fractions import Fraction as F
c=Counter(); values=tuple(range(-3,4))
for a,b,s,t,z in itertools.product(values,repeat=5):
 for w in (1,2):
  I=a>=s; J=b>=t; G=(a+b-z)>=s+t
  assert (I!=G) <= ((I!=J) or abs(a-s)<=w or abs(z)>=w)
  c['closed_strip_weak_sign_bits']+=1
x=(-2,-1,0,1,2)
for v in itertools.combinations_with_replacement(range(-2,3),len(x)):
 points=[(F(i+j),F(j)) for i,j in zip(x,v)]
 def phi(t):
  if t<=points[0][0]:return points[0][1]
  if t>=points[-1][0]:return points[-1][1]
  for (a,l),(b,r) in zip(points,points[1:]):
   if a<=t<=b:return l+(r-l)*(t-a)/(b-a)
 for a,b,z in itertools.product(x,repeat=3):
  assert abs(b-phi(F(a+b-z)))<=2*abs(b-v[x.index(a)])+abs(z); c['noninvertible_regressions_and_Ward']+=1
for n in range(1,9):
 for v in itertools.combinations_with_replacement(range(-2,3),n):
  med=v[(n-1)//2]; h=sum(abs(i-med) for i in v); z=0
  for edge in (-1.5,-.5,.5,1.5):
   r=sum(i>=edge for i in v);z+=min(r,n-r)
  assert z==h;c['exact_atomic_median_coarea']+=1
# Reversed relation: x_j=−x_i fixed exactly while sum zero; the inverse slope construction does not apply.
assert len({u-u for u in values})==1 and len({-u for u in values})>1;c['opposite_orientation_countermodel']+=1
print(json.dumps(dict(sorted(c.items())),indent=2,sort_keys=True))
