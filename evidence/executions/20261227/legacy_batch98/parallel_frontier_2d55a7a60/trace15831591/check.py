from fractions import Fraction as Q
from itertools import product
from math import factorial
C=0
# exact coefficient hierarchy via Stirling recurrence and independent truncated convolution
def conv(a,b,n):
 return [sum(a[k]*b[j-k] for k in range(j+1)) for j in range(n+1)]
n=12
S=[[0]*(n+1) for _ in range(n+1)];S[0][0]=1
for j in range(1,n+1):
 for k in range(1,j+1):S[j][k]=k*S[j-1][k]+S[j-1][k-1]
g=[Q(0)]+[Q((-1)**(j+1),factorial(j)) for j in range(1,n+1)];p=[Q(1)]+[Q(0)]*n
cs=[Q(0)]*(n+1)
for k in range(1,n+1):
 p=conv(p,g,n)
 for j in range(n+1):
  assert p[j]==Q((-1)**(j+k)*factorial(k)*S[j][k],factorial(j));C+=1
  cs[j]+=p[j]**2/k
assert cs[1:7]==[Q(1),Q(3,4),Q(31,36),Q(75,64),Q(25231,14400),Q(480641,172800)]
# finite exact dense sign assignment sum and factorization for real rational activities
for a in product((Q(-1,20),Q(0),Q(1,12)),repeat=5):
 F=Q(1);H=Q(1)
 for x in a:F*=1+2*x;H*=1+x
 lhs=Q(0)
 for signs in product((-1,0,1),repeat=len(a)):
  if -1 in signs and 1 in signs:continue
  y=Q(1)
  for x,s in zip(a,signs):
   if s:y*=x
  lhs+=y
 assert lhs==2*H-1
 rhs=(1-(1-1/H)**2)
 for x in a:rhs*=1+x*x/(1+2*x)
 assert rhs==lhs/F;C+=1
# sharp bound on higher terms in two fugacity test
for a,b in product(range(1,10),repeat=2):
 if a>=b:continue
 x,y=Q(a,10),Q(b,10)
 for j in range(2,20):
  assert y*y*x**(2*j-2)-x*x*y**(2*j-2)<=0;C+=1
# exponents of confined Vandermonde
for n in range(1,201):
 assert Q(1,2)+Q(n-1,4)+Q(n*(n-1),4)==Q(n*n+1,4);C+=1
print("independent finite guards", C)
