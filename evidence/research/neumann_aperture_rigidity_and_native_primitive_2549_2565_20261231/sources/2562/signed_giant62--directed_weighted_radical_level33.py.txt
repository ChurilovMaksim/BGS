from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
from decimal import Decimal as D,getcontext
getcontext().prec=65
def dec(z): return str(D(z.numerator)/D(z.denominator))
@lru_cache(None)
def power(m,k):
 if k==0:return m
 return ((m+1)**(k+1)-1-sum(comb(k+1,j)*power(m,j) for j in range(k)))//(k+1)
def moments(q,k):
 r=Q(5,q);z=Q(0)
 for lo,hi,c in [(q//4,3*q//10,Q(5,4)),(3*q//10,7*q//20,Q(7,4))]:
  for j,f in ((0,c*c),(1,-2*c),(2,1)):
   z+=f*r**(k+j)*(power(hi,k+j)-power(lo,k+j))
 return 256*z
n=33;N=41**n;s=Q(N,10**80);b=N*s*s;nu=Q(6603300-112,4000**2)
H=[]
for k in range(23):
 z=Q(0)
 for j in range(n):
  q=N//41**j
  # all clocks multiples T_q=5q/41 correspond to t=5 h/(N/q*41); q index as this series
  qq=41**(j+1);z+=(moments(qq,k)-(moments(qq//41,k) if j>0 else 0))/41**(2*j)
 H.append(z)
y=sval=Q(0)
for k in range(22):
 y+=(-nu*b)**k*H[k]/factorial(k)
z=y+(nu*b)**22*H[22]/factorial(22)
print('target: lo,hi',dec(y),dec(z))
err=24*(2*1280000*Q(7,4)*b*s)+Q(340*7,4)*b/Q(10**26)+Q(10,10**50)
print('lo,hi broadened',dec(y-err),dec(z+err),dec(err))
