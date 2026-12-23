"""Exact rational checks of the isolated principal rail slopes; no spectral computation."""
from fractions import Fraction as F
from math import factorial

def require(c):
 if not c:raise AssertionError('principal rail slope interval')
def atan_bracket(x,n):
 s=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n));d=x**(2*n+1)/(2*n+1)
 return (s,s+d) if n%2==0 else (s-d,s)
a,b=atan_bracket(F(1,5),16);c,d=atan_bracket(F(1,239),6)
pilo=16*a-4*d;pihi=16*b-4*c
require(F(314159265358979,10**14)<pilo<pihi<F(314159265358980,10**14))
pm=(pilo+pihi)/2;pe=(pihi-pilo)/2

def sincos(t,cosine):
 # t is a rational multiple of pi. Reduce to the half-pi interval, exact signs.
 t=(t+1)%2-1;sgn=1
 if t>F(1,2):t=1-t;sgn=-1 if cosine else 1
 elif t<-F(1,2):t=-1-t;sgn=-1 if cosine else 1
 x=t*pm;v=F(0)
 for j in range(12):
  k=2*j+(0 if cosine else 1);v+=(-1)**j*x**k/factorial(k)
 # Both Taylor truncations are valid with derivative at most one; use a common conservative order.
 err=F(2)**24/factorial(24)+abs(t)*pe
 return sgn*v,err
intervals=[(-57,-55),(-210,-207),(-175,-172),(0,0),(138,141),(180,183),(116,119)]
for j,(lo,hi) in enumerate(intervals):
 t=F(2*j+1,7);s,se=sincos(t,False);c,ce=sincos(t,True);cc,cce=sincos(2*t,True)
 v=-s/5+(c+cc)/50;err=se/5+(ce+cce)/50
 if j==3:require(t==1 and lo==hi==0);continue
 require(F(lo,1000)<v-err<v+err<F(hi,1000));print(j, float(v-err),float(v+err))
print('PASS: exact pi bracket, rational Taylor slopes, isolated q0 carrier')
