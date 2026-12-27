#!/usr/bin/env python3
"""Exact small-coefficient and parity-fibre controls; optional dense bare slopes.
No computation at large literal coupling or assertion of numerical separation at N→∞.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import argparse
P=41
E=(1,2,71,72,97,98,127,128)
KS=(31,13,28,10)
# q/p translation signs, real antisymmetric raw coefficient, in units of .001
def coeff(e,h):
 return {1:6*(1-e)*h,2:100*e,71:3*h,72:-50,97:6*e*h,98:900*e,127:3*h,128:-50}
def reconstruct(e,h):
 r={0:Q(1)}
 for b,c in [(1,Q(1,2)),(7,-Q(1,2)),(6,-Q(1,4)),(8,-Q(1,4))]: r[b]=r[-b]=c
 d=defaultdict(Q)
 for b in range(-9,10):
  rb=r.get(b,Q(0))
  d[2*b*b]+=(Q(abs(b)==7,2)+rb/10-Q(b==0,10))*e**(b%2)
  for a in [-1,1]: d[2*b*b-a*a]+=rb*Q(-3,1000)*e**(b%2)*h
 return {j:int(1000*(d[j]-d[-j])) for j in E}
def controls():
 for e,h in product((-1,1),repeat=2): assert reconstruct(e,h)==coeff(e,h)
 ks=tuple((pow(37,m,P)+1)*pow(4*17*(pow(37,m,P)-1),-1,P)%P for m in range(1,5));assert ks==KS
 # Each Walsh component has a carrier on the a=1 lift residue and only that carrier.
 for j,k in [(72,18),(98,4),(127,1),(97,14)]:
  assert [(r,s) for r in E for s in KS if r*s%P==k]==[(j,31)]
 C=[coeff(e,h) for e,h in product((-1,1),repeat=2)]
 assert [(sum(c[j] for c in C),j) for j in (72,98,127,97)]==[(-200,72),(0,98),(0,127),(0,97)]
 assert [[sum(c[j]*(e**a)*(h**b) for c,(e,h) in zip(C,product((-1,1),repeat=2))) for j in (72,98,127,97)] for a,b in [(0,0),(1,0),(0,1),(1,1)]]==[[-200,0,0,0],[0,3600,0,0],[0,0,12,0],[0,0,0,24]]
 return ks

def fold(n):
 N=P**n; T=5*N//P; r=17;mod=P
 for _ in range(1,n):
  r=next(r+k*mod for k in range(P) if ((r+k*mod)**2-2)%(mod*P)==0);mod*=P
 lam=(3+2*r)%N
 W=[0]*T
 for m in range(5*N//4,7*N//4+1):W[m%T]+=m*max(0,N-abs(4*m-6*N))**2
 kap={a:(pow(lam,a,N)+1)*pow(4*r*(pow(lam,a,N)-1),-1,N)%N for a in range(T) if a%5}
 if n==1: assert W[1]-W[-1%T]==15464
 else:
  aa=[1+j*T//P for j in range(4)];v=[W[a]-W[-a%T] for a in aa]
  assert len({kap[a]%(N//P) for a in aa})==1 and kap[1]%P==31
  assert v[3]-3*v[2]+3*v[1]-v[0]!=0
 # Verify independent fibre quotients for all 4 Walsh slope vectors.
 C={z:coeff(*z) for z in product((-1,1),repeat=2)};reads=[]
 for a,b,j in [(0,0,72),(1,0,98),(0,1,127),(1,1,97)]:
  d={k:sum(c[k]*e**a*h**b for (e,h),c in C.items())//4 for k in E}
  out=defaultdict(int)
  for u,k in kap.items():
   for e,v in d.items():out[e*k%N]+=v*(W[u]-W[-u%T])
  fiber=N//P
  if n==1: assert out[j*kap[1]%N]!=out[0]==0
  else:
   assert any(out[j*kap[u]%N]!=out[j*kap[1]%N] for u in aa[1:])
  reads.append(out[j*kap[1]%N])
 return reads

def dense():
 import numpy as np
 N=P; h=pow(2,-1,N); inv8=pow(8,-1,N); x=np.arange(N,dtype=np.int64);X=x[:,None];Y=x[None,:]
 M=np.exp(2j*np.pi*((-inv8*(3*X*X-2*X*Y+3*Y*Y))%N)/N)/np.sqrt(N);worst=0.
 for b,c in product(range(2),repeat=2):
  q=x/N+b/2;mid=(x+h)%N/N+b/2;vv=np.cos(14*np.pi*q)
  A=np.diag((vv-.1+(1-vv)*(1+np.cos(2*np.pi*q))*(.1+np.sin(2*np.pi*q)/100)).astype(complex))
  rr=(1-np.cos(14*np.pi*mid))*(1+np.cos(2*np.pi*mid))
  A[x,(x+1)%N]=(-3-4j)*rr*(-1)**c/1000;A[(x+1)%N,x]=(-3+4j)*rr*(-1)**c/1000
  V=np.eye(N,dtype=complex);d=coeff((-1)**b,(-1)**c)
  for m in range(1,12):
   V=V@M;act=-2*m*np.imag(np.trace(A@V)*np.conj(np.trace(V)))
   if m%5:
    lam=pow(37,m,N);k=(lam+1)*pow(4*17*(lam-1),-1,N)%N
    pred=-2*m*sum(v/1000*np.sin(2*np.pi*(k*j%N)/N) for j,v in d.items())
   else: pred=0.
   worst=max(worst,abs(act-pred))
 assert worst<1e-10,worst
 return worst

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--numerical',action='store_true');opt=a.parse_args()
 print('Cayley class, Fourier coefficient and exclusive parity carrier guards:',controls())
 for n in (1,2,3): print('N=41^%d independent bare parity fold coefficients:'%n,fold(n))
 if opt.numerical:print('Optional dense literal N=41, four BCs, clocks1..11 max error',dense())

