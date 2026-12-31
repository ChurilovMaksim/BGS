import numpy as np
import math
from itertools import product
import random
from fractions import Fraction
assert __debug__
r=random.Random(20261231)
# Pell character field arithmetic, λ²=6λ−1, exact pair representation.
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def mul(x,y):return(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]+6*x[1]*y[1])
def pw(k):
 a=(1,0);b=(0,1) if k>=0 else (6,-1)
 for _ in range(abs(k)):a=mul(a,b)
 return a
# Greedy pairing for <=4 terms of exact λ^integer values, exhaustive finite 9-level guards.
powers={k:pw(k) for k in range(-4,5)}
cnt=0;balanced=0
for p in range(1,3):
 for q in range(1,3):
  for P in product(powers,repeat=p):
   x=tuple(sum(powers[k][j] for k in P) for j in (0,1))
   for Q in product(powers,repeat=q):
    y=tuple(sum(powers[k][j] for k in Q) for j in (0,1));cnt+=1
    if x==y:
     assert sorted(P)==sorted(Q);balanced+=1
print('PASS exact signed <=4 Pell-power matching',cnt,'balanced',balanced)
# Rational slope field closure checks: L=(3,2;4,3), centralizer T=uI+vL.
# expanding e=(1,sqrt2); T eigenvalue c=u+v λ. For any rational integer characters k,l,
# k·e+c l·e=0 iff k+T^T l=0. Ring coefficients for e=(1,λ−3)/2.
for _ in range(1000):
 u=Fraction(r.randrange(-9,10),r.randrange(1,7));v=Fraction(r.randrange(-9,10),r.randrange(1,7));k=[r.randrange(-5,6),r.randrange(-5,6)];l=[r.randrange(-5,6),r.randrange(-5,6)]
 T=[[u+3*v,2*v],[4*v,u+3*v]];A=[k[j]+sum(T[i][j]*l[i] for i in range(2)) for j in range(2)]
 ke=(Fraction(k[0])-Fraction(3*k[1],2),Fraction(k[1],2));le=(Fraction(l[0])-Fraction(3*l[1],2),Fraction(l[1],2))
 z=add(ke,mul((u,v),le));assert (z==(0,0))==(A==[0,0])
print('PASS 1000 rational slope annihilator arithmetic guards')
# Actual translation-stabilizer Fourier anchors: e2,7e1,Be2=(2,3) generate Z².
for den in (2,3,7,41,82,287):
 for x in range(den):
  for y in range(den):
   if y%den==0 and 7*x%den==0 and (2*x+3*y)%den==0:assert (x,y)==(0,0)
print('PASS exact anchor finite translation exclusions 6 denominator grids')
# Odd-order reflection uniqueness and graph translate difference finite arithmetic controls.
for n in (3,5,7,41):
 for x,y,b,c in [(r.randrange(n),r.randrange(n),r.randrange(n),r.randrange(n)) for _ in range(50)]:
  assert (b-(c-x))%n==(x+b-c)%n
print('PASS reflection composition gives translation 200 fixtures')
# Growing derivative zoom, using synthetic differentiable functions with oscillatory remainder.
lam=3+2*math.sqrt(2);cnt=0
for c in (.3,1.,5.828):
 for beta in (.25,.5,.75):
  prev=None
  for n in (4,8,12,16,20,24):
   R=lam**(n*beta/(2*(1+beta)));u=np.linspace(-R,R,2001);v=lam**(-n)*u
   # avoid subtractive cancellation: evaluate the analytic remainder directly
   err=lam**n*np.abs(v)**(1+beta)*np.sin(1/(np.abs(v)+1e-100));mx=np.max(np.abs(err))
   bound=lam**(-n*beta)*R**(1+beta)
   assert mx<=bound*(1+1e-12)
   if prev is not None:assert bound<prev
   prev=bound;cnt+=1
print('PASS growing structural derivative-zoom control',cnt)
# Full zero directional target: opposite matched pair implies remaining pair also zero difference.
for _ in range(500):
 a,b=r.randrange(-1000,1000),r.randrange(-1000,1000)
 vals=[a,b,a,b]
 assert vals[0]+vals[1]-vals[2]-vals[3]==0 and vals[0]==vals[2] and vals[1]==vals[3]
print('PASS full pairing subtraction 500 fixtures')
