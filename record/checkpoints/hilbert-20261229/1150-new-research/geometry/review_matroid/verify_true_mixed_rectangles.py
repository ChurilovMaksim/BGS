from fractions import Fraction as F
from collections import Counter
import json
C=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def dd(f,X):
 if len(X)==1:return f(X[0])
 return (dd(f,X[1:])-dd(f,X[:-1]))/(X[-1]-X[0])
for a in [F(1,3),F(-2,5),F(5,2)]:
 for x in [F(1,7),F(-3,4),F(3,8),F(11,4)]:
  for y in [F(2,7),F(8,3),F(-4,7),F(9,8)]:
   r=x+y+a*x*y
   if len({F(0),x,y,r})<4:continue
   for power in range(10):
    f=lambda z:z**power
    lhs=f(r)-f(x)-f(y)+f(F(0))
    rhs=x*y*(dd(f,[F(0),x,r])+(1+a*y)*dd(f,[F(0),y,r])+a*dd(f,[x,r]))
    ck(lhs==rhs,"exact_mixed_composition")
for n in range(2,24):
 old=set(range(2,10))
 for i in range(1,n):old.update(41**i+m+1 for m in range(8,16))
 for i in range(1,n):
  for j in range(i,n):
   a,b=41**i,41**j
   for s in range(1,8):
    z=a+b-s
    ck(z not in old and z%41!=0 and z<40*41**(n-1),"all_corner_grades_disjoint");old.add(z)
    if i<j:
     ck(3*b-32>a+b-2-s,"terminal_join_pointwise")
     for k in range(i,j):
      q=41**k
      ck(b-1+2*q-31>a+b-2-s,"earlier_join_must_be_differenced")
     if j>=i+2:
      ck(3*a-32<a+b-2-s,"pointwise_at_first_join_countermodel")
print(json.dumps({"status":"PASS","checks":dict(sorted(C.items()))},sort_keys=True))
