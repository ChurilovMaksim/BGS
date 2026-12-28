#!/usr/bin/env python3
"""Independent half-character arithmetic audit. No evaluation at a huge literal kick."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from itertools import product
p=41
E=[1,2,71,72,97,98,127,128]
def psqrt(n):
 q=41;r=17
 for k in range(1,n):r=next(r+i*q for i in range(41) if ((r+i*q)**2-2)%(41*q)==0);q*=41
 return r
def raw_fourier():
 r={0:F(1)}
 for k,y in [(1,F(1,2)),(7,F(-1,2)),(6,F(-1,4)),(8,F(-1,4))]:r[k]=r[-k]=y
 vals=[]
 for eps,eta in product([-1,1],repeat=2):
  C=Counter()
  for k in range(-9,10):
   rr=r.get(k,F(0));sgn=eps if k%2 else 1
   C[2*k*k]+=sgn*(F(abs(k)==7,2)+rr/10-F(k==0,10))
   C[2*k*k-1]+=-sgn*eta*rr*F(6,1000)
  d=[1000*(C[j]-C[-j]) for j in E]
  assert all(t.denominator==1 for t in d)
  assert d==[6*(1-eps)*eta,100*eps,3*eta,-50,6*eps*eta,900*eps,3*eta,-50]
  vals.append(d)
 return vals
def exact_arithmetic():
 for target,j in [(18,72),(4,98),(1,127),(14,97)]:
  assert [(r,s) for r in E for s in [31,13,28,10] if r*s%p==target]==[(j,31)]
  assert [(r,s) for r in E for s in [-1,1] if r*s%p==j%p]==[(j,1)]
  assert [(r,s) for r in E for s in [-1,1] if r*s%p==-j%p]==[(j,-1)]
 assert all(j%41 for j in E)
 dat=[]
 for n in range(1,12):
  N=p**n;T=5*N//p;R=psqrt(n);lam=(3+2*R)%N
  assert pow(lam,T,N)==1 and pow(lam,T//5,N)!=1
  if n>1:assert pow(lam,T//41,N)!=1
  def kap(a):
   y=pow(lam,a,N);return (y+1)*pow((4*R*(y-1))%N,-1,N)%N
  assert [kap(a)%p for a in range(1,5)]==[31,13,28,10]
  if n==1:
   gg=[0]*T
   for m in range(0,100):
    b=max(0,N-abs(4*m-6*N));gg[m%T]+=m*b*b
   assert gg[1]-gg[-1]==15464
  else:
   aa=[1+i*T//p for i in range(4)]
   assert len(set(kap(a) for a in aa))==4
   assert len(set(kap(a)%(N//p) for a in aa))==1
   def direct(a):
    s=0
    for v in range(-1,20):
     m=v*T+a;b=max(0,N-abs(4*m-6*N));s+=m*b*b
    return s
   v=[direct(a)-direct(-a) for a in aa]
   dd=v[3]-3*v[2]+3*v[1]-v[0]
   assert dd==768*(T//p)**3
   dat.append((n,int(dd!=0)))
 return dat
def norm_check(n):
 import numpy as np
 N=p**n;T=5*N//p;R=psqrt(n);lam=(3+2*R)%N
 W=[0]*T
 for m in range(5*N//4,7*N//4+1):
  b=max(0,N-abs(4*m-6*N));W[m%T]+=m*b*b
 v=np.zeros(N,float)
 # The actual rational W has factor 16/N², and use v/N for numerical scale.
 for a in range(T):
  if a%5:
   t=pow(lam,a,N);k=(t+1)*pow(4*R*(t-1),-1,N)%N
   v[k]=16*(W[a]-W[-a%T])/N**3
 proj=v.reshape(p,N//p).mean(axis=0)
 perp=v-np.tile(proj,p)
 allfft=np.fft.fft(v)
 left=np.mean(abs(allfft[np.arange(N)%p!=0])**2)
 right=N/(N-N//p)*np.sum(perp**2)
 assert abs(left-right)<1e-10*max(1,right)
 # Riemann density on mod41 class 31 and full-coefficient lower for any Walsh direction.
 d00={72:-.05,128:-.05};d10={2:.1,98:.9};d01={1:.006,71:.003,127:.003};d11={1:-.006,97:.006}
 # q-linear f projected across fibres; compare exclusive residue exact coefficients and the general lower.
 dirs=[1.0,-2.0,3.0,-4.0];w=np.zeros(N,float);idx=np.arange(N)
 for z,tab in zip(dirs,[d00,d10,d01,d11]):
  for j,d in tab.items():w[(j*idx)%N]+=z*d*perp
 mass=np.sum(perp[np.arange(N)%p==31]**2)
 bound=sum((z*d)**2 for z,d in zip(dirs,[.05,.9,.003,.006]))*mass
 assert np.sum(w*w)+1e-8>=bound
 return float(abs(left-right)),float(mass*p/N),float(np.sum(w*w)/bound)
if __name__=="__main__":
 print("raw Fourier rows:",raw_fourier())
 print("prime lifts/exclusive single-clock and cubic differences:",exact_arithmetic())
 print("unit Parseval/mesh/exclusive norm ratios:",[norm_check(n) for n in [2,3]])

