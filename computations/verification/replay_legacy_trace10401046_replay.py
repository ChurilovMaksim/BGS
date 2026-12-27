if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import defaultdict
rho=F(99,100)
assert 16*(rho/2-rho**3/16)**2>F(30186,10000)>F(8,3)
# 1041 graph rank for arbitrary partial masks incl half-turn
num=0
for n in range(2,13):
 for h in range(1,n):
  for bits in range(1<<n):
   parent=list(range(n))
   def f(i):
    while parent[i]!=i:i=parent[i]
    return i
   cnt=0
   for i in range(n):
    if bits>>i&1:
     a,b=f(i),f((i+h)%n)
     if a!=b:parent[a]=b;cnt+=1
   assert 4*cnt>=bits.bit_count()
   num+=1
print('rank controls',num)
# 1042/45 Jensen and convolution inequalities, scaled exactly
num=0
K=[F(1,1+min(i,5-i)**2) for i in range(5)]
for n in product(range(4),repeat=5):
 S=[sum(K[(i-j)%5]*n[j] for j in range(5)) for i in range(5)]
 assert sum(a*b*b for a,b in zip(n,S))<=sum(K)**2*sum(a**3 for a in n)
 for R in range(1,4):
  H=[sum(K[(i-j)%5]*n[j] for j in range(5) if n[j]>R) for i in range(5)]
  assert sum(a*b for a,b in zip(n,H))**2<=sum(K)**2*sum(a*a for a in n)*sum(a*a for a in n if a>R)
 num+=1
print('occupancy controls',num)
# 1043 affine convolution on cyclic ring: enumerate directly then compose
p=[F(1,6),F(2,6),F(3,6)]
for b in range(1,8):
 direct=[F(0)]*3
 for seq in product(range(3),repeat=b):
  mass=F(1)
  for v in seq:mass*=p[v]
  direct[sum(v*2**i for i,v in enumerate(seq))%3]+=mass
 d=[F(1),F(0),F(0)]
 for i in range(b):
  e=[F(0)]*3
  for j,k in product(range(3),repeat=2):e[(j+k*2**i)%3]+=d[j]*p[k]
  d=e
 assert direct==d and sum(d)==1
print('affine controls 7')
# 1046 finite differences positive degree and Euler numerator identity
num=0
for ell in range(1,15):
 def C(x):
  return comb(x+ell-1,ell-1) if x>=0 else 0
 for A,B in product(range(1,21),repeat=2):
  value=sum((-1)**j*comb(ell,j)*C(A-j)*C(B-j) for j in range(ell+1))
  if ell==1:assert value==0
  # diagonal generating rational coefficient
  if A==B and ell>=2:
   rhs=sum(comb(ell-1,i)**2*comb(A-i+ell-2,ell-2) for i in range(min(A,ell-1)+1))
   assert value==rhs
  num+=1
print('mixed/diagonal controls',num)
# 1044 exact kinetic identity, +/-1 phases w/2 dimensions, Hermitian arbitrary integer entries
num=0
for lam in product((-1,1),repeat=3):
 for v in product(range(-1,2),repeat=3):
  A=[[v[0],v[1],v[2]],[v[1],0,0],[v[2],0,0]]
  for m in range(1,8):
   S=[[sum((lam[a]*lam[b])**j*A[a][b] for j in range(m)) for b in range(3)] for a in range(3)]
   assert sum(x*x for row in S for x in row)==sum(A[a][b]**2*(m if lam[a]==lam[b] else m%2)**2 for a,b in product(range(3),repeat=2))
   num+=1
print('kinetic controls',num)
