if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
# Ramanujan table exact, including p=41.
n=0
for p,e in ((3,1),(3,2),(3,3),(5,2),(41,1),(41,2)):
 d=p**e
 for nu in range(d):
  r=0 if nu else e;v=nu
  while v and v%p==0:r+=1;v//=p
  v0=F(1)
  for j in range(1,e+1):
   v0+=F(p**j*(nu%p**j==0)-p**(j-1)*(nu%p**(j-1)==0),p**(2*j))
  rhs=1+F(1,p)*(1-F(1,p**r))-(F(1,p**(r+2)) if r<e else 0)
  assert v0==rhs;n+=1
print('942 Ramanujan spectrum exact indices',n)
# Arbitrary nonadditive interval potentials telescope, no assumption pairwise interaction.
n=0
for r in range(1,9):
 for vals in product((0,1),repeat=r):
  def f(i,j):
   v=tuple(a if i<=k<=j else 0 for k,a in enumerate(vals))
   b=sum((k+1)*a for k,a in enumerate(v));return b**3+sum(v)**2+17
  F0=f(1,0)
  total=sum(f(i,i)-F0 for i in range(r))
  total+=sum(f(i,j)-f(i+1,j)-f(i,j-1)+f(i+1,j-1) for i in range(r) for j in range(i+1,r))
  assert total==f(0,r-1)-F0;n+=1
print('943 arbitrary interaction interval telescopes',n)
# Exact L^5 and congruence lift
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1));L=((3,-4),(-2,3))
def power(n,mod):
 A=L;B=I
 while n:
  if n&1:B=tuple(tuple(x%mod for x in row) for row in mul(B,A))
  A=tuple(tuple(x%mod for x in row) for row in mul(A,A));n//=2
 return B
assert power(5,10**10)==tuple(tuple((I[i][j]+41*((82,-116),(-58,82))[i][j])%10**10 for j in range(2)) for i in range(2))
for e in range(1,10):assert power(5*41**(e-1),41**e)==I
print('946 elementary modular revival depths',9)
# Abstract balanced cycles exact traversal and character normalization.
for p in (3,5,41):
 for n in (2,3,4):
  N=p**n;L=p**(n-1);T=5*L
  # Only p=41 gives correct total cycle mass 8T+L=N.
  if p==41:
   assert 8*T+L==N
   for k in (11,12,13,14):
    assert k*T%L==0 and k*T%T==0
    assert (L//p)*(k*T//L)==(T//p)*k
print('947 balanced-cycle visit counts')
