#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(374)
Z=(Q(0),Q(0));one=(Q(1),Q(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def norm2(a):return a[0]*a[0]+a[1]*a[1]
def sm(s):
 a=Z
 for b in s:a=add(a,b)
 return a
def R():return(Q(rng.randint(-8,8),rng.randrange(1,8)),Q(rng.randint(-8,8),rng.randrange(1,8)))
phases=[one,(-one[0],one[1]),(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(-5,13),Q(12,13)),(Q(8,17),Q(-15,17))]
assert all(norm2(x)==1 for x in phases)
count=0
for n in range(1,11):
 for _ in range(100):
  A=[[R() for j in range(n)] for i in range(n)];z=[rng.choice(phases) for i in range(n)]
  D=sum(norm2(A[i][i]) for i in range(n));E=sum(norm2(a) for row in A for a in row);assert D<=E
  t=sm(mul(z[i],A[i][i]) for i in range(n));assert norm2(t)<=n*D
  tn=(t[0]/n,t[1]/n);assert norm2(tn)<=D/n
  for i in range(n):assert mul(mul(conj(z[i]),A[i][i]),z[i])==A[i][i]
  # arbitrary time-varying phases, average is still diagonal unchanged
  m=rng.randrange(1,8);zz=[[rng.choice(phases) for i in range(n)] for j in range(m)]
  for i in range(n):assert sm(mul(mul(conj(zz[j][i]),A[i][i]),zz[j][i]) for j in range(m))==(m*A[i][i][0],m*A[i][i][1])
  b=[R() for j in range(m+1)];t=sm(sub(b[j],b[j+1]) for j in range(m));assert t==sub(b[0],b[m])
  # norm bound exact, no square root: choose an exact rational L1 upper bound M for endpoint norms.
  M=max(abs(b[0][0])+abs(b[0][1]),abs(b[m][0])+abs(b[m][1]));assert norm2(t)<=4*M*M
  err=[R() for j in range(m)];w=[Q(rng.randrange(0,20),rng.randrange(1,11)) for j in range(m)];eps=max(abs(x)+abs(y) for x,y in err)
  assert sum(w[j]*norm2(err[j]) for j in range(m))<=sum(w)*eps*eps
  count+=1
print(f'{count} exact independent rational matrix/orbit cases, all deterministic phase/energy/telescope guards PASS')
