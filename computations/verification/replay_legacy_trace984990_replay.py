if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from math import gcd,factorial
from fractions import Fraction as F
P=41;K=P**2
q=F(16,K**3)*sum(gcd(j,K)*max(0,K-2*abs(2*j-3*K))**2 for j in range(1,2*K))
assert q==F(24996053120,4750104241) and q-4==F(5995636156,4750104241)
print('984 exact comparison score',q,q-4)
# Independent chromatic derivative via one-side Stirling partition and derivative at zero
s=[[0]*72 for _ in range(72)];s[0][0]=1
for k in range(1,72):
 for i in range(1,k+1):s[k][i]=(i*s[k-1][i]+s[k-1][i-1])%P
r=[]
for k in range(52,72):
 # derivative of (q)_i(q-i)^k at 0
 r.append(sum(s[k][i]*(-1)**(i-1)*factorial(i-1)*pow(-i,k,P) for i in range(1,k+1))%P)
assert r==[11,36,6,13,29,7,29,3,10,7,15,15,4,16,0,39,38,21,34,16]
print('985 exact independent chromatic derivatives',r)
# Exact triangular finite difference identity on an arbitrary polynomial with rational values.
n=0
for h in range(1,70):
 for q in range(-3,4):
  f=lambda j:F((j*j-2*j+5)**3,17)
  lhs=2*f(q)-f(q+h)-f(q-h)
  rhs=sum((h-abs(j))*(2*f(q+j)-f(q+j+1)-f(q+j-1)) for j in range(1-h,h))
  assert lhs==rhs
  n+=1
print('989 triangular curvature exact tests',n)
def mul(A,B,n):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%n for j in range(2)) for i in range(2))
I=((1,0),(0,1));S=((3,4),(2,3));v=0
for e in range(1,5):
 N=P**e;A=I
 for t in range(1,1000):
  A=mul(A,S,N);u=t
  if u%5:delta=1
  else:
   u//=5;val=1
   while u%P==0:val+=1;u//=P
   delta=P**min(e,val)
  assert gcd(N,A[0][1])==delta
  assert A[0][0]%delta==1%delta and A[1][1]%delta==1%delta and A[1][0]%delta==0
  v+=1
assert sum(F(abs(s)*(9-abs(s)),240) for s in range(-8,9))==1
print('990 exact bare divisor/congruence checks and normalized anchor',v)
