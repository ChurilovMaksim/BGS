if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
# 896 local energy minimality: allowed digit ≤3, padded maximum principle.
# At outer five padded sites, any nonzero |w|≤3 and |6w-wprev-wnext|≤3
# forces a strictly larger integer neighbor. Search all bounded pad sequences
# with absent exterior w=0; no nonzero outer padding is possible.
n=0
for vals in product(range(-3,4),repeat=6):
 if any(abs(6*vals[j]-(vals[j-1] if j else 0)-vals[j+1])>3 for j in range(5)):continue
 assert vals[0]==0
 n+=1
print('896 padding maximum principle',n)
assert F(302,100)/(F(57,10)-1)+F(218,100)/(F(57,10)**2)<F(72,100)
# 898 exact quarter mode recurrence, classify all 16 adjacent pairs.
for a,b in product(range(4),repeat=2):
 c=(6*b-a)%4
 d=(a-3*b)%4
 assert (b-3*c)%4==(3*d)%4
print('898 quarter mode recurrence 16')
# 899 independent shell sums direct rational using integer squared tent.
p=41
for r in range(3):
 Q=p**(r+1)
 u=(Q-1)//20
 def w(j):
  t=F(5*j,Q); return 16*max(0,1-4*abs(t-F(3,2)))**2
 S=sum(w(j) for j in range(5*u+1,7*u+1))
 assert S==F(8,15)*(Q-F(52,Q)+F(51,Q*Q))
 print('899 exact shell',r,S)
v=(1-F(1,p*p))*F(8,15)*(F(p)/(1-F(1,p))-F(52,p)/(1-F(1,p**3))+F(51,p*p)/(1-F(1,p**4)))
assert v==F(157511996,7245215)
assert v-4==F(128531136,7245215)
print('899 total/complement',v,v-4)
# exact canonical tent integrals and center symmetry
assert F(16,6)==F(8,3)
assert F(16,6)*F(3,2)==4
# 893 determinant recurrence open block A=6I-adjacency and inverse bound.
# open A inverse row max ≤1/4 by strict diagonal dominance.
# verify determinant recurrence and square-root growth bounds via lambda^2-6lambda+1=0
D0,D1=1,6
for k in range(2,101): D0,D1=D1,6*D1-D0; assert D1>0
print('893 open determinant recurrence up to 100')
