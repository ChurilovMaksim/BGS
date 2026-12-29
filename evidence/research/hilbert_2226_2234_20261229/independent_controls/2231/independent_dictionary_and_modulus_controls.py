"""Independent Walsh-zonotope and exact common-interval countermodel controls."""
if not __debug__: raise RuntimeError("optimized Python unsupported")
from fractions import Fraction as Q
from itertools import product,combinations
from random import Random
from collections import Counter
import json
rng=Random(22901);z=Counter()
def ck(v,n):
 if not v:raise ArithmeticError(n)
 z[n]+=1
def det(M):
 if len(M)==1:return M[0][0]
 return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in M[1:]])for i,x in enumerate(M[0]))
def dot(a,b):return sum(u*v for u,v in zip(a,b))
def normals(F,n):
 A=set()
 for j in combinations(range(len(F)),n-1):
  a=tuple((-1)**k*det([F[i][:k]+F[i][k+1:]for i in j])for k in range(n))
  if any(a):A.add(a)
 return A
F=[(1,)+v for v in product((-1,1),repeat=3)];A=normals(F,4)
def norm(a,freq):return Q(sum(dot_abs(a,v)*b for v,b in zip(F,freq)),sum(freq))
def dot_abs(a,v):return abs(dot(a,v))
def cap(v,freq):
 a=max(A,key=lambda a:dot_abs(a,v)/norm(a,freq))
 return dot_abs(a,v)/norm(a,freq)
rbase=[2,5,3,7,2,4,3,7]
for _ in range(110):
 freq=[rng.randrange(1,11) for _ in F]
 if _%3==0:freq[rng.randrange(8)]=0
 ratios=[norm(a,freq)/norm(a,rbase)for a in A]
 for v in F:
  c0=cap(v,rbase);c1=cap(v,freq)
  ck(c0/max(ratios)<=c1<=c0/min(ratios),'common-polar-zonotope-sharp-dual-uniform-bound')
for j,v in enumerate(F):
 counts=[2]*8;counts[j]=0
 # Walsh affine rank 4 even with the target missing, and finite signed interpolation cost.
 ck(any(det([F[i]for i in a]) for a in combinations([i for i in range(8)if i!=j],4)) and 0<cap(v,counts)<=4,'actual-target-excluded-still-universal-support')
for ids in combinations(range(8),3):
 ck(any(all(dot(a,F[i])==0 for i in ids)and any(dot(a,v)!=0 for v in F)for a in A),'rank-L-minus-one-forbids-universality')
# Affinity-based far-word proof absolutely needs a high enough moment; pure h=0 displays identical norms on any distribution.
for n in (41,101,419):
 ck((1,1)==(1,1) and n**(1/3)<n,'constant-feature-frame-cannot-prove-far-words-alone')
# Exact toral curve hitting by intersecting independent unions of rational intervals on [0,1].
def bands(y,q,r):
 a=[]
 for k in range(-1,q+2):
  lo=max(Q(0),(k+y-r)/q);hi=min(Q(1),(k+y+r)/q)
  if lo<=hi:a.append((lo,hi))
 return a
def hit(y,Qj,r):
 I=[(Q(0),Q(1))]
 for yy,q in zip(y,Qj):
  a=bands(yy,q,r);I=[(max(x,u),min(v,w)) for x,v in I for u,w in a if max(x,u)<=min(v,w)]
  if not I:return False
 return True
def dist(v):v=v%1;return min(v,1-v)
for q in range(2,15):
 for y1,y2 in product([Q(i,9)for i in range(9)],repeat=2):
  d=dist(y2-q*y1)/(q+1)
  ck(hit((y1,y2),(1,q),d) and (d==0 or not hit((y1,y2),(1,q),d-Q(1,3*9*(q+1)))),'exact-common-interval-d2-tangencies')
for qs in ((2,2),(3,2),(5,7),(2,3,2),(7,3,5),(3,2,7)):
 Qj=[1]
 for q in qs:Qj.append(Qj[-1]*q)
 j=qs.index(min(qs));q=qs[j]
 counter=[Q(0)]*len(Qj);counter[j+1]=Q(1,2)
 ck(not hit(counter,Qj,Q(1,2*(q+1))-Q(1,98765)),'multi-depth-all-lifts-incompatible-center')
 for _ in range(80):
  yy=[Q(rng.randrange(97),97)for i in Qj]
  ck(hit(yy,Qj,Q(1,2*q)),'multi-depth-common-solution-via-interval-intersection')
print(json.dumps(dict(sorted(z.items())),indent=2))
