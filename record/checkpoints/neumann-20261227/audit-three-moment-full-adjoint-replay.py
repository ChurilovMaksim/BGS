#!/usr/bin/env python3
"""Independent exact affine tetrahedron selection and mixed tensor contraction guards."""
from fractions import Fraction as Q
from itertools import product
import random
H=((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
def inv(A):
 n=len(A);B=[list(row)+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  p=next(j for j in range(i,n) if B[j][i]);B[i],B[p]=B[p],B[i]
  d=B[i][i];B[i]=[x/d for x in B[i]]
  for j in range(n):
   if j!=i:
    d=B[j][i];B[j]=[x-d*y for x,y in zip(B[j],B[i])]
 return [r[n:] for r in B]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def check():
 rng=random.Random(2431);cases=0;slots=0
 for _ in range(50):
  g=[Q(rng.randrange(1,21),20) for _ in range(3)];kap=min(g);M=Q(3);ep=Q(1,10**5)
  f=[]
  for h in H:
   # small deliberately non-equivariant perturbations, bounded by ep*M
   f.append([s*x+Q(rng.randrange(-3,4),10**7) for s,x in zip(h,g)])
  U=[[Q(s,4)/x for s,x in zip(h,g)] for h in H]
  J=[[Q(1,4)+dot(u,ff) for ff in f] for u in U]
  assert all(sum(abs(x-Q(i==j)) for j,x in enumerate(row))<Q(1,2) for i,row in enumerate(J))
  A=inv(J)
  c=[sum(row)/4 for row in A]
  u=[[sum(A[i][k]*U[k][j] for k in range(4)) for j in range(3)] for i in range(4)]
  assert all(sum(map(abs,row))<=2 for row in A)
  assert all(abs(z)<=Q(1,2) for z in c)
  assert all(dot(row,row)<=1/(kap*kap) for row in u)
  for i,j in product(range(4),repeat=2):assert c[i]+dot(u[i],f[j])==Q(i==j);slots+=1
  # Encode affine features in a synthetic operator vector and check tensor contraction.
  T=[ff+[Q(rng.randrange(-4,5),10)] for ff in f]
  linear=[sum(row[i] for row in T)/4 for i in range(4)]
  quad=[[sum(row[i]*row[j] for row in T)/4 for j in range(4)] for i in range(4)]
  for i in range(4):
   out=[c[i]*linear[j]+sum(u[i][l]*quad[l][j] for l in range(3)) for j in range(4)]
   assert out==[r/4 for r in T[i]];cases+=1
 return 50,slots,cases
if __name__=='__main__':print('exact perturbed tetrahedra, selector slots, mixed contraction checks:',check())
