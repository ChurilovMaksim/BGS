from fractions import Fraction as F
from itertools import product
from math import comb, factorial
if not __debug__: raise RuntimeError('opt mode prohibited')
# Four atom Newton and separation constants: exact arithmetic.
d=[F(0)]
for k in range(1,5):
 d.append((4*sum(d)+4*sum(comb(4,i) for i in range(k)))/k)
assert d==[0,4,18,44,81]
assert sum(d)==147
assert 32*F(1,36)**3+96*147*F(4,3)**3<35000
# Pure projection bound and finite Gram centered second moment.
n=0
for a in range(1,30):
 for b in range(2*a,100):
  p=F(a,b)
  assert (1-p)/(1+p)>=F(1,3)
  n+=1
for B in range(1,1000):
 assert 12*sum((F(j)-F(B-1,2))**2 for j in range(B))==B*(B*B-1)
# Root-rounded canonical weight; verify floor counting and weak vacuum spacer.
r=0
for N in range(2,400):
 M=3*N//2
 w=16*(1-4*abs(F(M,N)-F(3,2)))**2
 assert w>=16*(1-F(4,N))**2 if N>=4 else w>=0
 for s in range(2,min(N,30)):
  M=N//s
  lo=(11*N+8*M-1)//(8*M);hi=13*N//(8*M)
  assert 4*max(0,hi-lo+1)>=s-4
  for a in range(lo,hi+1):
   assert 16*(1-4*abs(F(a*M,N)-F(3,2)))**2>=4
  r+=1
# Prime tomography sharp certificate via alternating corners; Walsh inverse.
q=0
for k in range(1,11):
 A={x:(-1)**sum(x) for x in product((0,1),repeat=k)}
 assert sum(abs(a) for a in A.values())==2**k
 for j in range(k):
  for x in A:
   y=list(x); y[j]^=1
   assert A[x]+A[tuple(y)]==0
   q+=1
H=list(product((0,1),repeat=2))
for u,v in product(H,repeat=2):
 assert sum((-1)**sum(a*(b+c) for a,b,c in zip(x,u,v)) for x in H)==4*(u==v)
# Signed charge bound with differing shifts: each factor degree <= (2N+1)R.
z=0
for N in range(2,6):
 for R in range(1,4):
  vals=[u for u in product(range(-R,R+1),repeat=N) if sum(map(abs,u))<=R]
  for u in vals:
   for v in vals:
    au=max(0,-min(u));av=max(0,-min(v))
    assert max(N*(au+av)+sum(v),N*(au+av)+sum(u))<=(2*N+1)*R
    z+=1
print('PASS independent exact guards:',n,'projection ratios, 999 Gram sums,',r,'rounding budgets,',q,'tomography lines, 16 Walsh pairs,',z,'signed charge degree pairs')
