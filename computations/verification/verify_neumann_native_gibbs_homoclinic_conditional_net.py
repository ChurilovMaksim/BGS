#!/usr/bin/env python3
"""Exact adjugate projector coefficient and reduced Dirichlet arithmetic,
finite numerical net radius and elementary finite cover-count diagnostics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import math, itertools, random
import numpy as np
R=random.Random(18192)
checks=[0,0,0,0];ratio=0.
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,b):return [sum(x*y for x,y in zip(row,b)) for row in A]
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return [[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
I=[[1,0],[0,1]]
for L in [[[3,-4],[-2,3]],[[3,4],[2,3]],[[3,2],[4,3]]]+[[[t,-1],[1,0]] for t in range(3,30)]:
 tr=L[0][0]+L[1][1];D=tr*tr-4;C=[[tr*I[i][j]-2*L[i][j] for j in range(2)] for i in range(2)]
 assert det(L)==1 and det(C)==-D and mul(C,C)==[[D,0],[0,D]]
 for _ in range(80):
  u=[R.randrange(-1000,1001),R.randrange(-1000,1001)];m=[2*x for x in mv(adj(C),u)]
  # Pi_s m = m/2 + (C m)/(2D)*sqrt(D)
  assert all(x%2==0 for x in m)
  assert [F(x,2*D) for x in mv(C,m)]==[-x for x in u]
  checks[0]+=1
for tr in range(3,31):
 D=tr*tr-4;a=math.sqrt(D);ceil=math.isqrt(D)+1;assert math.isqrt(D)**2!=D
 for M in (2,3,5,7,10,16,31,64,127,256,511,1024,2048):
  pair=None
  for q in range(1,M+1):
   p0=math.isqrt(D*q*q)
   for p in (p0,p0+1):
    if (p*M-1)**2<=D*(q*M)**2<=(p*M+1)**2:
     pair=(p,q);break
   if pair:break
  assert pair is not None
  p,q=pair;g=math.gcd(p,q);p//=g;q//=g
  assert math.gcd(p,q)==1 and (p*M-1)**2<=D*(q*M)**2<=(p*M+1)**2
  assert abs(D*q*q-p*p)>=1 and (2*ceil+1)*q>=M
  checks[1]+=1
  vals=np.sort((a*np.arange(M))%1);gaps=np.diff(np.r_[vals,vals[0]+1]);radius=gaps.max()/2
  assert radius<=1/M+1/(2*q)+1e-8
  ratio=max(ratio,radius*M);checks[2]+=1
# Finite covering-mass algebra: for any positive normalized mass and a
# collection of translated subsets covering a discrete torus, RN comparability
# implies 1<=sum measures<=#translations*K*mass(original).
for p in (7,11,19,31):
 pts=list(itertools.product(range(p),repeat=2));idx={a:i for i,a in enumerate(pts)};weights=[F(R.randrange(1,20)) for _ in pts];s=sum(weights);weights=[w/s for w in weights];K=max(weights)/min(weights)
 for r in (1,2,3):
  center=(p-1,1);A={( (center[0]+i)%p,(center[1]+j)%p) for i in range(-r,r+1) for j in range(-r,r+1)}
  step=2*r+1;T=list(itertools.product(range(0,p,step),repeat=2));cover=set();mass=sum(weights[idx[a]] for a in A);total=F(0)
  for z in T:
   B={((a[0]+z[0])%p,(a[1]+z[1])%p) for a in A};cover|=B;bm=sum(weights[idx[a]] for a in B);assert bm<=K*mass;total+=bm
  assert cover==set(pts) and F(1)<=total<=len(T)*K*mass;checks[3]+=1
print('PASS exact adjugate projection, exact reduced Dirichlet, numeric rotation net, finite covering mass:',checks,'max M*net radius',ratio)
