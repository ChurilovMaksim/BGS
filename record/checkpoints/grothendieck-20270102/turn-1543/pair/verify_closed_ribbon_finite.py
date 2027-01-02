import json, random
from fractions import Fraction as F
rng=random.Random(1250)
# Algebra in Q(sqrt(2)).
def C(a=0,b=0): return (F(a),F(b))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x):
 d=x[0]**2-2*x[1]**2
 return (x[0]/d,-x[1]/d)
def div(x,y): return mul(x,inv(y))
def pw(x,n):
 if n<0:return pw(inv(x),-n)
 y=C(1)
 for _ in range(n): y=mul(y,x)
 return y
def va(x,y):return tuple(add(a,b) for a,b in zip(x,y))
def vs(x,y):return tuple(sub(a,b) for a,b in zip(x,y))
def sm(c,x):return tuple(mul(c,a) for a in x)
def wedge(x,y):return sub(mul(x[0],y[1]),mul(x[1],y[0]))
la=C(3,2); il=inv(la); one=C(1); two=C(2)
# S=[[3,4],[2,3]], P_u=(S−lambda^-1 I)/(lambda−lambda^-1)
def eig(v):
 x,y=v; den=sub(la,il)
 u=(div(add(mul(sub(C(3),il),x),mul(C(4),y)),den),div(add(mul(C(2),x),mul(sub(C(3),il),y)),den));return u,vs(v,u)
checks=0
for t in range(1,21):
 q=pw(la,-2*t)
 for _ in range(12):
  n=(C(rng.randrange(-100,101)),C(rng.randrange(-100,101)))
  u,s=eig(n);U=sm(pw(la,-t),u);S=sm(neg(pw(la,-t)),s)
  Us=sm(inv(sub(one,q)),U);Ss=sm(inv(sub(one,q)),S)
  a=sm(C(-1),s);am=va(sm(inv(sub(pw(la,2*t),one)),u),sm(inv(sub(q,one)),s))
  def shift(v,j):
   p,r=eig(v);return va(sm(pw(la,j),p),sm(pw(la,-j),r))
  cut=va(Us,Ss)
  if shift(am,t)!=cut or va(shift(am,-t),shift(n,-t))!=cut:raise RuntimeError('cut')
  if shift(vs(Ss,(C(),C())),2*t)!=vs(Ss,S):raise RuntimeError('stable transport')
  if shift(vs(Us,U),2*t)!=Us:raise RuntimeError('unstable transport')
  diff=div(wedge(vs(am,a),n),two)
  if diff!=neg(wedge(U,Ss)):raise RuntimeError('area sign')
  checks+=1
print(json.dumps({'exact_quadratic_field_cut_path_and_bare_phase':checks},sort_keys=True))
