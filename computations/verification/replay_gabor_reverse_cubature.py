#!/usr/bin/env python3
"""Independent exact periodic real-lift and reverse-Jacobian / winding controls. Stdlib."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from random import Random
import json
I=(1,0,0,1); L=(3,-4,-2,3); zero=(0,0); rng=Random(1320217)
def mul(X,Y):
 a,b,c,d=X; e,f,g,h=Y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def mm(X,v):a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
def add(u,v):return u[0]+v[0],u[1]+v[1]
def sub(u,v):return u[0]-v[0],u[1]-v[1]
def minusI(B):a,b,c,d=B;return a-1,b,c,d-1
def inv(B):
 a,b,c,d=B;s=a*d-b*c
 return tuple(Q(i,s)for i in (d,-b,-c,a))
def det(B):return B[0]*B[3]-B[1]*B[2]
def power(B,n):
 r=I
 while n:
  if n&1:r=mul(B,r)
  B=mul(B,B);n//=2
 return r
def prod(seq):
 a=I
 for x in seq:a=mul(x,a)
 return a
def periodic(B,v):
 T=prod(B);s=zero
 for b,x in zip(B,v):s=add(mm(b,s),x)
 z=mm(inv(minusI(T)),sub(zero,s));zs=[z]
 for b,x in zip(B,v):z=add(mm(b,z),x);zs.append(z)
 assert zs[-1]==zs[0]
 return zs[:-1]
def dense_det(M):
 m=[[Q(a) for a in row] for row in M];d=Q(1)
 for j in range(len(m)):
  k=next(n for n in range(j,len(m)) if m[n][j])
  if k!=j:m[k],m[j]=m[j],m[k];d=-d
  q=m[j][j];d*=q
  for i in range(j+1,len(m)):
   c=m[i][j]/q
   if c:
    for s in range(j,len(m)):m[i][s]-=c*m[j][s]
 return d
def block_det(B):
 k=len(B);M=[[0]*(2*k)for _ in range(2*k)]
 for j,b in enumerate(B):
  for i in range(2):
   for t in range(2):M[2*j+i][2*j+t]-=b[2*i+t]
   M[2*j+i][2*((j+1)%k)+i]+=1
 return dense_det(M)
def frac(v):return tuple(q%1 for q in v)
def rnd(v,N):return tuple(Q(round(q*N),N)for q in v)
def norm(v):return max(map(abs,v))
def main():
 n=30000017;db=cl=wrong=nonzero=cases=edges=0
 max_round=Q(0);max_inv=Q(0);ld=0
 for it in range(416):
  k=rng.randrange(1,10);s=[rng.randrange(1,4)for _ in range(k)]
  v=[tuple(Q(rng.randrange(-240,241),2200000)for _ in range(2)) for j in range(k)]
  if it%2:
   B=[power(L,t)for t in s];n0=(rng.randrange(-12345,12346),rng.randrange(-12345,12346))
   T=prod(B);p=mm(inv(minusI(T)),n0);ps=[]
   for b in B:ps.append(p);p=mm(b,p)
   assert p==add(ps[0],n0)
  else:
   B=[mul((1,Q(rng.randrange(-7,8),1000),0,1),power(L,t))for t in s];ps=[zero]*k
   assert all(det(b)==1 for b in B)
  T=prod(B);u=periodic(B,v)
  max_inv=max(max_inv,max(map(norm,u))/(max(map(norm,v)) or 1))
  assert max(map(norm,u))<3*max(map(norm,v)) or not any(map(norm,v))
  z=[rnd(add(a,b),n)for a,b in zip(ps,u)]
  for j,b in enumerate(B):
   w=z[(j+1)%k]
   if it%2 and j+1==k:w=add(w,n0)
   actual=sub(w,mm(b,z[j]));e=norm(sub(actual,v[j]))
   assert e<=(1+max(abs(b[0])+abs(b[1]),abs(b[2])+abs(b[3])))*Q(1,2*n)
   assert norm(actual)<Q(1,1000);max_round=max(max_round,e);edges+=1
  if it%2:
   rep=[frac(a)for a in z];code=zero
   for j,b in enumerate(B):
    uj=tuple(round(q)for q in sub(mm(b,rep[j]),rep[(j+1)%k]));code=add(mm(b,code),uj)
   d=mm(inv(minusI(T)),sub(code,n0));assert all(t.denominator==1 for t in d)
   if any(t.denominator!=1 for t in mm(inv(minusI(T)),n0)):nonzero+=1
   cl+=1
  if k<=4 or it%17==0:
   d=block_det(B);assert d==det(minusI(T));db+=1
  cases+=1
 # Exact signed-square and bare cubature algebra: target A^2=5/32, beta^2=1/32.
 gram=mul(L,(3,-2,-4,3));Iplus=(gram[0]+1,gram[1],gram[2],gram[3]+1)
 assert det(Iplus)==40 and abs(det(minusI(power(L,2))))==32
 assert Q(4*40,32**2)==Q(5,32) and 5>2
 return dict(cases=cases,charged_winding_cycles=cl,nontrivial_winding_labels=nonzero,independent_dense_cyclic_determinants=db,exact_rounded_links=edges,maximum_inverse_sup_factor=float(max_inv),maximum_rounding_defect=float(max_round),bare_two_clock_A_square='5/32',bare_squared_signed='1/32',scope='exact rationals, linear cat and small nonautonomous area-preserving shears; not continuous fixed-pin or Heisenberg proof')
if __name__=='__main__':print(json.dumps(main(),indent=2))
