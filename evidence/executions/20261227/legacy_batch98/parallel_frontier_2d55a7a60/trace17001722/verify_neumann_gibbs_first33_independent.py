#!/usr/bin/env python3
"""Independent exact arithmetic replay of the finite-panel Gibbs residual margins.
The actual n30..33 transport premise is inherited from the pinned source theorems;
this script does not purport to recompute their huge matrices or a high-frequency K."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import defaultdict
from math import isqrt, factorial
from itertools import product
p=41
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def plus(*fs):
 c=defaultdict(lambda:(F(0),F(0)))
 for f in fs:
  for k,v in f.items():c[k]=add(c[k],v)
 return {k:v for k,v in c.items() if v!=(0,0)}
def scale(f,c):return {k:mul(v,c) for k,v in f.items()}
def con(f,g):
 c=defaultdict(lambda:(F(0),F(0)))
 for k,a in f.items():
  for l,b in g.items():
   r=(k[0]+l[0],k[1]+l[1]);c[r]=add(c[r],mul(a,b))
 return {k:v for k,v in c.items() if v!=(0,0)}
def cos(k,l=0):return {(k,l):(F(1,2),F(0)),(-k,-l):(F(1,2),F(0))}
def sin(k,l=0):return {(k,l):(F(0),F(-1,2)),(-k,-l):(F(0),F(1,2))}
def upper_sqrt(x,den=10**14):
 q=x*den**2
 return F(isqrt(q.numerator//q.denominator)+1,den)
def fourier():
 one={(0,0):(F(1),F(0))}
 r=con(plus(one,scale(cos(7),(-1,0))),plus(one,cos(1)))
 rhalf={k:scale({k:v},((-1 if k[0] % 2 else 1),0))[k] for k,v in r.items()}
 h=plus(scale(cos(0,1),(F(-3,5),0)),scale(sin(0,1),(F(4,5),0)))
 g=plus(cos(7),scale(r,(F(1,10),0)),
        scale(con(r,sin(1)),(F(1,100),0)),
        scale(con(rhalf,h),(F(1,100),0)),scale(one,(F(-1,10),0)))
 assert (0,0) not in g
 assert all(abs(k)<=9 and abs(l)<=1 and (k%p or l%p) for k,l in g)
 mass=sum(upper_sqrt(a*a+b*b) for a,b in g.values())
 assert mass<F(1151,1000)
 return len(g),float(mass)
def hensel_and_barriers():
 root=17;N=41; good5=0
 E=lambda x:sum(x**i/F(factorial(i)) for i in range(24))
 assert E(F(15,4))>41 and E(F(2))>5
 assert E(F(10))>98
 eps=F(1,1600);gamma=F(9,10);a0=F(1151,1000);a2=F(1325,1000)
 assert a0*a0<a2
 W=F(1,3)*(1/eps+2*(1+F(116))/(1-eps))
 assert F(2)+30*F(15,4)<116 and W<612
 betaCeil=F(3,10**5)
 for j in range(1,34):
  if j>1:
   oldN=N;N*=41
   root=next(root+k*oldN for k in range(41) if ((root+k*oldN)**2-2)%N==0)
  assert root**2%N==2
  T=5*N//41
  for sgn in [-1,1]:
   lam=(3+sgn*2*root)%N
   assert pow(lam,T,N)==1
   assert pow(lam,T//5,N)!=1
   if j>1:assert pow(lam,T//41,N)!=1
  assert sum(8*(T//41**r) for r in range(j))+1==N
  good5+=1
  if j<=31:
   s=F(N,10**80)
   b=s*s*N*a2*612**2/(4*gamma**2)
   rem=(a0*s)**3*T/(3*eps)
   assert b<F(15,10**6) and 2*b<betaCeil and rem<F(1,1000)
   if j<=29:assert b<F(32,10**16)
 assert 5*betaCeil/4<F(1,128)
 assert eps*F(41,5)<F(1,100)
 return good5,float(b) # last b is n31
def circle_exit():
 def ins(s,x,N,length):
  t=(x-s+N/2)%N-N/2
  return abs(t)<=length/2
 tested=0;tight=0;worst=F(0)
 for N,length in [(F(41),F(40)),(F(41),F(1999,50)),(F(82),F(40)),(F(121),F(40))]:
  for x in [F(0),F(1,13),N/3,N-F(3,17)]:
   for y0 in [F(0),F(1,7),F(7,11),N/2,N-F(11,13),N/9, -N*F(9,11)]:
    y=(x+y0)%N
    bounds=sorted({F(0),N,*[(u+z*length/2)%N for u in [x,y] for z in [-1,1]]})
    exact=F(0)
    for r,s in zip(bounds,bounds[1:]):
     t=(r+s)/2
     if ins(t,x,N,length) and not ins(t,y,N,length):exact+=s-r
    q=(y-x)%N;d=min(q,N-q)
    assert exact<=d
    tight+=exact==d;tested+=1
    if d:worst=max(worst,exact/d)
 return tested,tight,float(worst)
def residual():
 D=F(41,5);q=F(903,1000)
 assert F(1999,50)>F(39,8)*D
 assert F(5)-F(40)/D==F(5,41)<F(1,8)
 W=[D*F(1345,10**12),D*F(353,10**9),D*F(965,10**7),F(233,1000)+F(1614,10**5)]
 assert all(w<F(1,4) for w in W)
 for m in [4,5]:
  for B in range(m+1):
   assert q**(8*(m-B))<=q**(8*m)+F(B,m)*(1-q**(8*m))
  for M in range(81):
   assert q**max(8*m-M,0)<=q**(8*m)+F(M,8*m)
 P=F(898,1000)-q**32/8-7*q**40/8-F(1,128)
 assert P>F(8706,10000)
 return [float(w) for w in W],float(P)
if __name__=="__main__":
 print("actual finite Fourier support count and directed mass upper",fourier())
 print("all split levels, n31 one-sided barrier bound",hensel_and_barriers())
 print("exact circular exit cases, equality cases, sharp maximum ratio",circle_exit())
 print("all four unfolded transport caps, exact final residual lower",residual())

