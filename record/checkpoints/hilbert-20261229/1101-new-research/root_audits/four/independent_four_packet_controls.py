from fractions import Fraction as Q
from itertools import product
import json, random
if not __debug__: raise RuntimeError('optimized Python prohibited')
checks=0
for k in (3,4):
 g=[[Q(1) if i==j else -Q(1,k-1) for j in range(k)] for i in range(k)]
 for y in product((-1,1), repeat=k):
  a=Q(sum(y),2);c=Q(k-1,2)
  b2=c*c*sum(y[i]*y[j]*g[i][j] for i in range(k) for j in range(k))
  assert (4-abs(a))**2>=b2
  for i in range(k):assert Q(2,k)*(a+c*sum(y[j]*g[i][j] for j in range(k)))==y[i];checks+=1
assert Q(16)*Q(47,15)*Q(1,64)==Q(47,60)
assert Q(8)*Q(47,15)*Q(1,64)==Q(47,120)
profiles=0
for counts in product(range(7),repeat=4):
 m=sorted(counts,reverse=True)
 if not m[0]:continue
 assert sum(min(2,sum(t>i for t in m)) for i in range(m[0]))==m[0]+m[1];profiles+=1
for n in range(1,49):
 eps=Q(26,25)*Q(41**n,10**80)
 assert eps<Q(3,1000) and 2*Q(101,100)*eps<Q(1,128)
 assert Q(7,6)-2*eps>1
 assert 32*n+1<=41**n
# threshold arc counts with unchanged background and arbitrary narrow interior positions, both labels moving inside.
rng=random.Random(2220);arc=0
for _ in range(1000):
 m1,m2=rng.randrange(1,51),rng.randrange(1,51); R=Q(1,128);a=R/3
 x=[a*Q(rng.randrange(-100,101),100) for _ in range(m1)]
 y=[1+a*Q(rng.randrange(-100,101),100) for _ in range(m2)]
 b=[Q(rng.randrange(-2000,3000),1000) for _ in range(100)]
 inside=lambda z:sum(R/2<=v<1-R/2 for v in z)
 assert inside([v+R for v in x]+[v-R for v in y]+b)-inside(x+y+b)==m1+m2;arc+=1
print(json.dumps({'frame_coordinate_checks':checks,'layer_profiles':profiles,'literal_levels':48,'arc_sweep_fixtures':arc,'status':'PASS'}))
