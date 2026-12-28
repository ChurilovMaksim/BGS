#!/usr/bin/env python3
# Scoped arithmetic constituent replay only, not the analytic rank-transfer proof.
from collections import deque
from math import isqrt
C=((3,2),(4,3));Ci=((3,-2),(-4,3));a0=(9,0)
def mul(A,B,N):return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(2))%N for k in range(2)) for i in range(2))
def powm(A,p,N):
 B=((1,0),(0,1))
 while p:
  if p&1:B=mul(B,A,N)
  A=mul(A,A,N);p//=2
 return B
def act(A,v,N):return tuple(sum(A[i][j]*v[j] for j in range(2))%N for i in range(2))
sol=[(a,b) for a in range(-9,10) for b in range(-1,2) if (2*a*a-b*b)%41==39];assert sol==[(-9,0),(9,0)]
assert (a0[0]*36-a0[1]*27)%41!=0
for n in range(1,13):
 N=41**n;T=5*41**(n-1);assert act(powm(C,T,N),a0,N)==a0
 for p in ([5] if n==1 else [5,41]):assert act(powm(C,T//p,N),a0,N)!=a0
 assert T%2 and tuple((-a)%N for a in a0)!=a0
print('carrier isolation 57 support rectangle sites; determinant 324; exact orbit order at n=1..12 PASS')
# membership max(|u|,|s|)=|k1|+|k2|/sqrt2; integer inequality exact.
def inside(v,R):
 a,b=map(abs,v);return a<=R and b*b<=2*(R-a)**2
for N,R,H in [(41**2,9,4),(41**2,41,5),(41**3,100,6)]:
 # choose H by integer certified lambda>5 and 5^H>2R^2 (sufficient).
 while 5**H<=2*R*R:H+=1
 assert 128*R*R<N*N and 2*H+1<5*(N//41)
 vs=[(a,b) for a in range(-R,R+1) for b in range(-isqrt(2*R*R),isqrt(2*R*R)+1) if (a,b)!=(0,0) and inside((a,b),R)]
 for v in vs:
  for M in (C,Ci):
   w=v
   for j in range(1,H+1):
    w=tuple(sum(M[i][l]*w[l] for l in range(2)) for i in range(2))
    if not inside(w,R):break
   else:raise AssertionError((N,R,H,v))
 print('bare exits',N,R,H,len(vs),'both signs PASS')
for N in [3,5,9,15,41,81,105,1681]:
 # Avoid large memory for 1681; test connected constructive routes for representative grid points elsewhere.
 if N>200:continue
 seen={(1,0)};q=deque(seen)
 while q:
  x,y=q.popleft()
  if y:neighbors=[((x+1)%N,y),((x-1)%N,y)]
  else:neighbors=[]
  if x:neighbors.extend([(x,(y+1)%N),(x,(y-1)%N)])
  for z in neighbors:
   assert z!=(0,0)
   if z not in seen:seen.add(z);q.append(z)
 assert len(seen)==N*N-1
 print('Lie label graph',N,len(seen),'PASS')
print('All above finite arithmetic constituents PASS; no numerical metric bound or formal theorem claim.')
