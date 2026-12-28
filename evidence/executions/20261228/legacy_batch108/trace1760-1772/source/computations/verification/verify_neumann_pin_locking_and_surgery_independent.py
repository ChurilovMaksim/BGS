#!/usr/bin/env python3
"""Independent finite fixtures for F11, nearby surgery, and Fourier-exceptional late packet."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from math import floor,ceil,factorial
from itertools import product
from random import Random
A=((3,2),(4,3))
R=((3,4),(2,3))
EYE=((1,0),(0,1))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(a,x):return tuple(sum(a[i][k]*x[k] for k in range(2)) for i in range(2))
def power(a,n):
 y=EYE
 while n:
  if n&1:y=mm(y,a)
  a=mm(a,a);n//=2
 return y
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def lattice_test():
 C=0
 for n in [3,5,7,9]:
  for m in [60,61,80,81]:
   tm=power(A,m);D=((tm[0][0]-1,tm[0][1]),(tm[1][0],tm[1][1]-1));Delta=det(D)
   inv=((D[1][1],-D[0][1]),(-D[1][0],D[0][0]))
   for j in [m//2-1,m//2,m//2+1]:
    V=power(A,j)
    for k in product(range(-2,3),repeat=2):
     for l in product(range(-2,3),repeat=2):
      if l==(0,0) and k==(0,0):continue
      z=tuple(n*t for t in add(k,mv(V,l)))
      r=mv(inv,z)
      assert not all(t%Delta==0 for t in r)
      C+=1
 return C
def locked_mesh():
 # Exact periodic-difference trajectories at m up to 9, choosing lattice points via the inverse deck.
 r=Random(2712);count=0;aliases=0
 for m in range(1,10):
  M=power(R,m);D=((M[0][0]-1,M[0][1]),(M[1][0],M[1][1]-1))
  Delta=det(D);iv=((D[1][1],-D[0][1]),(-D[1][0],D[0][0]))
  scale=6**m
  for _ in range(25):
   k=(r.randrange(-scale,scale),r.randrange(-scale,scale))
   u=tuple(F(z,Delta)%1 for z in mv(iv,k))
   path=[u]
   for j in range(m):path.append(tuple(z%1 for z in mv(R,path[-1])))
   assert path[-1]==path[0]
   d=lambda x:max(abs(t-round(t)) for t in x)
   for j in range(m):
    # Independent sup-norm forward/backward bound with safe integer base7.
    assert d(path[j])<=7**min(j,m-j)*d(path[0])
    count+=1
    aliases+=any(z<0 or z>=1 for z in mv(R,path[j]))
 return count,aliases
def cardinal():
 import numpy as np
 r=np.random.default_rng(20261227)
 count=0;mx=0.;cov=0.;norm=0.
 for N in [3,5,9]:
  J=np.arange(N);I=np.eye(N,dtype=complex)
  def W(a):
   q,p=a;return np.exp(2j*np.pi*p*(J+q/2)/N)[:,None]*I[(J+q)%N]
  def C(a,H):
   # Weyl addition remains projective; conjugation only.
   U=W((-a[1],a[0]));return U@H@U.conj().T
  H=r.normal(size=(N,N))+1j*r.normal(size=(N,N));H=(H+H.conj().T)/2;head=np.linalg.norm(H,2)
  def D(z):return np.exp(2j*np.pi*np.arange(N)*z/N).mean()
  def f(z):return D(z)*D(-z)
  def interp(z):return sum(f(z[0]-j)*f(z[1]-k)*C((j,k),H) for j in J for k in J)
  for j,k in product(J,repeat=2):
   mx=max(mx,float(np.linalg.norm(interp((j,k))-C((j,k),H),2)))
  for _ in range(25):
   z=(r.uniform(-N,N)+1j*r.uniform(-.2,.2),r.uniform(-N,N)+1j*r.uniform(-.2,.2))
   u=tuple(int(x) for x in r.integers(-N,N,size=2))
   cov=max(cov,float(np.linalg.norm(interp(add(z,u))-C(u,interp(z)),2)))
   norm=max(norm,float(np.linalg.norm(interp(z),2)/(head*np.exp(8*np.pi*.2))))
   count+=1
 assert mx<1e-10 and cov<1e-8 and norm<=1+1e-10
 return count,mx,cov,norm
def late_guard():
 T=[(35,10**45,F(1,10**6),F(1,10**8),149,3606,5),(36,10**45,F(1,10**6),F(2,10**8),155,3466,1),(37,3*10**44,F(3,10**6),F(1,10**7),159,3370,3),(38,9*10**43,F(1,10**5),F(3,10**7),163,3255,8),(39,3*10**43,F(3,10**5),F(2,10**6),167,3076,37),(40,8*10**42,F(1,10**4),F(6,10**6),171,2641,106),(41,23*10**41,F(1,3000),F(3,10**5),175,1294,358)]
 out=[]
 assert (6*F(314,100)/25)**2/2-(6*F(22,7)/25)**4/24>F(27,100)
 assert sum(F(7,3)**j/factorial(j) for j in range(12))>10
 for n,L,b,q,M0,lo,hi in T:
  N=41**n;Bta=F(N,10**80);c=1800/(Bta**2*N)
  ell=0
  while F(29,5)**ell<N:ell+=1
  assert 2*ell+1==M0
  assert 270*M0<=L<5*N//41 and Bta<F(1,10**12) and c<F(46,1000)
  g=F(269,1000*M0);D=F(2*N,L*L)+F(41,5*L)*(1+16*n)
  assert D<q**4 and 2-g>2*b
  lower=2*g-4*b-8*D/b**4-4*q
  upper=c*(F(9,4)+F(84,5)*L*Bta**2)**2
  assert lower>F(lo,10**6)>F(hi,10**6)>upper
  m0=(5*N+3)//4
  assert F(342)+500<F(1800*(m0-1),N)/F(7,3)
  out.append((n,float(lower),float(upper)))
 return out
def plateau():
 c=0
 for N in list(range(3,200,2))+[41**n for n in range(1,8)]:
  M=3*N//2
  assert F(N,M)<=1 and F(5*N,4)<=M<=F(7*N,4)
  w=16*max(0,1-4*abs(F(M,N)-F(3,2)))**2
  assert w>=16*(1-F(2,N))**2
  for s in {min(2,N),min(3,N),min(5,N),min(9,N)}:
   M=N//s
   lo=(11*N+8*M-1)//(8*M);hi=13*N//(8*M); num=max(0,hi-lo+1)
   assert 4*num>=s-4
   c+=1
 return c
if __name__=="__main__":
 print("exact middle-clock Fourier exclusions:",lattice_test())
 print("actual periodic difference dates / wraps:",locked_mesh())
 print("complex Fejer-cardinal covariant matrix checks:",cardinal())
 print("late exceptional Fourier finite guards:",late_guard())
 print("rounded root resonance multiplicity fixtures:",plateau())
