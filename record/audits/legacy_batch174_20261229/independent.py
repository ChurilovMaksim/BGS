"""Finite arithmetic review of reversible threshold and parabolic support incidence."""
from itertools import product
from math import comb,isqrt
from fractions import Fraction as F
from collections import Counter
import random
def need(b):
 if not b: raise ValueError('independent test failure')
cnt=Counter()
for B in range(1,40):
 for k in range(1,B+1):
  for f in range(B+1):
   s=sum((-1)**(j-k)*comb(j-1,k-1)*comb(f,j) for j in range(k,f+1))
   need(s==(f>=k))
   cnt['threshold']+=1
rng=random.Random(20201229)
for M in range(2,12):
 for d in range(1,15):
  for _ in range(24):
   x=[rng.randrange(M) for i in range(d)]; y=[rng.randrange(M) for i in range(d)]
   diff=Counter(); recx=Counter(); recy=Counter()
   for a,b in zip(x,y):
    p=list(range(M));rng.shuffle(p)
    diff[p[a]]+=1; diff[p[b]]-=1
    recx[p[a]]+=1; recy[p[b]]+=1
   need((all(v%(2*d+1)==0 for v in diff.values()))==(recx==recy))
   cnt['register']+=1
for _ in range(2000):
 A=[[rng.randrange(-4,5) for _ in range(3)] for _ in range(3)]
 B=[[rng.randrange(-4,5) for _ in range(3)] for _ in range(3)]
 # evaluate each diagonal element of Swap(A⊗B) independently
 folded=sum(A[j][i]*B[i][j] for i,j in product(range(3),repeat=2))
 direct=sum(sum(A[i][k]*B[k][i] for k in range(3)) for i in range(3))
 need(folded==direct);cnt['swap']+=1
# discriminant identity exact before reducing arbitrary odd prime powers
for q in (41,41**2,41**3,3**4,5**4,7**3):
 for _ in range(2500):
  while True:
   ab,kap=rng.randrange(1,q),rng.randrange(1,q)
   if __import__('math').gcd(ab*kap,q)==1:break
  x,y,j=(rng.randrange(-q,q) for k in range(3))
  dl=y-x;lp=j-y
  discr=(ab-kap*dl)**2-4*ab*kap*lp
  beta=ab*pow(4*kap,-1,q)%q
  lam=kap*pow(4*ab,-1,q)%q
  rhs=(beta+(x+y)*pow(2,-1,q)+lam*dl*dl)%q
  need((discr%q==0)==(j%q==rhs))
  cnt['parabola']+=1
# root-class contraction modulo sqrt-like period for all small composite denominators.
def factor(n):
 out=[];p=2
 while p*p<=n:
  a=0
  while n%p==0:n//=p;a+=1
  if a:out.append((p,a))
  p+=1
 if n>1:out.append((n,1))
 return out
for b in range(1,321):
 fac=factor(b); B=__import__('math').prod(p**((a+1)//2) for p,a in fac)
 need(B*B>=b and b%B==0)
 classes={}
 for d in range(b):classes.setdefault(d*d%b,set()).add(d%B)
 for roots in classes.values():
  need(len(roots)<=4**len(fac));cnt['root_classes']+=1
for k in range(7,101):
 a=F(3*k+16,9*k+14)
 need(4*a-2+(k-6)*F(9,34)*(2*a-F(2,3))==0)
 need(a>F(1,3) and a<F(1,2))
 cnt['powers']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
