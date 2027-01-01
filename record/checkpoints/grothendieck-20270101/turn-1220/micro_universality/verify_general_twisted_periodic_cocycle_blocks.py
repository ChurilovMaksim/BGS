#!/usr/bin/env python3
"""Finite generalized twisted roots incl order-4 C, unequal expansions, actual smooth test cocycle."""
if not __debug__: raise SystemExit('fail closed: run without -O/-OO')
import math, json, numpy as np
from fractions import Fraction as F
from collections import deque
rng=np.random.default_rng(116073)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def neg(A):return tuple(tuple(-a for a in row) for row in A)
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def block(A,B,C,D):return tuple(tuple(a)+tuple(b) for a,b in zip(A,B))+tuple(tuple(c)+tuple(d) for c,d in zip(C,D))
def inv(A):
 n=len(A); a=[list(map(F,row))+list(map(F,eye(n)[i])) for i,row in enumerate(A)]
 for i in range(n):
  k=next(j for j in range(i,n) if a[j][i]);a[i],a[k]=a[k],a[i]
  z=a[i][i];a[i]=[x/z for x in a[i]]
  for j in range(n):
   if j!=i:
    z=a[j][i];a[j]=[x-z*y for x,y in zip(a[j],a[i])]
 return tuple(tuple(row[n:]) for row in a)
def powm(A,h):
 if h<0:A=inv(A);h=-h
 B=eye(len(A))
 while h:
  if h&1:B=mul(B,A)
  A=mul(A,A);h//=2
 return B
def va(x,y):return tuple(a+b for a,b in zip(x,y))
def vn(x):return tuple(-a for a in x)
def vs(x,y):return va(x,vn(y))
def mo(x):return tuple(a-round(a) for a in x)
def ky(x):return tuple(a%1 for a in x)
def norm(x):return max(float(abs(a)) for a in x)
def root(B,C,h,d):return mv(inv(sub(powm(B,h),C)),mv(neg(C),d))
I2=eye(2);Z=((0,0),(0,0));B1=((2,1),(1,1));B2=((3,2),(4,3));
A1=block(B1,Z,Z,B1); C1=block(Z,I2,neg(I2),Z)
A2=block(B1,Z,Z,B2); C2=block(neg(I2),Z,Z,I2)
P=((1,2,0,1),(0,1,1,-1),(0,0,1,3),(0,0,0,1));Pi=inv(P); A3=mul(mul(P,A1),Pi);C3=mul(mul(P,C1),Pi)
models=[(A1,C1),(A2,C2),(A3,C3)]
lambda0=(3+math.sqrt(5))/2
count=0;max_tail=0.;haar=0
for B,C in models:
 n=len(B);assert mul(B,C)==mul(C,B) and powm(C,4)==eye(n)
 for h in (33,71,103):
  for Q in (3,100,10000):
   for _ in range(10):
    d=tuple(int(i) for i in rng.integers(-Q,Q+1,size=n));q=root(B,C,h,d)
    assert mv(sub(powm(B,h),C),q)==mv(neg(C),d)
    for t in (0,1,2,7,h//2,-1,-5,-h//2,h-1):
     q1=mo(mv(powm(B,t),q));n0=min(t%h,(-t)%h)
     ratio=norm(q1)/min(1.,Q/lambda0**n0);max_tail=max(max_tail,ratio);assert ratio<500;count+=1
 for h in (1,2,3):
  cols=[ky(root(B,C,h,row)) for row in eye(n)];seen={tuple(F(0) for _ in range(n))};q=deque(seen)
  while q:
   x=q.popleft()
   for v in cols:
    y=ky(va(x,v))
    if y not in seen:seen.add(y);q.append(y)
  for _ in range(3):
   z=root(B,C,h,tuple(int(i) for i in rng.integers(-7,8,size=n)));assert {ky(va(x,z)) for x in seen}==seen;haar+=len(seen)

# Smooth arbitrary unitary bundle with trivial deck, order-4 closing rotation constant.
# Block comparison across entire shifted products, without any mixing conclusion.
def U(x):
 f=.2*math.sin(2*math.pi*float(x[0]))+.1*math.cos(2*math.pi*float(x[2]))
 g=.3*math.sin(2*math.pi*float(x[1]))-.07*math.sin(2*math.pi*float(x[3]))
 X=np.array([[math.cos(f),1j*math.sin(f)],[1j*math.sin(f),math.cos(f)]],complex)
 return X@np.diag(np.exp(1j*np.array([g,-g])))
def prod(B,base,h):
 R=np.eye(2,dtype=complex);x=mo(base)
 for _ in range(h):R=U(x)@R;x=mo(mv(B,x))
 return R
check=0;max_err=0.;max_scaled=0.;loop=0;max_loop=0.
for B,C in models:
 for trial in range(7):
  h=129;end=[0,43,86,129];mid=[21,64,107];x=ky(root(B,C,h,tuple(int(i) for i in rng.integers(-5,6,size=4))))
  dl=[mv(powm(B,-t),root(B,C,h,tuple(int(i) for i in rng.integers(-3,4,size=4)))) for t in mid]
  def main(j,t):return mo(mv(powm(B,t),dl[j]))
  def others(j,t):return tuple(sum(main(i,t)[k] for i in range(3) if i!=j) for k in range(4))
  def allu(t):return tuple(sum(main(i,t)[k] for i in range(3)) for k in range(4))
  assert allu(h)==mv(C,allu(0))
  for j in range(3):
   a,b=end[j],end[j+1];x0=mo(mv(powm(B,a),x));bc=mo(mv(powm(B,mid[j]),x));bd=0.
   for t in range(a,b):
    assert mv(B,others(j,t))==others(j,t+1)
    bd+=norm(others(j,t))
   aa=prod(B,va(x0,allu(a)),b-a);bb=prod(B,va(x0,main(j,a)),b-a)
   err=np.linalg.norm(aa-bb,2);max_err=max(max_err,float(err));max_scaled=max(max_scaled,float(err/max(bd,1e-15)));assert err<20*bd+2e-12;check+=1
   # (8) true finite split, flat trivial deck exact cancellation.
   jm=mid[j]-a;jp=b-mid[j];P=prod(B,x0,jm);Q=prod(B,bc,jp)
   PP=prod(B,va(x0,main(j,a)),jm);QQ=prod(B,va(bc,main(j,mid[j])),jp)
   Sj=QQ.conj().T@Q;Uj=PP@P.conj().T
   e=np.linalg.norm(Q@Sj.conj().T@Uj@P-QQ@PP,2);max_loop=max(max_loop,float(e));assert e<2e-12;loop+=1
print(json.dumps({'exact_root_tail_checks':count,'max_tail_ratio':max_tail,'haar_permutation_points':haar,'smooth_allshift_block_checks':check,'max_block_error':max_err,'max_block_error_over_tail_sum':max_scaled,'exact_finite_loop_checks':loop,'max_loop_error':max_loop,'scope':'finite generalized C of order2/4, unequal eigenvalues, skew conjugacy, trivial-deck test cocycle; no spectral gap proof'},sort_keys=True,indent=2))
