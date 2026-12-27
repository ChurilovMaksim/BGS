from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
T=[2,6]
for j in range(2,9):T.append(6*T[-1]-T[-2])
A=[0,1];B=[1,0]
for j in range(2,8):A.append(6*A[-1]-A[-2]);B.append(6*B[-1]-B[-2])
c={-2:F(1,11),-1:F(-1,7),0:F(2,3),1:F(1,5),2:F(1,9)}
for m in (3,5,7):
 h=isqrt((T[m]-2)//4)
 direct=F(0);nn=0
 for n in product(c,repeat=m):
  if sum(n[j]*A[j] for j in range(m))%h==0 and sum(n[j]*B[j] for j in range(m))%h==0:
   direct+=(-1 if sum(n)%2 else 1)*prod(c[v] for v in n);nn+=1
 trace=F(0);nk=0
 for a in range(4):
  for k in product(range(-1,2),repeat=m):
   n=tuple(6*k[j]-k[j-1]-k[(j+1)%m]+a for j in range(m))
   if all(v in c for v in n):
    trace+=(-1)**a*prod(c[v] for v in n);nk+=1
 assert direct==trace and nn==nk
 print(m,h,'nonzero summands',nn,'exact sum',direct)
