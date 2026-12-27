#!/usr/bin/env python3
"""Independent exact finite no-wrap, monitor loss and conditional covariance tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random,math
rng=random.Random(1819)
L=((3,-4),(-2,3)); Li=((3,4),(2,3))
def mulv(A,v):return tuple(sum(a*b for a,b in zip(row,v))for row in A)
def mm(A,B):return tuple(tuple(sum(a*b for a,b in zip(row,col))for col in zip(*B))for row in A)
def center(x,q):return (x+q//2)%q-q//2
def centered(v,q):return tuple(center(x,q)for x in v)
nowrap=0
for q in (61,101,181,401):
 R=(q-1)//9
 for x in product(range(-R,R+1),repeat=2):
  for h in range(1,5):
   seq={0:x}
   for s in (-1,1):
    A=Li if s<0 else L
    for j in range(1,h+1):seq[s*j]=centered(mulv(A,seq[s*(j-1)]),q)
   if any(max(map(abs,y))>R for y in seq.values()):continue
   for j in range(-h,h):assert mulv(L,seq[j])==seq[j+1]
   # Direct numerical diagnostic of exact lift two-ended hyperbolic shrink.
   lam=3+2*math.sqrt(2);u=abs(x[0]-math.sqrt(2)*x[1]);s=abs(x[0]+math.sqrt(2)*x[1])
   assert max(u,s)<=(1+math.sqrt(2))*R*lam**(-h)+1e-10
   nowrap+=1

def eye(n):return tuple(tuple(F(int(i==j))for j in range(n))for i in range(n))
def rotate(i,j,a,b):
 M=[list(r)for r in eye(3)]; M[i][i]=M[j][j]=a;M[i][j]=-b;M[j][i]=b;return tuple(tuple(r)for r in M)
def n2(v):return sum(x*x for x in v)
def pr(v):return v[:2]+(F(0),)
qchecks=0
for a,b in ((F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1))):
 for U in (mm(rotate(0,2,a,b),rotate(1,2,b,a)),mm(rotate(0,1,a,b),rotate(1,2,b,a))):
  for x in ((F(1),F(0),F(0)),(F(0),F(1),F(0)),(F(3,5),F(4,5),F(0))):
   free=mon=x;loss=F(0)
   for t in range(1,25):
    free=mulv(U,free);raw=mulv(U,mon);loss+=raw[2]**2;mon=pr(raw)
    assert n2(mon)==1-loss
    assert n2(tuple(x-y for x,y in zip(free,mon)))<=t*loss
    assert free[2]**2<=t*loss
    qchecks+=1
# Exact rational tight frame on each qubit. Conditional event retains a
# positive subset of the fourfold product; unconditional covariance = I/16.
V=((F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-4,5),F(3,5)))
def proj(v):return tuple(tuple(a*b for b in v)for a in v)
def kron(A,B):return tuple(tuple(A[i][j]*B[k][l]for j in range(len(A))for l in range(len(B)))for i in range(len(A))for k in range(len(B)))
def plus(A,B):return tuple(tuple(a+b for a,b in zip(u,v))for u,v in zip(A,B))
def scale(A,a):return tuple(tuple(a*v for v in u)for u in A)
Ps=[proj(v)for v in V];pts=[(i,kron(kron(Ps[i[0]],Ps[i[1]]),kron(Ps[i[2]],Ps[i[3]])))for i in product(range(4),repeat=4)]
for rep in range(7):
 good=scale(eye(16),0);bad=good;cnt=0
 for i,M in pts:
  if (sum(i)+i[0]*i[3]+rep)%5<=(rep%4):good=plus(good,scale(M,F(1,256)));cnt+=1
  else:bad=plus(bad,scale(M,F(1,256)))
 assert plus(good,bad)==scale(eye(16),F(1,16))
 p=F(cnt,256);assert p>0
 cov=scale(good,1/p);assert sum(cov[i][i]for i in range(16))==1
 assert plus(cov,scale(bad,1/p))==scale(eye(16),1/(16*p))
print('PASS',nowrap,'exact bilateral no-wrap survivor trajectories;',qchecks,'exact monitor telescopes; 7 exact positive probabilistic trim covariances')
