#!/usr/bin/env python3
"""Exact endpoint Weyl phase/alias and stabilizer arithmetic; finite Gauss,
parity Fourier and bare metaplectic trace diagnostics. Not an LW proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import random, itertools, math
import numpy as np
Rng=random.Random(1815);rng=np.random.default_rng(1815)
P=41;R=((3,4),(2,3));T=((3,2),(4,3))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def mv(M,a):return tuple(sum(x*y for x,y in zip(row,a)) for row in M)
def mm(A,B,M=None):
 c=tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
 return c if M is None else tuple(tuple(x%M for x in row) for row in c)
def mp(A,m,M=None):
 b=((1,0),(0,1))
 while m:
  if m&1:b=mm(b,A,M)
  A=mm(A,A,M);m//=2
 return b
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
def J(a):return (-a[1],a[0])
def even(a,N):return tuple(x%N+N*((x%N)%2) for x in a)
def normW(e,v,N):
 r=tuple(t%N for t in v);b=tuple((x-y)//N for x,y in zip(v,r));alias=r[0]*b[1]+r[1]*b[0]+N*b[0]*b[1]
 return ((e+N*alias)%(2*N),r)
def wprod(v,w,N):return normW(-sig(v,w),add(v,w),N)
def val(x,p,n):
 if x==0:return n
 j=0
 while j<n and x%p==0:x//=p;j+=1
 return j
checks=[0,0,0,0,0,0,0]
for N in (3,5,9,25,41,1681):
 for m in (1,2,3,5,10,205,410,820):
  U=mp(R,m,2*N)
  for _ in range(90):
   a=tuple(Rng.randrange(-2*N,2*N) for _ in range(2));h=even(tuple(Rng.randrange(N) for _ in range(2)),N);u=mv(U,a);hp=even(add(h,sub(u,a)),N)
   left=wprod(neg(J(u)),J(hp),N)
   num=sig(add(u,a),h)-sig(u,a);assert num%2==0
   ep,vr=wprod(J(h),neg(J(a)),N);right=((ep+num)%(2*N),vr)
   assert left==right,(N,m,a,h,u,left,right)
   hc=tuple(x%N for x in h);assert normW(0,J(h),N)==normW(N*hc[0]*hc[1],J(hc),N)
   # Explicit scalar formula with full integer R^m evaluated modulo 2N:
   full=mp(R,m);bm=full[1][0]//2;ell=sig(mv(tuple(tuple((full[i][j]+(i==j))//2 for j in range(2)) for i in range(2)),a),h)
   assert (num//2-bm*(a[0]*a[0]-2*a[1]*a[1])-ell)%N==0
   checks[0]+=1
for n in (1,2,3,4,5):
 N=P**n
 for m in (1,2,3,4,5,6,9,10,205,410,5*P**3,10*P**5):
  U=mp(R,m,2*N);s=0 if m%5 else min(n,1+val(m//5,P,n));D=tuple(tuple(U[i][j]-(i==j) for j in range(2)) for i in range(2))
  assert all(t%(P**s)==0 for row in D for t in row)
  if s<n:
   C=tuple(tuple(t//(P**s) for t in row) for row in D);assert (C[0][0]*C[1][1]-C[0][1]*C[1][0])%P!=0
  assert ((U[0][0]+1)*(U[1][1]+1)-U[0][1]*U[1][0])%P!=0
  for _ in range(30):
   a=tuple(P**(n-s)*Rng.randrange(P**s) for _ in range(2));h=even(tuple(Rng.randrange(N) for _ in range(2)),N);u=mv(U,a)
   assert all((x-y)%N==0 for x,y in zip(u,a));assert normW(0,J(u),N)==normW(0,J(a),N)
   num=sig(add(u,a),h)-sig(u,a);assert num%2==0 and (num//2-sig(a,h))%N==0
   order=math.lcm(N//math.gcd(N,P**(n-s)*h[0]),N//math.gcd(N,P**(n-s)*h[1]));assert order==P**max(0,s-min(val(h[0],P,n),val(h[1],P,n)))
   checks[1]+=1
# Exact algebraic zero decision at p^n via prime-power cyclotomic polynomial,
# plus independent numerical modulus of normalized quadratic sum.
for p in (3,5,7,41):
 for n in (1,2,3) if p<10 else (1,2):
  N=p**n;z=np.arange(N,dtype=np.int64)
  for u in range(n+1):
   for _ in range(12):
    A=0 if u==n else p**u*Rng.choice([j for j in range(1,p) if j%p]);B=Rng.randrange(N)
    if u<n and _%2==0:B=(Rng.randrange(N//p**u)*p**u)%N
    counts=np.bincount((A*z*z+B*z)%N,minlength=N)
    tabs=counts.reshape(p,N//p)
    exactzero=bool(np.all(tabs==tabs[0]))
    assert exactzero==(B%(p**u)!=0)
    numeric=abs(np.dot(counts,np.exp(2j*np.pi*z/N))/N)
    ex=0. if exactzero else p**(-(n-u)/2)
    assert abs(numeric-ex)<1e-10
    checks[2]+=1
# Check arithmetic averaged coset error bound in exact cleared form and
# linear necessity for all s,t at moderate levels.
for p in (3,41):
 for n in range(1,13):
  N=p**n
  for t in range(n+2):
   for s in range(n+1):
    num=p**min(n,s+t);den=p**(2*max(0,s-t));assert num<=p**(2*t)*den or n<2*t
    checks[3]+=1
for N in (3,7,41,81,1681):
 z=np.arange(N);c=np.fft.fft((-1.)**z)/N;expected=2/(N*(1+np.exp(-2j*np.pi*z/N)))
 assert np.max(abs(c-expected))<1e-11
 assert np.sum(abs(c))<=3*(1+np.log(N));checks[4]+=1
# Construct exact-convention bare quadratic kernel, test ordinary unreduced
# Weyl covariance numerically and |{Tr(M^m W_Jh)}|^2=1 for generic 41 clocks.
def W(v,N):
 k,c=v;z=np.arange(N);a=np.zeros((N,N),complex);a[z,(z+c)%N]=np.exp(2j*np.pi*k*(z+c/2)/N);return a
def met(N):
 j=np.arange(N)[:,None];l=np.arange(N)[None,:];a=(-3*pow(8,-1,N))%N;b=pow(4,-1,N);return np.exp(2j*np.pi*((a*j*j+b*j*l+a*l*l)%N)/N)/np.sqrt(N)
for N in (3,5,7,9,41):
 M=met(N);assert np.linalg.norm(M@M.conj().T-np.eye(N))<1e-11
 for _ in range(30):
  v=tuple(Rng.randrange(-2*N,2*N) for _ in range(2));assert np.linalg.norm(M@W(v,N)@M.conj().T-W(mv(T,v),N))<1e-9;checks[5]+=1
 if N==41:
  for m in (1,2,3,4,6,7,8,9,11,101):
   Mm=np.linalg.matrix_power(M,m)
   for _ in range(30):
    h=tuple(Rng.randrange(N) for _ in range(2));assert abs(abs(np.trace(Mm@W(J(h),N)))**2-1)<1e-9;checks[6]+=1
print('PASS exact phase/alias, kernel/character order, cyclotomic Gauss, coset bounds, parity Fourier, bare covariance, bare generic trace:', checks)
