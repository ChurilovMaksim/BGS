if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import combinations,combinations_with_replacement,permutations
from collections import Counter
from fractions import Fraction
# independent exponent lattice graph rather than stored Gaussian rational fixture.
checks=0; stars=0
for N in range(2,10):
 z=[4**j for j in range(N)]
 vals=[sum(z[i] for i in p) for p in combinations_with_replacement(range(N),3)]
 assert len(vals)==len(set(vals))
 D={z[i]-z[j]:(i,j) for i,j in permutations(range(N),2)}
 assert len(D)==N*(N-1)
 for x,y in combinations(D,2):
  i,j=D[x];k,l=D[y]; adj=x-y in D
  assert adj==(i==k or j==l)
  checks+=1
  if adj:
   star={x,y}|{a for a in D if a-x in D and a-y in D}
   assert len(star)==N-1
   assert all(D[a][0]==i for a in star) if i==k else all(D[a][1]==j for a in star)
   stars+=1
print('B3 adjacency checked',checks,'stars',stars)
A={0,1,4,10,12,17}; B={0,1,8,11,13,17}; q=71
c=lambda S:Counter((a-b)%q for a in S for b in S if a!=b)
assert c(A)==c(B) and len(c(A))==30
assert all({(t+s*a)%q for a in A}!=B for t in range(q) for s in [-1,1])
print('Bloom circular B2 but not equivalent confirmed')
# Fejer exact finite budget and residue sample bound (integer rational)
for N in range(2,30):
 G=N*N//4
 for M in range(1,20):
  K=2*G*M
  for r in range(1,G+1):
   assert Fraction(K+1-r,2)-r*(M-1)>=Fraction(G+1,2)
print('Fejer scalar margins checked')
# Check fixed-coarse/short scales sample count incl c>1 using rationals.
for r in range(2,15):
 for num,den in [(1,13),(1,1),(3,10),(17,2),(11,7),(31,5)]:
  c=Fraction(num,den); sums={}
  for m in range(1,300):
   v=c*m/r;j=v.numerator//v.denominator; key=(j,m%r)
   sums[key]=sums.get(key,0)+1
  assert all(a<=1+1/c for a in sums.values())
print('mesh sample count checked')
