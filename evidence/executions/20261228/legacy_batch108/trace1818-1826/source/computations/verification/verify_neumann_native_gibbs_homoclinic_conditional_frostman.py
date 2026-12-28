#!/usr/bin/env python3
"""Finite diagnostics: exact Q(sqrt2) stable-projector lattice, integer
norm separation, signed vertical translations, direct coherent Gram Schur.
Not a simulation of native Gibbs conditional measures or a proof of (2)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import random, math, itertools
import numpy as np
R=random.Random(1819);rng=np.random.default_rng(1819)
# exact (a+b sqrt2) ring with rational coefficients
def aa(x):return (F(x),F(0))
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def sub(x,y):return plus(x,neg(y))
def mul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def num(x):return float(x[0])+math.sqrt(2)*float(x[1])
def asum(a):return sum_pair(a)
def sum_pair(seq):
 c=aa(0)
 for x in seq:c=plus(c,x)
 return c
def mm(A,B):return [[asum(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,v):return [asum(mul(x,y) for x,y in zip(row,v)) for row in A]
def diff(A,B):return [[sub(x,y) for x,y in zip(u,v)] for u,v in zip(A,B)]
def cm(A):return [[conj(x) for x in row] for row in A]
def mscale(x,A):return [[mul(x,y) for y in row] for row in A]
def mvint(P,m):return mv(P,[aa(t) for t in m])
I=[[aa(i==j) for j in range(2)] for i in range(2)];Z=mscale(aa(0),I);lam=(F(3),F(2));stable=conj(lam);inv_gap=(F(0),F(1,8))
checks=[0,0,0,0,0];minsep=1e9
for LL in (((3,-4),(-2,3)),((3,4),(2,3)),((3,2),(4,3)),((3,-2),(-4,3))):
 L=[[aa(x) for x in row] for row in LL];P=mscale(inv_gap,diff(mscale(lam,I),L));U=cm(P)
 assert mm(P,P)==P and mm(U,U)==U and mm(P,U)==Z and diff(I,P)==U
 assert mm(L,P)==mscale(stable,P) and mm(L,U)==mscale(lam,U);checks[0]+=6
 # Uniform integer cleared denominator 4, every difference has nonzero norm.
 for a,b in itertools.product(range(-48,49),repeat=2):
  if a==b==0:continue
  h=mvint(P,(a,b));al=[sub(x,aa(round(num(x)))) for x in h]
  nonzero=[x for x in al if x!=aa(0)]
  assert nonzero
  for x in nonzero:
   norm=mul(mul(aa(4),x),mul(aa(4),conj(x)))
   assert norm[1]==0 and norm[0].denominator==1 and abs(norm[0])>=1
  dist=max(abs(num(x)) for x in al);M=max(abs(a),abs(b));minsep=min(minsep,dist*(1+M));assert dist*(1+M)>=F(1,100)
  checks[1]+=1
 # signed vertical shifts integer labels, exact cancellation in the field.
 for k in range(2,7):
  for _ in range(100):
   signs=[R.choice([-1,1]) for _ in range(k)];ms=[tuple(R.randrange(-200,201) for _ in range(2)) for _ in range(k-1)]
   ms.append(tuple(-signs[-1]*sum(s*m[j] for s,m in zip(signs,ms)) for j in range(2)))
   zs=[mvint(P,m) for m in ms]
   assert all(asum(mul(aa(s),z[j]) for s,z in zip(signs,zs))==aa(0) for j in range(2))
   assert max(abs(x) for x in ms[-1])<=(k-1)*200;checks[2]+=1
# Finite discrete measure model of conditional vertical comparability and packing.
for p in (5,7,11,17):
 pts=list(itertools.product(range(p),repeat=2));sz=len(pts);idx={a:i for i,a in enumerate(pts)}
 M1=[F(R.randrange(1,10)) for _ in pts];M2=[F(R.randrange(1,10)) for _ in pts];m1=sum(M1);m2=sum(M2);M1=[x/m1 for x in M1];M2=[x/m2 for x in M2]
 for _ in range(20):
  t=pts[R.randrange(sz)];v=[M1[i]*M2[idx[((t[0]-x[0])%p,(t[1]-x[1])%p)]] for i,x in enumerate(pts)];vt=sum(v);v=[x/vt for x in v]
  K=max(M1)/min(M1)*max(M2)/min(M2)
  for j in range(10):
   a=pts[R.randrange(sz)];b=pts[R.randrange(sz)];c=((a[0]+b[0])%p,(a[1]+b[1])%p)
   assert v[idx[a]]/K<=v[idx[c]]<=K*v[idx[a]]
   assert v[idx[a]]<=K/sz;checks[3]+=1
# Exact covariance frame identity check for Haar conditional on x+y=t
# using actual finite periodized Gaussian Weyl packets; Schur cap~1/N.
for N in (5,7,11,17,41):
 z=np.arange(N);g=sum(np.exp(-np.pi*(z+j*N)**2/N) for j in range(-5,6));g/=np.linalg.norm(g)
 pts=list(itertools.product(range(N),repeat=2));A=np.stack([np.exp(2j*np.pi*k*(z+c/2)/N)*g[(z+c)%N] for k,c in pts],axis=1)
 assert np.linalg.norm(A@A.conj().T-N*np.eye(N))<1e-10
 G=A.conj().T@A;row=np.sum(np.abs(G)**2,axis=1)/N**2
 assert np.max(abs(row-1/N))<1e-12
 # For x+y=t, |joint inner product| = |one factor overlap|² exactly
 # by covariance. Gram small-size direct operator cap check.
 if N<=17:
  t=(3%N,4%N);indices=[((t[0]-a)%N)*N+(t[1]-b)%N for a,b in pts]
  Gram=G*G[np.ix_(indices,indices)]/N**2
  assert np.linalg.norm(Gram-Gram.conj().T)<1e-10
  eig=np.linalg.eigvalsh(Gram)
  assert eig[-1]<=1/N+1e-11 and abs(eig.sum()-1)<1e-10 and eig[0]>-1e-10
 checks[4]+=N*N
print('PASS projection/eigen identities, integer norm and separation, signed vertical sums, finite conditioning packing, actual coherent Haar-fibre Gram rows:',checks,'min finite (1+M)*distance',minsep)
