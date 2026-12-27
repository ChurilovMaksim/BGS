"""Exact finite Hall matching, periodic rational separation and weight arithmetic.
No empirical native high-sector norm gap is claimed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product,combinations
import random
rng=random.Random(44)
# Exact rational orthogonal test matrices.
hall=0
for n in range(2,10):
 for rep in range(5):
  U=[[Q(i==j) for j in range(n)]for i in range(n)]
  for t in range(3*n):
   a,b=rng.sample(range(n),2);m=rng.randint(1,5);c=Q(1-m*m,1+m*m);s=Q(2*m,1+m*m)
   A=U[a][:];B=U[b][:]
   U[a]=[c*x+s*y for x,y in zip(A,B)]
   U[b]=[-s*x+c*y for x,y in zip(A,B)]
  assert all(sum(U[a][i]*U[a][j] for a in range(n))==int(i==j) for i in range(n)for j in range(n))
  neighbors=[{a for a in range(n)if abs(U[a][j])>=Q(1,2*n)}for j in range(n)]
  for k in range(1,n+1):
   for C in combinations(range(n),k):
    assert len(set.union(*(neighbors[j]for j in C)))>=k
    hall+=1
# Exact selected rational periodic points and denominator/coordinate separation.
def MM(A,B):return [[sum(A[i][k]*B[k][j]for k in range(2))for j in range(2)]for i in range(2)]
L=[[3,-4],[-2,3]];P=[[1,0],[0,1]];pts={}
for p in range(1,11):
 P=MM(P,L);a,b=P[0][0]-1,P[0][1];c,d=P[1][0],P[1][1]-1
 det=a*d-b*c;D=abs(det)
 assert D==P[0][0]+P[1][1]-2
 for u,v in product(range(-4,5),repeat=2):
  y=(Q(d*u-b*v,det)%1,Q(a*v-c*u,det)%1)
  assert all((sum(z*w for z,w in zip(row,y))-cy).denominator==1 for row,cy in zip(P,y))
  assert all(D%x.denominator==0 for x in y)
  if y!=(0,0):
   assert max(min(z,1-z)for z in y)>=Q(1,D)
  pts.setdefault(y,D)
# All pairwise selected distinct rational points obey denominator product spacing.
num=0
for i,(y,D) in enumerate(pts.items()):
 for z,E in list(pts.items())[:i]:
  dist=max(min(abs(a-b),1-abs(a-b))for a,b in zip(y,z))
  assert dist>=Q(1,D*E);num+=1
print('PASS exact Hall subset records',hall,'periodic denominator pair records',num)
