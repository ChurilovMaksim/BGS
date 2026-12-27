if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from random import Random
from itertools import combinations
# exact exponents and entropy margin
assert F(2,100)+F(4,10)-F(1,2)==-F(8,100)
assert F(1,100)-F(1,40)==-F(15,1000)
assert 2*F(1,100)-1==-F(98,100)
assert F(1,8)+F(1,4)<1
assert F(99,100)+F(4,10)-1-F(2,10)==F(19,100)
assert F(6,10)+F(48,100)-1==F(8,100)
print('900/905/906 exact six exponent margins')
# Forest regular dihedral graph component edge connectivity direct enumerate cuts
n=0
for m in range(2,8):
 for r in range(2,m+1):
  for S in combinations(range(m),r):
   adj=[set() for _ in range(2*m)]
   for x in range(m):
    for s in S:
     y=m+(x+s)%m;adj[x].add(y);adj[y].add(x)
   seen=set()
   for t in range(2*m):
    if t in seen:continue
    C={t};stack=[t]
    while stack:
     for v in adj[stack.pop()]-C:C.add(v);stack.append(v)
    seen|=C;L=sorted(C);n+=1
    for z in range(1,1<<(len(L)-1)):
     U={v for i,v in enumerate(L) if z>>i&1}
     assert sum(len(adj[u]-U) for u in U)>=r
print('901 exact component min-cut cases',n)
rng=Random(900906);n=0
for m,l,r in [(1000,200,850),(1001,200,900),(701,200,600),(1200,300,850),(999,160,990),(300,120,250)]:
 for _ in range(50):
  S=set(rng.sample(range(m),r))
  def deg(S):
   d=[0]*m
   for s in S:
    for x in range(l):d[(s+x)%m]+=1
   return d
  d=deg(S);k=(r*l)//(16*m)
  assert k>=1
  assert all(sum(d[(s+x)%m]>=k for s in S)>=r/2 for x in range(l))
  # retain dense origin bins
  w=l//4;B=(m+w-1)//w;K=r//(4*B)
  if K<4:continue
  bins=[set(range(i,min(i+w,m)))&S for i in range(0,m,w)]
  Sr=set().union(*(b for b in bins if len(b)>=K));dr=deg(Sr);k=K//4
  u=sum(z>0 for z in dr);uh=sum(z>=k for z in dr)
  assert 4*len(Sr)>=3*r;assert u<=12*uh
  assert all(2*sum(dr[(s+x)%m]>=k for s in Sr)>=len(Sr) for x in range(l))
  n+=1
print('906 deterministic dense-bin configurations',n)
