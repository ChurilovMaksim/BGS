from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError('optimized')
# Finite Jordan ground-loss matrix recurrence (det sign via exact rational continuants).
def detjac(m,r,x):
 a=1;b=0
 for j in range(m):
  a,b=((r*r+(j<m-1)-x*x)*a-r*r*b),a
 return a
n=0
for m in range(1,60):
 for r in [F(1,2),F(3,4),F(1),F(5,4),F(2)]:
  # determinant at x=0 equals r^(2m), at r=m/(m+1), x=1-r equals zero.
  assert detjac(m,r,0)==r**(2*m); n+=1
 r=F(m,m+1)
 assert detjac(m,r,1-r)==0
 # explicit linear ground vector and energy at transition
 u=[F(i+1,m) for i in range(m)]
 assert sum((a-r*b)**2 for a,b in zip([0]+u,u))==(1-r)**2*sum(x*x for x in u)
# codimension budgets for dilation and resilience
k=0
for K in range(10,101):
 for g in range(K//10+1):
  for p in range(K//10+1):
   for q in range(1,K//10+1):
    assert g+p+3*(2*q-1)<K;k+=1
# dyadic overweight multiplier count: 2^count >= k/128.
a=0
for N in range(1,1001):
 M=[];t=8
 while t<=N:M.append(t);t*=2
 for j in range(1,N+1):
  count=sum(m*j>64*N for m in M)
  assert 128*2**count>=j;a+=1
 # geometric reciprocal dyadic K>m is bounded 2/m
 for j in range(1,max(2,N//4)):
  assert sum(F(4,m) for m in M if m>4*j)<=F(2,j)
# The actual compressed Markov identity: diagonal phases cancel exact squared entries.
# Graph scalar resolvent accretivity factor h radial algebra rational at finite points.
z=0
for r in [F(1,2),F(2,3),F(3,4),F(9,10)]:
 for t in range(-100,101):
  u=F(1-t*t,1+t*t);v=F(2*t,1+t*t)
  den=(1-r*u)**2+(r*v)**2
  re=r*((1-u)*(1-r*u)+r*v*v)/den
  assert re==r*(1+r)*(1-u)/den
  assert re>=r*(1-u)/(1+r)
  z+=1
print('PASS',n,'Jordan determinants,59 critical vectors,',k,'matricial codimension budgets,',a,'dyadic overcrowding counts,',z,'radial accretivity checks')
