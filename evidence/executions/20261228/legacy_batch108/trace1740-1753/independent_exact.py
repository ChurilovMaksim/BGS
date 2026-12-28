from itertools import combinations_with_replacement,combinations,product
from fractions import Fraction as F
from math import gcd
def require(x,msg):
 if not x:raise RuntimeError(msg)
# Exact balanced highest weight lower floor, independent arithmetic; N >= 2.
c=0
for N in range(2,10):
 for a in combinations_with_replacement(range(-5,6),N):
  if sum(a) or not any(a):continue
  w=a[::-1]; S=[sum(w[:i]) for i in range(1,N)]
  q=sum(x*x for x in w)+sum(w[i]-w[j] for i,j in combinations(range(N),2))
  require(all(s>=1 for s in S),'prefix')
  require(q==sum(x*x for x in w)+2*sum(S) and q>=2*N,'Casimir')
  c+=1
print('balanced exact Casimir weights:',c)
# Explicit valuation sets, uniqueness of unequal slopes at all tested exponents.
for n in range(2,45):
 e=40*41**(n-1); a={41**j+10 for j in range(1,n)}; b={41**j+11 for j in range(1,n)}
 require(not a&b and min(a|b)>0 and max(a|b)<e,'wall gap')
print('43 independent valuation set checks')
# Rational exponent open interval for adaptive block.
count=0
for q in range(8,61):
 for g,u in product(range(1,q),repeat=2):
  gamma=F(g,q); X=F(u,q)
  if X+8*gamma>=F(1,2):continue
  H=max(F(1,2)+4*gamma,F(1,2)+2*gamma); U=1-X-4*gamma; L=(H+U)/2
  require(H<L<U<1 and 2*gamma-L/5<0 and 2*gamma+(1-2*L)/4<0 and 2*gamma-L/4<0,'adaptive exponents')
  count+=1
print('strict rational adaptive block exponents:',count)
