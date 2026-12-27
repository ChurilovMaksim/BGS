if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations,product,combinations
from math import factorial
# Independent finite symmetric permanent moment with distinct row laws
def per(A):
 n=len(A);return sum(prod0(A[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))
def prod0(xs):
 r=1
 for x in xs:r*=x
 return r
ncase=0
for n in range(1,5):
 laws=[]
 for i in range(n):
  laws.append(tuple(tuple((-1)**((a+1)*(j+1)+i*j*j) for j in range(n)) for a in range(3)))
 covariance=[[[F(sum(r[j]*r[k] for r in law),3) for k in range(n)] for j in range(n)] for law in laws]
 direct=sum(F(per(A)**2,3**n) for A in product(*laws))
 sym=sum(prod0(covariance[i][a[i]][b[i]] for i in range(n)) for a in permutations(range(n)) for b in permutations(range(n)))
 assert direct==sym;ncase+=1
print('924 exact independent nonidentical row second moments',ncase)
# Verify Euler open route last-exit count for every 2-vertex path length<=6.
ncase=0
for n in range(1,7):
 for path in product(range(2),repeat=n+1):
  w,z=path[0],path[-1];edges=list(zip(path,path[1:]));V=set(path)
  d={v:sum(a==v for a,b in edges)+(v==z) for v in V}
  # rooted last exit tree on original augmented graph; root z has no tree edge.
  aug=edges+[(z,w)]
  others=list(V-{z});tau=0
  for pick in product(*(tuple(i for i,(a,b) in enumerate(aug) if a==v) for v in others)):
   parent={v:aug[i][1] for v,i in zip(others,pick)}
   ok=True
   for v in others:
    seen=set()
    while v!=z and v not in seen:seen.add(v);v=parent[v]
    ok &= v==z
   tau+=ok
  count=0
  for p in permutations(range(n)):
   v=w
   for i in p:
    a,b=edges[i]
    if a!=v:break
    v=b
   else:count+=v==z
  assert count==tau*prod0(factorial(d[v]-1) for v in V);ncase+=1
print('926 exact independently enumerated open Euler paths',ncase)
# Relative shifts and integer margin independent
def bracket(a,b):return a[0]*b[1]-a[1]*b[0]
def St(d):return (3*d[0]+2*d[1],4*d[0]+3*d[1])
def Lt(d):return (3*d[0]-2*d[1],-4*d[0]+3*d[1])
ds=[(1,2),(1,1),(2,3)]
assert [-bracket(d,St(d)) for d in ds]==[4,-2,2]
assert [-bracket(d,Lt(d)) for d in ds]==[-4,2,-2]
assert all(abs(bracket(d,e))==1 for d,e in combinations(ds,2))
assert [bracket(ds[2],St(d)) for d in ds[:2]]==[-1,-1]
assert 8**5*625*45000**4*2*256*1100<10**33
ncase=0
for N in range(7,60,2):
 for a in range(-(N-1)//2,(N-1)//2+1):
  if not a:continue
  flows=[0]*N
  for j in range(N):
   for t in range(abs(a)):
    cut=(j+t if a>0 else j-t-1)%N;flows[cut]+=1 if a>0 else -1
  assert all(v==a for v in flows);ncase+=1
print('927 exact current directions and uniform wraps',ncase)
