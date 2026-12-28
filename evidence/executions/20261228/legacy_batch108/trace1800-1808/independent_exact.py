from fractions import Fraction as F
from itertools import product,permutations
from math import factorial,comb
def ck(x,msg):
 if not x:raise RuntimeError(msg)
# Exact inequalities in flattened stable/unstable weights using rational lambda lower and inverse upper.
R=F(100);a=3*R/4;b=F(51)*R/100
ck(b<(1-F(1,5))*a and b<(5-1)*a,'flat margins')
ck(1-F(1,5)-b/R>F(1,4),'stable escape')
# Catalan ratios for transposition merge/split.
C=lambda j:comb(2*j,j)//(j+1)
count=0
for R in range(2,101):
 for p in range(1,R):
  for q in range(1,R-p+1):
   m=F(C(p+q-1),C(p-1)*C(q-1))
   ck(m<=R**8 and 1/m<=R**8,'Catalan')
   count+=1
print('exact local Catalan merge/split controls:',count)
# Exact repeated-index row matching completion, using small toy alphabets.
count=0
for r in range(1,4):
 for d in range(1,3):
  R=r+d
  for a,b in product(product(range(2),repeat=R),repeat=2):
   defect=r-sum(min(a[:r].count(x),b[:r].count(x))for x in (0,1))
   if defect>d:continue
   for s in permutations(range(R)):
    if not all(a[i]==b[s[i]] for i in range(R)):continue
    retained={i:s[i] for i in range(r) if s[i]<r}
    P=[i for i in range(r) if i not in retained];Q=[i for i in range(r) if i not in retained.values()]
    c=dict(retained)
    for x in (0,1):
     p=[i for i in P if a[i]==x];q=[i for i in Q if b[i]==x]
     for i,j in zip(p,q):c[i]=j;P.remove(i);Q.remove(j)
    c.update(zip(P,Q))
    ck(sum(a[i]!=b[c[i]] for i in range(r))==defect,'minimal mismatch')
    ck(sum(s[i]!=c.get(i,i) for i in range(R))<=2*d,'padding support')
    count+=1
print('exact repeated-index completion controls:',count)
# Scalar-safe distinct harmonic intervals and support-local exponent margin.
for N in (41**2,41**3,41**4,41**5):
 r=1
 while (r+1)**6<N:r+=1
 for j in range(r):
  ck(F(2*j)+F(2*j*(j-1),N)<F(2*(j+1))-F(2*(j+1)*j,N),'Casimir band')
# exact weight-gap for arbitrary unequal p,q and pure charge minimum.
for p,q in product(range(11),repeat=2):
 l=p+q
 for rho in (F(1,2),F(5,6),F(9,10)):
  ck(l-2*rho*min(p,q)>=(1-rho)*l,'harmonic gap')
print('harmonic interval/unequal-slot exact guards PASS')
