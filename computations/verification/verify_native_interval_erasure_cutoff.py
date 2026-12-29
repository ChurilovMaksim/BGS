"""Finite discrete geometry, exact moments, and asymptotic-scale countercontrols only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations_with_replacement,product
from fractions import Fraction as Q
from decimal import Decimal as D,getcontext
from math import comb,factorial
from collections import Counter
import json
getcontext().prec=90
C=Counter()
# On a Z/n circle with E={0,...,k-1} allowed translates are exact counts.
# Absolute endpoints correspond to 0 and k; the wrapping proper lost length is n-k.
for n in range(3,13):
 for k in range(1,n):
  for j in (2,3,4):
   for xs in combinations_with_replacement(range(k),j):
    H=[xs[0]]+[b-a for a,b in zip(xs,xs[1:])]+[k-xs[-1]]
    got=H[0]+H[-1]+sum(max(0,h-(n-k))for h in H[1:-1])
    direct=sum(all((x+t)%n<k for x in xs)for t in range(n))
    assert got==direct
    if 2*k<=n:assert direct==k-(xs[-1]-xs[0])
    C['exact_every_eligible_discrete_translation_vs_all_gap_excesses']+=1
# independent covariance of root-relative positive formula with endpoint-sample mean
for j in range(2,25):
 for den in range(3,19):
  for num in range(1,den):
   s=Q(num,den);c=1-s
   mean=(2+(j-1)*max(Q(0),1-c/s)**(j+1))*s/(j+1)
   pp=Q(2, j*(j+1))*(j*(1-c)**(j+1)+comb(j,2)*max(Q(0),1-2*c)**(j+1))/s**j
   assert pp==mean
   C['positive_shape_and_absolute_sample_first_moment']+=1
# Exact categorical Dirichlet probabilities for distinct tagged internal gaps with thresholds.
# Factorial moment of critical exceedance count converges to lambda^h; cross endpoint marks contribute exp(-v).
for u in (-2,0,2):
 for h in (1,2,3,5):
  for v in (0,1,3):
   prev=None
   for j in (10**4,10**6,10**8,10**12):
    a=D(j).ln()+u
    fact=D(1)
    for k in range(h):fact*=j-1-k
    calc=fact*(1-(h*a+v)/j)**j
    target=(-D(h)*u-v).exp()
    err=abs(calc/target-1)
    if prev is not None:assert err<prev
    if j==10**12:assert err<D('0.0000001')
    prev=err;C['factorial_exceedance_with_joint_endpoints_to_compound_Poisson']+=1
# The range at fixed j/growing N is not the critical physical statement; count alone misses endpoint gamma.
for n in range(2,25):
 for a,b in product(range(4),repeat=2):
  x=[(i*i+3*i+1)%11 for i in range(n)];c,d=sorted((a,b))
  e=lambda t:sum(max(0,xx-t) for xx in x)
  assert 0<=e(c)-e(d)<=(d-c)*sum(xx>c for xx in x)
  C['tight_threshold_lipschitz_by_exceeding_count_not_j']+=1
print(json.dumps(C,indent=2,sort_keys=True))
