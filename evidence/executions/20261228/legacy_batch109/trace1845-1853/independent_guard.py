from fractions import Fraction as F
from itertools import product
from math import gcd
def need(c,m):
 if not c:raise ValueError(m)
checks=[0]*5
# Actual 41-adic multiplier order, Hensel lifted sqrt2; exact.
p=41;r=17
for n in range(1,30):
 N=p**n
 if n>1:
  r=next(r+a*(N//p) for a in range(p) if (r+a*(N//p))**2%N==2)
 a=(3+2*r)%N; T=5*p**(n-1)
 need(pow(a,T,N)==1 and pow(a,T//5,N)!=1 and (n==1 or pow(a,T//p,N)!=1),'exact order')
 need(1+sum(8*5*p**(s-1) for s in range(1,n+1))==N,'cycle total')
 need(F(1)+sum(F(p**(2*s)-p**(2*s-2),5*p**(s-1))for s in range(1,n+1))==1+F(42,5)*(N-1),'tooth squares')
 checks[0]+=3
for n in range(1,26):
 d=F(117,100)*41**(2*n)/10**80
 need(d<F(5098,1000),'finite delta')
 if n<=24:need(d<F(3033,10**6),'finite small delta')
 checks[1]+=1
# Fixed support finite subgroup annihilator: three frequencies (basis pairs).
for m in range(2,50):
 for a,b in product(range(m),repeat=2):
  if not (a or b):continue
  k=[a,b,(a+b)%m]
  need(sum(x==0 for x in k)<=1,'three frequency witnesses')
  checks[2]+=1
# Character multiplicities: enumerate small h,J,k ranges, no high dimensions.
for h,J,k in product(range(2,5),range(2,6),range(1,4)):
 for t in range(h):
  ca=sum(sum(v)%h==t for v in product(range(h),repeat=k))
  cu=sum(sum(v)%J!=0 for v in product(range(J),repeat=k))
  need(ca*cu==h**(k-1)*(J**k-J**(k-1)),'character capacity')
  checks[3]+=1
# exact normalized squared Schmidt spectrum in monomial example
for N in range(3,500):
 v=F(N,N+1);u=F(1,N+1);norm=F(N*(N-1),N+1)
 need((N-1)*v*v+(N*N-N)*u*u==norm,'Schmidt HS norm')
 need(v*v/norm==F(N,N*N-1),'largest eigenvalue')
 checks[4]+=2
print('PASS',checks)
