"""Use original checked interval replay (either root-parent or published repository path).
All predicates exact rational or integer. No large matrix diagonalization.
"""
from fractions import Fraction as Q
import runpy
from pathlib import Path
p=Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')
from math import isqrt
v=runpy.run_path(str(p))
lo,hi,WL,L,BU=(v[k] for k in ('lo','hi','WL','L','BU'))
root=lambda x: Q(isqrt(x.numerator*10**26//x.denominator)+1,10**13)
a,b=Q(10753,10**6),Q(4684,10**6);r=4*3**108;N=3**109
u=root(a*a+20*a*b+Q(20,7)*b*b)
av=a*a*(Q(1,2)+Q(1,r))+20*a*b*(Q(2,5)+Q(1,r))+Q(20,7)*b*b*(Q(1,3)+Q(1,r))
P=av/Q(136,100)
M=Q(3,4)*(122*a*a+40*a*b+Q(20,7)*b*b)
J=Q(3,4)*(Q(451,100)*a*a+40*a*b*root(Q(50,r))+Q(20,7)*b*b*50/r)
Lbig=(M+3*P)/(2*Q(314,100)**2*Q(99,100))+Q(1,2)*J/(4*Q(99,100))
E=(Q(44,7)*root(Q(24))*3* u/16)+root(Q(8))*(root(2*P)+root(Q(11,3)*P+Q(16,3)*Lbig))
print('NUMERICS', *(float(x) for x in (P,u,M,J,Lbig,E)))
if not ((Q(1359,500)**121>r) and (sum(Q(1,j) for j in range(1,51))<Q(451,100)) and (r>10**49) and (Q(314,100)/2-Q(22,7)**3/(48*r*r)>Q(25,16))):raise ArithmeticError('harmonic bounds')
if not (u<Q(345,10000) and P<Q(355,10**6) and Lbig<Q(726,10**6) and E<Q(478,1000)):raise ArithmeticError('transport bounds')
for D in (4,):
 tail=BU;cross=Q(0)
 for d in range(1,D+1):
  n=3**d;c=Q(3,n)
  for k in range(n//4+1,(n+1)//2):
   if k%3==0:continue
   t=Q(4*k,n); h=hi[int(L*t)]
   tail-=h*c*c
   B=(u+Q(3,10)*u*u)*Q(3,4)*t+2*P
   if d>1:cross+=2*h*c*B
 X=BU/WL+cross/WL+2*E*root(tail/WL)+E*E-1+Q(20,N)
 if not (tail>0 and tail/WL<Q(139,10000) and cross/WL<Q(765,10000) and X<-Q(24,1000)):raise ArithmeticError(D,tail,cross,X)
 print("PASS first four exact atom layers, tail/RSS separation, signed full-window Q(3^109)/W<−.024; upper",float(X))
