from fractions import Fraction as Q
from itertools import product
import random,json
rng=random.Random(408271)
checks=0
for M in range(1,8):
 for _ in range(40):
  x=[Q(rng.randrange(11),10) for i in range(M)]; y=[Q(rng.randrange(11),10) for i in range(M)]
  exact=Q(1)
  for a,b in zip(x,y): exact*=1-(1-a)*(1-b)
  expanded=Q(0)
  for p in product(range(3),repeat=M):
   v=Q(1)
   for i,z in enumerate(p): v*=x[i] if z==0 else y[i] if z==1 else -x[i]*y[i]
   expanded+=v
  if expanded!=exact: raise RuntimeError('Boolean expansion')
  checks+=1
# Exact rational witness separation and positivity/patch algebra on circle grids.
geom=0
for _ in range(2000):
 r=Q(1,40); m=tuple(Q(rng.randrange(400),400) for i in range(6)); n=tuple(Q(rng.randrange(400),400) for i in range(6))
 dist=lambda x,y:min(abs(x-y),1-abs(x-y))
 if min(dist(a,b) for a in m for b in n)<=r:
  a,b=min(product(m,n),key=lambda p:dist(*p)); c=min((Q(i,160) for i in range(160)),key=lambda i:dist(a,i))
  if not (dist(c,a)<r/4 and dist(c,b)<=Q(5,4)*r<2*r):raise RuntimeError('plateau buffer')
  geom+=1
# Test patch bound on independent exact fractions, and near-unit product inequalities.
for _ in range(500):
 M=20; eps=Q(1,100000); m=15
 B=[Q(1)-Q(rng.randrange(m+1))*eps for j in range(M)]; C=[Q(rng.randrange(100),100) for j in range(M)]
 D=Q(1)
 for a,b in zip(B,C):D*=1-(1-a)*(1-b)
 if not 0<=1-D<=M*m*eps:raise RuntimeError('far patch')
print(json.dumps({'status':'PASS Boolean/plateau/patch algebra only','exact_products':checks,'near_witnesses':geom,'far_patches':500},sort_keys=True))
