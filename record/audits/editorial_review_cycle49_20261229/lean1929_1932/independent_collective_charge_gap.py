#!/usr/bin/env python3
"""Exact independent finite rational and Q(i) controls of scoped constituent algebra."""
from fractions import Fraction as F
from itertools import product,permutations
import random,sys
rng=random.Random(19291932);count=0
def ck(ok,name):
 global count
 if not ok:raise ArithmeticError(name)
 count+=1
def r():return F(rng.randrange(-8,9),rng.randrange(1,9))
def z():return (r(),r())
Z=(F(0),F(0));O=(F(1),F(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def scale(a,x):return a[0]*x,a[1]*x
def sq(a):return a[0]**2+a[1]**2
def cs(xs):
 v=Z
 for x in xs:v=add(v,x)
 return v
def inner(v,w):return cs(mul(conj(x),y) for x,y in zip(v,w))
def normsq(v):return sum(map(sq,v))
def energy(c,a,m):return sum(sum(x for k,x in zip(c,a) if k==j)**2 for j in range(m))
def direct(c,a):return sum(a[i]*a[j] for i in range(len(c)) for j in range(len(c)) if c[i]==c[j])
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(a))) for j in range(len(a))]for i in range(len(a))]
def inf(a):return max(sum(abs(x)for x in row)for row in a)
def eye(n):return [[F(int(i==j))for j in range(n)]for i in range(n)]
def powm(a,n):
 s=eye(len(a))
 for _ in range(n):s=mm(s,a)
 return s
def vapply(a,x):return [cs(mul(a[i][j],x[j])for j in range(len(x)))for i in range(len(x))]
def run():
 for _ in range(260):
  n=rng.randrange(1,10);m=rng.randrange(1,7);c=[rng.randrange(m)for _ in range(n)]
  a=[r()for _ in range(n)]
  ck(direct(c,a)==energy(c,a,m),'full charge covariance')
  ck(energy(c,a,m)>=0 and (energy(c,a,m)==0)==all(sum(x for j,x in zip(c,a)if j==k)==0 for k in range(m)),'zero class energies')
  incoming=c.copy();rng.shuffle(incoming)
  ck(all(sum(x==k for x in c)-sum(x==k for x in incoming)==0 for k in range(m)),'zero charge multiplicities')
  n=rng.randrange(2,20);s=rng.randrange(n);f=[(i+s)%n for i in range(n)]
  ck(all(f[(i+1)%n]==(f[i]+1)%n for i in range(n)),'cyclic commutation')
  ck(all(f[i]==(f[0]+i)%n for i in range(n)),'cyclic shifts')
  # Rational real/signed seam columns with exact cap in l2; l1 product via Cauchy/AMGM.
  u=[r()/30 for _ in range(3)];v=[r()/30 for _ in range(3)]
  ck(sum(x*x for x in u)<=1 and sum(x*x for x in v)<=1,'input cap')
  ck(sum(abs(x*y) for x,y in zip(u,v))<=1,'seam column bound')
  ell=F(rng.randrange(2,12));c0=rng.randrange(5);q=c0+rng.randrange(1,5)
  ck(ell**c0/ell**q<=1/ell,'cycle loss')
  # Exact Q(i) Hilbert expectation tests; Frobenius norm squared upper bound.
  def unit():
   t=r();p=F(1)-t*t;q0=2*t;den=1+t*t
   return [(p/den,F(0)),(F(0),q0/den)]
  x,y=unit(),unit();A=[[z(),z()],[z(),z()]]
  Ax,Ay=vapply(A,x),vapply(A,y);delta=[sub(a,b)for a,b in zip(x,y)]
  diff=sub(inner(x,Ax),inner(y,Ay))
  ck(sq(diff)<=4*sum(sq(z0)for row in A for z0 in row)*normsq(delta),'Hilbert expectation with upper operator cap')
  ck(normsq(x)==normsq(y)==1,'unit vectors')
  # Genuine finite operator powers with a submultiplicative matrix infinity norm.
  n=2;T=[[r()/30 for _ in range(n)]for _ in range(n)];cap=inf(mm(T,T))
  ck(inf(T)<=1,'one-step norm')
  ck(cap<=1,'two-step norm')
  for k in range(5):
   ck(inf(powm(T,2*k))<=cap**k,'even gap power')
   ck(inf(powm(T,2*k+1))<=cap**k,'odd gap power')
  # Overlap weights from exact doubly stochastic matrix as convex combination of permutations.
  n=rng.randrange(1,6); a,b=[r()for _ in range(n)],[r()for _ in range(n)]
  perms=[rng.sample(range(n),n)for _ in range(3)];p=[[sum(F(1,3) for perm in perms if perm[i]==j)for j in range(n)]for i in range(n)]
  ck(all(sum(row)==1 for row in p) and all(sum(p[i][j]for i in range(n))==1 for j in range(n)),'overlap weights')
  E=sum(p[i][j]*(a[i]-b[j])**2 for i in range(n)for j in range(n))
  Eabs=sum(p[i][j]*(abs(a[i])-abs(b[j]))**2 for i in range(n)for j in range(n))
  ck(Eabs<=E,'absolute spectral energy loss')
  ck(E==sum(x*x for x in a)+sum(x*x for x in b)-2*sum(p[i][j]*a[i]*b[j] for i in range(n)for j in range(n)),'overlap trace energy')
 for n in range(1,8):
  for k in range(5):
   a=[rng.randrange(n)for _ in range(k)]
   cnt=0;seen=set()
   for x in product(range(n),repeat=k+1):
    if (sum(b*c for b,c in zip(a,x[:-1]))+x[-1])%n==0:
     ck(x[:-1] not in seen,'unique last charge')
     seen.add(x[:-1]);cnt+=1
   ck(cnt==n**k and len(seen)==n**k,'exact affine charge rank')
 for k in range(1,6):
  p=list(permutations(range(k)))
  # distinct labels yield exact delta matrix for permutation-coordinate witness
  labels=tuple(range(k))
  for i in p:
   xi=tuple(labels[j]for j in i)
   for j in p:
    xj=tuple(labels[t]for t in j)
    ck((xi==xj)==(i==j),'distinct permutation witness')
def negcase(name):
 if name=='merged-charge':
  ck(direct([0,0],[F(1),F(-1)])==2,'false separate classes')
 elif name=='repeated-recorder':
  ck(tuple([0,0][i]for i in [0,1])!=tuple([0,0][i]for i in [1,0]),'repeated labels fail permutation witness')
 elif name=='non-unit-pivot':
  ck(sum((2*x)%4==0 for x in range(4))==1,'nonunit last coefficient')
 elif name=='wrong-compression':
  T=[[F(0),F(1)],[F(1),F(0)]];ck(inf(mm(T,T))==0,'unsupported gap')
 else:raise RuntimeError(name)
if __name__=='__main__':
 if len(sys.argv)>1:negcase(sys.argv[1]);raise RuntimeError('negative not rejected')
 run()
 for name in ('merged-charge','repeated-recorder','non-unit-pivot','wrong-compression'):
  try:negcase(name)
  except ArithmeticError:count+=1
  else:raise RuntimeError('negative not rejected '+name)
 print('PASS',count,'exact independent rational/Q(i) finite controls including four negatives; no native asymptotic.')
