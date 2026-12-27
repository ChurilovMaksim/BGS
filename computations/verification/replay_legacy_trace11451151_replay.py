if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial
# 1145 periodic recenter identity exact on mod lattice
num=0
N=41
for den in range(3,30):
 for x,y in product(range(-den//2,den//2+1),repeat=2):
  a=(F(x,den),F(y,den)); raw=(3*a[0]-4*a[1],-2*a[0]+3*a[1]); anew=tuple(t-(t+F(1,2)).__floor__() for t in raw)
  J=lambda a:(a[1],-a[0])
  A=lambda w:(3*w[0]+2*w[1],4*w[0]+3*w[1])
  nd=tuple(new-old for new,old in zip(anew,raw));v=tuple(N*t for t in J(a));vp=tuple(N*t for t in J(anew))
  rounds=lambda v:tuple((t+F(1,2)).__floor__() for t in v)
  d,dp=rounds(v),rounds(vp)
  b=tuple(N*t-i+j for t,i,j in zip(J(nd),dp,A(d)))
  E=tuple(t-i for t,i in zip(v,d));Ep=tuple(t-i for t,i in zip(vp,dp))
  assert b==tuple(i-j for i,j in zip(Ep,A(E)))
  assert max(abs(b[0]),F(abs(b[1]),1)/F(7,5))<4
  num+=1
print('integer recenter controls',num)
# 1148 dyadic exponents in N: M=N^x, K=M sqrtN. Check all five bracket terms.
num=0
for i in range(60,201):
 x=F(i,100);k=x+F(1,2);factor=x+2*min(x-1,0)
 for e in [-k,-F(3,4)*k,1-F(63,40)*k,-1-F(1,4)*k,-20]:
  assert factor+2*e<=-F(5,4)
  num+=1
print('radial dyadic exponent controls',num)
# 1149 angular Chebyshev identities and mirror signs via exact polynomial differentiation
import sympy as S
x=S.symbols('x')
r=(1-S.chebyshevt(7,x))*(1+x);P=S.diff(r,x);Q=(1-x*x)*S.diff(P,x)-x*P
assert r.subs(x,1)==0 and r.subs(x,-1)==0
assert Q.subs(x,-1)==2 # angular r'' =2, physical 8pi²
E=-343*S.chebyshevu(6,x)+S.diff(Q,x).subs(x,-x)/10
D=-S.chebyshevt(7,x)+r.subs(x,-x)/10
Qd=(1-x*x)*S.diff(D,x,2)-x*S.diff(D,x)
assert S.expand(-S.diff(Qd,x)-E)==0
print('rail and mirror polynomial identities PASS')
# 1150 mod-17 exact period and conservative integer/Taylor error
v=(4,4);a=v;orbit=[]
while a not in orbit:
 orbit.append(a);a=((3*a[0]-4*a[1])%17,(-2*a[0]+3*a[1])%17)
assert len(orbit)==8 and a==v and orbit[1]==(13,4)
assert F(4**49,factorial(49))<F(1,10**32)
# 1151 Schur force and dyadic margins with exact conservative arithmetic
eta=F(1,10**70);tau=F(1,10**80)
assert eta/10>14400*tau and 10**5*tau>1200*tau
# 7^20/e^20 > (7/3)^20>e^17 (use e<3 only too coarse); use ln7>1.9 => 20*(1.9-1)>17
# prove e^1.9<7 by positive series tail
s=sum((F(19,10)**j/F(factorial(j)) for j in range(21)),F())
s+=F(19,10)**21/F(factorial(21))/(1-F(19,220))
assert s<7
assert 20*(F(19,10)-1)>17
print('period, Taylor and Schur/weight margins PASS')
