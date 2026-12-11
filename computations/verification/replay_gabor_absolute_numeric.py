#!/usr/bin/env python3
"""Independent positive two-clock native small-fibre and linear lattice controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import mpmath as mp
import json
from itertools import product
from math import sqrt,pi,log
def bare_lattice(n):
 # Linear continuum wrapped through one exact central winding sheet:
 # u=w-Lz, v=z-Lw.  Integral centers iff adj(I-L^2)(v+Lu)=0 mod 32.
 R=int(min(n*.24,5.5*sqrt(n*log(n)))); g=np.zeros(32**2)
 for i in range(-R,R+1):
  z=int(np.sqrt(R*R-i*i));j=np.arange(-z,z+1,dtype=np.int64)
  T=(-16*i-24*j)%32*32+(-12*i-16*j)%32
  val=np.exp(-pi/(40*n)*(14*i*i+36*i*j+26*j*j))
  g+=np.bincount(T,weights=val,minlength=1024)
 G=set();a=0
 for i,j in product(range(32),repeat=2):
  idx=lambda x,y:((-16*x-24*y)%32)*32+((-12*x-16*y)%32)
  k=idx(i,j)
  if k in G:continue
  G.add(k);a+=g[k]*g[idx(-3*i+4*j,2*i-3*j)]
 assert len(G)==32
 a*=2/sqrt(40)/n**2
 return dict(N=n,grid_radius=R,positive_gaussian_lattice_tube=a,reference=sqrt(10)/8,error=abs(a-sqrt(10)/8))
def actual(n):
 with mp.workdps(111):
  # All admissible raw 2-link histories of central winding at finite cutoff |defect|^2<1/11.
  # Corrector deflections at the literal kick <10^-70; no threshold or winding seam is near that precision.
  m=mp; J=m.j; z=list(product(range(n),repeat=2)); u0=m.matrix(n,1);A=m.matrix(n);M=m.matrix(n);tau=m.mpf(10)**-80
  e=lambda x:m.exp(2*m.pi*J*x);roots=[e(m.mpf(x)/n)for x in range(n)]
  rr=lambda q:(1-m.cos(14*m.pi*q))*(1+m.cos(2*m.pi*q))
  for x in range(n):
   u0[x]=sum(m.exp(-m.pi*n*(m.mpf(x)/n-a)**2)for a in range(-8,9))
   q=m.mpf(x)/n;A[x,x]=m.cos(14*m.pi*q)+(rr(q)-1)/10+rr(q)*m.sin(2*m.pi*q)/100
   y=(x+1)%n;v=(-3-4*J)*rr(m.mpf((x+(n+1)//2)%n)/n)/1000;A[x,y]=v;A[y,x]=v.conjugate()
   for y in range(n):M[x,y]=roots[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/m.sqrt(n)
  u0/=m.norm(u0)
  g=[m.matrix([roots[(b*x)%n]*u0[(x-a)%n]for x in range(n)])for a,b in z]
  def edge(s,t):
   a,b=s;x,y=t;l=3*a-4*b-x;k=-2*a+3*b-y
   q=(l+n//2)//n;p=(k+n//2)//n
   norm=(l-n*q)**2+(k-n*p)**2
   return norm*11 < n*n, q,p, abs(n*n-11*norm)
  pp=[];gap=10**100
  for i,s in enumerate(z):
   for j,t in enumerate(z):
    h,a,b,g1=edge(s,t);k,c,d,g2=edge(t,s);gap=min(gap,g1,g2)
    if not(h and k):continue
    u=3*a-4*b+c;v=-2*a+3*b+d
    if ((-16*u-24*v)%32 or (-12*u-16*v)%32):continue
    pp.append((i,j))
  assert gap>0 and pp
  def sums(U):
   used={i for i,j in pp}|{j for i,j in pp};f={i:U*g[i]for i in used}
   T={(i,j):sum(g[i][x].conjugate()*f[j][x]for x in range(n))/n for i,j in pp}
   hs=[T[i,j]*T[j,i]for i,j in pp]
   return sum(map(abs,hs)),sum(hs)
  A0,b0=sums(M);A1,b1=sums(m.expm(J*n*tau*A)*M)
  assert A1>abs(b1) and m.mpf('1e-88')<abs(b1-b0)<m.mpf('1e-76')
  return dict(N=n,closed_central_words=len(pp),squared_threshold_integer_margin=int(gap),actual_positive_sum=m.nstr(A1,22),actual_signed_modulus=m.nstr(abs(b1),22),variation_over_modulus=m.nstr(A1/abs(b1),22),literal_minus_bare_signed_magnitude=m.nstr(abs(b1-b0),18),literal_minus_bare_variation=m.nstr(A1-A0,18))
if __name__=='__main__':
 a=[bare_lattice(n)for n in [257,1009,3001,7001]]
 assert a[-1]['error']<3e-9 and all(a[k+1]['error']<a[k]['error']for k in range(len(a)-1))
 b=[actual(n)for n in [9,13]]
 print(json.dumps(dict(bare_lattice_cubature=a,original_fixed_pin_central_diagnostic=b,scope='small exact-clock numerical diagnostics, not a proof of long-clock asymptotics; linear plane lattice, or original dense U at 111 digits as explicitly separated'),indent=2))
