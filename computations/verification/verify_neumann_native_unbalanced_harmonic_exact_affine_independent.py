#!/usr/bin/env python3
"""Independent exact rational-character finite affine mixed-tensor test.
Synthetic monomial matrices, not native long-time dynamics or a CLT proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
from collections import Counter
T=((3,2),(4,3));R=((3,4),(2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))for j in range(2))for i in range(2))
def powm(A,m):
 B=((1,0),(0,1))
 for _ in range(m):B=mul(B,A)
 return B
def subI(A):return ((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def mv(A,v):return tuple(sum(A[i][k]*v[k] for k in range(2))for i in range(2))
def dot(v,w):return sum(a*b for a,b in zip(v,w))
N=3
V=((1,2),(-2,1),(3,-1))
total=0; survives=0;zeros=0;scalar_sensitive=0
for m in (1,2):
 A=subI(powm(R,m));d=det(A);D=abs(d);B=subI(powm(T,m))
 for h in ((0,0),(1,0),(2,1),(1,2)):
  H=tuple(Q(v,N) for v in h)
  S={tuple((Q(z,d))%1 for z in mv(adj(A),(H[0]+a,H[1]+b))) for a,b in product(range(D),repeat=2)}
  assert len(S)==D
  phase=Q(1,11)+Q(h[0],13)
  one=[]
  for j in range(N):
   l=[0,0]; theta=phase+Q(h[0]*j,N)
   k=(j+h[1])%N
   for t in reversed(range(m)):
    l0=mv(powm(T,t),V[k]);l=[l[i]+l0[i] for i in range(2)]
    theta+=Q(1,7)+Q(k,5);k=(k+1)%N
   one.append((tuple(l),theta,k))
  for p,q in ((1,0),(0,1),(2,0),(0,2),(2,1),(1,2),(3,1),(1,3),(2,2)):
   for js in product(range(N),repeat=p+q):
    l=[0,0];theta=Q(0)
    for t,j in enumerate(js):
     sign=1 if t<p else -1
     l0,theta0,_=one[j];l=[l[i]+sign*l0[i]for i in range(2)];theta+=sign*theta0
    z=mv(adj(B),l);counts=Counter((theta+dot(l,x))%1 for x in S)
    if all(t%abs(det(B))==0 for t in z):
     k=tuple(t//det(B)for t in z);expected=(theta+dot(k,H))%1
     assert counts=={expected:D}
     survives+=1
     if p!=q and ((p-q)*phase)%1: scalar_sensitive+=1
    else:
     # A uniform exact rational cyclic coset (nontrivial) sums to zero.
     assert len(counts)>1 and len(set(counts.values()))==1
     q0=next(iter(counts));L=len(counts)
     assert set(counts)=={(q0+Q(i,L))%1 for i in range(L)}
     zeros+=1
    total+=1
print('exact monomial affine mixed entries',total,'survives',survives,'uniform root coset cancellations',zeros,'phase-sensitive surviving unequal entries',scalar_sensitive)
assert total==2568 and survives==384 and zeros==2184 and scalar_sensitive==240
