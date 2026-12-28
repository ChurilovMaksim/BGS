if not __debug__: raise RuntimeError("optimized mode forbidden")
from fractions import Fraction as F
from itertools import combinations_with_replacement
# sawtooth identity: integrate centered squared count on explicit rational intervals
count=0
for N in range(2,8):
 for a in combinations_with_replacement(range(5),N):
  x=[F(N*i,5) for i in a]
  mean=F(N,2)-sum(x)/N
  d=[F(2*j+1,2)-xx-mean for j,xx in enumerate(x)]
  integ=F(0)
  for j,(lo,hi) in enumerate(zip([F(0)]+x,x+[F(N)])):
   integ+=((j-mean-lo)**3-(j-mean-hi)**3)/3
  assert integ/N==sum(q*q for q in d)/N+F(1,12)
  count+=1
print("exact seam/multiplicity variance:",count)
# exact uniform quotient entropy exponent at advertised thresholds.
count=0
for k in range(2,101):
 e=F(k-1,2*k-1)
 assert (2-F(1,k))*e+F(1,k)-1==0
 for P in range(2,k+1):
  p=F(P-1,2*P-1)
  assert (2-F(1,k))*p+F(1,k)-1<=0
  count+=1
print("exact quotient threshold comparisons:",count)
# conservative rational high-power budget margins for full and binary sectors
H=F(1763,1000); b=F(299,10); bcut=F(3225,1000)
for e,D,h in [(F(94,100),F(38,10),H),(F(975,1000),F(5),F(694,1000))]:
 assert e*h<(1-e)*b
 assert D*e*h/2<bcut
print("two strict high-power conservative rational margins: PASS")
