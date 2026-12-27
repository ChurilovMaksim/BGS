"""Exact rational weighted collision identity and native periodic cyclic innovations.
No physical matrix locking is simulated."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import comb
from collections import deque,Counter
# Exact rational p and all equal remaining marks, Delta=s² equality.
for d in range(2,101):
 for j in range(1,61):
  p=Q(j,60)
  f=(p*p+(1-p)**2/(d-1))/p
  assert f==(d*p+1/p-2)/(d-1)
  assert (f*(d-1)+2)**2>=4*d
  assert max(Q(13)/p,Q(81)*p)**2>=13*81
for s in range(2,101):
 p=Q(1,s);d=s*s
 f=(p*p+(1-p)**2/(d-1))/p
 assert f==Q(2,s+1)
# R0=T^T, all periodic torus differences via integer adjugate generators.
R=((3,4),(2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def ctr(x,d):return tuple((a+d//2)%d-d//2 for a in x)
P=((1,0),(0,1));num=0
for m in range(1,6):
 P=mul(P,R);A=((P[0][0]-1,P[0][1]),(P[1][0],P[1][1]-1))
 d=abs(A[0][0]*A[1][1]-A[0][1]*A[1][0]);assert d==P[0][0]+P[1][1]-2
 gs=[(A[1][1],-A[1][0]),(-A[0][1],A[0][0])]
 Q0=deque([(0,0)]);seen={(0,0)}
 while Q0:
  x=Q0.popleft()
  for g in gs:
   y=tuple((a+b)%d for a,b in zip(x,g))
   if y not in seen:seen.add(y);Q0.append(y)
 assert len(seen)==d
 seqs=set();counts=Counter()
 for x in seen:
  y=ctr(x,d);y0=y;seq=[];l=0
  for i in range(m):
   if 10*max(map(abs,y))>d:l+=1
   Ry=mv(R,y);z=ctr(Ry,d)
   dif=tuple(b-a for a,b in zip(Ry,z))
   assert all(a%d==0 for a in dif)
   n=tuple(a//d for a in dif);assert max(map(abs,n))<=4
   if 10*max(map(abs,y))<=d and 10*max(map(abs,z))<=d:assert n==(0,0)
   seq.append(n);y=z
  assert y==y0 and tuple(seq) not in seqs
  seqs.add(tuple(seq));assert sum(n!=(0,0) for n in seq)<=2*l
  counts[l]+=1;num+=1
 for l in range(m+1):
  assert sum(v for j,v in counts.items() if j<=l)<=sum(comb(m,j)*80**j for j in range(min(2*l,m)+1))
 assert counts[0]==1
print('PASS exact weighted collision optimization; actual periodic cat grid cyclic innovation records:',num)
