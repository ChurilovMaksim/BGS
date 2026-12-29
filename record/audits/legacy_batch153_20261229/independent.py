from fractions import Fraction as F
from itertools import product
import random,sys
rng=random.Random(19731974);count=0
def ck(b):
 global count
 if not b:raise ArithmeticError(f'check {count} failed')
 count+=1
I=(1,0,0,1);T=(3,2,4,3)
def add(a,b,m):return tuple((x+y)%m for x,y in zip(a,b))
def mul(a,b,m):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%m for i,j in product(range(2),repeat=2))
def power(x,k,m):
 a=I
 while k:
  if k&1:a=mul(a,x,m)
  x=mul(x,x,m);k//=2
 return a
def pair(x,k,m):
 if k==0:return I,(0,0,0,0)
 p,s=pair(x,k//2,m);p2=mul(p,p,m);s2=add(s,mul(p,s,m),m)
 return (mul(p2,x,m),add(s2,p2,m)) if k%2 else (p2,s2)
def val(x):
 if x==0:return 100
 t=0
 while x%41==0:t+=1;x//=41
 return t
def expected(h,k):return val(k) if h%5==0 else 1+val(h)+val(k) if k%5==0 else 0
for h in [*range(1,31),41,82,205,41**2,5*41**3]:
 for k in [*range(2,24),41,82,205,41**2,5*41**3]:
  b=expected(h,k);N=41**(b+1);A=power(T,h,N);_,P=pair(A,k,N)
  ck(min(val(x) for x in P)==b);d=41**b;ck(all(x%d==0 for x in P));q=tuple(x//d%41 for x in P);ck((q[0]*q[3]-q[1]*q[2])%41!=0)
for N in range(2,31):
 for H in range(1,N+1):
  A=[F(rng.randrange(-5,6),7) for _ in range(N)]
  q=lambda x,j:[x[(i-j)%N] for i in range(N)]
  mean=[sum(q(A,j)[i] for j in range(H))/H for i in range(N)]
  B=[sum(F(H-1-j,H)*q(A,j)[i] for j in range(H-1)) for i in range(N)]
  ck(all(A[i]==mean[i]+B[i]-q(B,1)[i] for i in range(N)))
for n in range(1,5):
 N=41**n;Tn=5*41**(n-1);total=0;cubic=0
 for s in range(1,n+1):
  Ts=5*41**(s-1);num=Ts-(5*41**(s-2) if s>1 else 0);r=8*(n-s+1);total+=num*r;cubic+=num*r**3
 r0=8*n;total+=1;cubic+=(r0+1)**3-r0**3
 ck(total==N);ck(cubic<2000*N)
for N in range(3,36,2):
 g=sorted({0,1,N-1});valid=[(a,b) for a,b in product(range(N),repeat=2) if (b-a)%N in g]
 plus=sum(a<=b for a,b in valid);minus=sum(a<b for a,b in valid)
 ck(plus==N*(len(g)+1)//2 and minus==N*(len(g)-1)//2)
 for v in range(N):ck((2*v%N==0)==(v==0))
ck(F(7,3)*F(2,7)==F(2,3));ck(3*F(2,7)<1)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact modular center/coboundary/cubic depth/paired seam controls; not fixed-coupling canonical proof.')
