from fractions import Fraction as F
from itertools import product
import random,sys,math
rng=random.Random(19871988);count=0
def ck(b):
 global count
 if not b:raise ArithmeticError(f'check {count} failed')
 count+=1
def mul(a,b):
 n=len(a);return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def tr(a):return sum(a[i][i] for i in range(len(a)))/len(a)
def power(a,k):
 n=len(a);r=[[F(int(i==j)) for j in range(n)] for i in range(n)]
 for _ in range(k):r=mul(r,a)
 return r
for n in (2,3,4):
 for m in (2,3,4,5):
  for _ in range(12):
   bs=[]
   for k in range(m):
    a=[[F(0) for j in range(n)] for i in range(n)]
    for i in range(n):
     for j in range(i,n):a[i][j]=a[j][i]=F(rng.randrange(-3,4),5)
    bs.append(a)
   sq=[mul(a,a) for a in bs];S=[[sum(a[i][j] for a in sq) for j in range(n)] for i in range(n)]
   M={r:F(0) for r in (1,2,3)}
   for signs in product((-1,1),repeat=m):
    X=[[sum(s*a[i][j] for s,a in zip(signs,bs)) for j in range(n)] for i in range(n)]
    for r in M:M[r]+=tr(power(X,2*r))/2**m
   ck(M[1]==tr(S))
   for r in (2,3):ck(0<=M[r]<=(2*r-1)**r*tr(power(S,r)))
# exact threshold rearrangement and annealed Holder exponent budget
for k in range(2,10):
 for p in range(k+1,k+15):
  s=F((k-1)*(p-1),p-k)
  a=s*k/(p*(s+1)-1);b=F(k*(p-1),1)/(p*(s+1)-1)
  ck(a+b==1)
  ck(s>k-1 and 1+F(k-1)*s/(s-1)<=p)
# exact polynomial divisor echo calibration for 41-adic sizes
for n in range(2,16):
 N=41**n
 for ell in range(1,n):
  h=41**ell;eta=F(h,N)
  if N*eta**2<=1:continue
  r=3
  while N*eta**r>1:r+=1
  ck(N*eta**r<=1<N*eta**(r-1))
  m=(1/(N*eta**r)).__ceil__();last=m*eta
  kappa=N*eta**r*m
  ck(1<=kappa<=2)
  ck(last<=eta+1/(N*eta**(r-1)))
  ck(r-1>=2)
# finite-difference polynomial gains exactly product shifts times highest derivative
for r in range(1,7):
 for _ in range(30):
  xs=[F(rng.randrange(1,8),9) for _ in range(r)]
  x=F(rng.randrange(-7,8),11)
  val=sum((-1)**(r-sum(t))*(x+sum(a*b for a,b in zip(t,xs)))**r for t in product((0,1),repeat=r))
  ck(val==math.factorial(r)*math.prod(xs))
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact matrix moments, sharp threshold, subgroup echo calibration and finite differences; not full native asymptotic.')
