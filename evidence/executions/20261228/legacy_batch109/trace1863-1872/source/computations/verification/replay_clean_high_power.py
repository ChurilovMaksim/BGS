#!/usr/bin/env python3
"""Exact rational and quadratic-surd tests of the p20/p23 clean arithmetic.
Not a simulation of the quantum signed transfer or a native limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import defaultdict
from random import Random
import math
El=F('2.718'); Eh=F('2.719'); tau=F(1,10**80)
esum=sum(F(1,math.factorial(j)) for j in range(10)); etail=F(11,10*math.factorial(10))
assert El<esum<esum+etail<Eh
r={0:F(1),-1:F(1,2),1:F(1,2),-7:-F(1,2),7:-F(1,2),-6:-F(1,4),6:-F(1,4),-8:-F(1,4),8:-F(1,4)}
g=[]
for j in range(-9,10):
 re=(F(1,2) if abs(j)==7 else 0)+F(1,10)*r.get(j,0)-(F(1,10) if j==0 else 0)
 im=-(r.get(j-1,0)-r.get(j+1,0))/F(200)
 if re or im:g.append((j,0,abs(re)+abs(im)))
 for b in (-1,1):
  if r.get(j,0):g.append((j,b,abs(r.get(j,0))*F(7,1000)))
assert len(g)==32 and sum(z for _,_,z in g)==F(593,500)
M=defaultdict(F)
for j,b,z in g:M[max(1,abs(j))]+=z*(F('1.415')*abs(j)+abs(b))
assert M=={1:F(10173,50000),2:F(283,20000),5:F(283,16000),6:F(26669,50000),7:F(906717,100000),8:F(17721,25000),9:F(2547,80000)}
D=F('8.23')*10**18
assert F(44,7)*sum(v*Eh**(5*h) for h,v in M.items())<D
p=23; t=D*tau; b=F(1,10);a=F(49,10);s=F(5)
assert 9*t<F(1,2)
MS=8**p*Eh**5*(p/(El*a))**p; MU=9**p*(2*p/(El*a))**(2*p)
BSc=MS*24*t/(El*(b/20-24*t));BSr=MS*4*t/(El*(b/121-4*t))
BUc=MU*24*t/(El*(F('5.656')*b-24*t));BUr=MU*4*t/(El*(b/F('1.031')-4*t))
BFc=24*t/(El*(s/20-24*t));BFr=4*t/(El*(s/121-4*t))
near=lambda p:sum(F(1,2**(j*p)) for j in [2,3,4])+F(1,2**(2*p))/(1-F(1,2**p))
assert max(BSc,BSr)<F('3.687e-30')
assert max(BUc,BUr)<F('6.589e-14')
assert max(BFc,BFr)<F('3e-60')
assert near(p)<F('2.843e-14')
assert F('1.01')*near(p)+max(BSc,BSr)+max(BUc,BUr,BFc,BFr)<F(1,10**13)
assert 9*F('.23925')**2>F(1,2)
assert 1+F('.172')/F('5.656')<F('1.031')
# Independent p20 alternative from earlier companion.
p=20; sig=F(41,9); b=F(1,8);a=sig-b;D=176*Eh**41;t=D*tau
M=48**p*Eh**5*(p/(El*a))**p+12**p*(2*p/(El*a))**(2*p)
Bc=M*24*t/(El*(b/20-24*t));Br=M*4*t/(El*(b/121-4*t))
assert max(Bc,Br)<F('4.5e-15') and near(p)<F('1.82e-12')
assert F('1.01')*near(p)+max(Bc,Br)<F(1,5*10**11)
assert 64/F('5.656')*(1+F('.172')/F('5.656'))<12
print('PASS exact physical 32-term grouped symbol, p20/p23 rational relative moment/Schur budgets')

# Exact Q(sqrt2) arithmetic for integer near/far geometry and dyadic ratios.
class Q:
 def __init__(self,a=0,b=0): self.a=F(a); self.b=F(b)
 def __add__(self,x):
  x=x if isinstance(x,Q) else Q(x);return Q(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self):return Q(-self.a,-self.b)
 def __sub__(self,x):return self+-x if isinstance(x,Q) else self+Q(-x)
 def __mul__(self,x):
  x=x if isinstance(x,Q) else Q(x);return Q(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
 __rmul__=__mul__
 def sign(self):
  a,b=self.a,self.b
  if not a:return (b>0)-(b<0)
  if not b:return (a>0)-(a<0)
  if (a>0)==(b>0):return 1 if a>0 else -1
  v=a*a-2*b*b
  return ((v>0)-(v<0))*(1 if a>0 else -1)
 def __lt__(self,x):return (self-(x if isinstance(x,Q) else Q(x))).sign()<0
 def __le__(self,x):return (self-(x if isinstance(x,Q) else Q(x))).sign()<=0
 def __abs__(self):return self if self.sign()>=0 else -self

def eo(l):return Q(F(l[0],2),F(l[1],4)),Q(F(l[0],2),-F(l[1],4))
def typ(l):
 u,s=map(abs,eo(l));r=max(u,s);k=0
 while Q(2**(k+1))<=4*r:k+=1
 return 1 if u<=s else -1,k,r
rng=Random(26122723);tall=[0]*4
for _ in range(20000):
 l=(rng.randint(-300,300),rng.randint(-300,300));u=(rng.randint(-1000,1000),rng.randint(-1000,1000))
 lp=(3*l[0]+2*l[1]+u[0],4*l[0]+3*l[1]+u[1])
 if l==(0,0) or lp==(0,0):continue
 t,k,r=typ(l); t2,k2,r2=typ(lp); x=max(Q(abs(u[0])),Q(0,F(abs(u[1]),2)))
 e=t2*(k2+1)-t*(k+1); ratio=F(2)**e
 if t==t2:
  assert Q(ratio)<=8*(Q(1)+x); tall[0]+=1
 elif t==1:
  assert ratio<=1;tall[1]+=1
 else:
  assert Q(ratio)<=9*x*x
  assert F('5.656')*r<=x and r2<=F('1.031')*x
  tall[2 if k2-k<=2 else 3]+=1
assert all(c>0 for c in tall)
print('PASS exact quadratic-surd type and reverse dyadic checks, cases',tall)

# True entropy thresholds using rational log bounds, no decimal guessed margin.
def logint(x,n=200):
 z=(F(x)-1)/(F(x)+1); v=2*sum(z**(2*j+1)/F(2*j+1) for j in range(n));err=2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z));return v-err,v+err
assert logint(F('5.829'))[1]<F('1.763')
assert logint(10)[0]>F('2.3') and logint(2)[1]<F('.694') and logint(F(100,42))[0]>F('.867')
for eps,D,alphabet,prim in [(F('.94'),F('3.8'),F('1.763'),False),(F('.975'),F(5),F('.694'),True)]:
 assert eps*alphabet<(1-eps)*F('29.9')
 assert D*eps*alphabet/2<F('3.225')
 if prim: assert eps*alphabet<F('.867')
print('PASS exact final high-density applications and primitive entropy margins')
