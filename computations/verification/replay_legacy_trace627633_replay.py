if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import gcd,comb,isqrt
import random
from itertools import product
from collections import Counter
import sympy as sp
# exact lattice cluster means and pressure identities
for q in (Q(1,4),Q(1,6),Q(2,5),Q(8,9)):
 for a in range(1,40):
  # scaled k-tail geometric law; telescoping at finite endpoint plus residual
  p=lambda n:(1-q)**2*q**(n-1)
  assert sum(p(n) for n in range(a,101))+(1-q)*q**100==(1-q)*q**(a-1)
# finite conditional support reconstruction: synthetic metric instance only deterministic rule
r=random.Random(627633); rec=0
for m in range(2,8):
 for _ in range(50):
  source=[r.randrange(20) for i in range(m)];target=[r.randrange(20) for i in range(m)];D=2
  E=[[int(abs(x-y)<=D) for y in target] for x in source]
  for row,x in zip(E,source):
   if any(row):
    for z in range(20):
     if [int(abs(z-y)<=D) for y in target]==row:assert abs(x-z)<=2*D;rec+=1
# symbolic pressure exponent, combinatorial scales
alpha,P,p,t,chi=sp.symbols('alpha P p t chi',positive=True)
G=p/P+alpha*(2*t-p/P);alpha0=chi/(chi+2*P);d=1-G
assert sp.simplify((d-2*alpha/chi*(P-p-(t-sp.Rational(1,2))*chi)).subs(alpha,alpha0))==0
k=sp.symbols('k',positive=True);a=1/(4+2*k);eta=1/(2-4*a);assert sp.simplify(eta-1/(1+2*k*a))==0
# integer Pell recurrence and exact scalar-return dimensions; L5 and small/large slab tests
hp,vp=1,0;rows=[]
for R in range(1,201):
 hp,vp=hp+2*vp,hp+vp;aa=hp*hp+2*vp*vp;bb=2*hp*vp
 assert aa*aa-2*bb*bb==1
 n=gcd(aa-1,bb)
 while n%2==0:n//=2
 if R in (105,107,108) or 109<=R<=200:
  assert n==(hp if R%2 else vp//(vp&-vp)); rows.append((R,n))
assert dict(rows)[105]==7769927470067109254612252866121474934193 and dict(rows)[108]==19327204043555040941574116445308350591185
p=lambda u: (1-Q(9998,10000)/Q(31,10))/(1-u*u/Q(31,10))**2
assert p(Q(16,100))<Q(69,100);assert p(Q(19,100))<Q(695,1000)
assert Q(69,100)**2+Q(31,100)**2+Q(3,1400)/Q(3,10)<Q(5799,10000)
assert Q(695,1000)**2+Q(305,1000)**2+Q(3,10**6)/Q(2,100)<Q(5799,10000)
for R,N in rows:
 if R in (105,108):continue
 t=Q(N,10**80);v=Q(1650797,4000000*R);c2=(N*t)**2*v;e2=(Q(53,100)*R*t)**2/v
 assert R*t<Q(15,1000) and e2<Q(18,100)**2 and (R*t)**2*v<Q(75,100000)**2
 if R in (107,109,110,112):assert e2<Q(1,10**10)**2 and c2>(1 if R==107 else 256)
 else:assert c2>1400**2 and (e2<Q(1,100)**2 or c2>10**12)
 assert Q(5,2)*Q(6,5)**2/R+Q(6,5)*Q(2,5)+3*Q(6,5)*Q(2,5)**2*R*t<Q(53,100)
# exact Fejer/Gram scalar cancellation and avoidance union thresholds on illustrative rational distribution
for q in range(3,50):
 # select two positive K values with equal probability and expectation q
 Ks=[Q(q)-Q(1,2),Q(q)+Q(1,2)]; assert sum(1/x for x in Ks)/2==Q(1,q)+sum((x-q)**2/(q*q*x) for x in Ks)/2
 assert 2*Q(999,1000)/3-Q(122,10)/36>0
print('PASS 93 finite Floquet scalar corridor and Pell dimensions; exact pressure/scale identities, geometric extremes, Gram cancellation; reconstruction checks',rec)
