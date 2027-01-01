#!/usr/bin/env python3
if not __debug__:
 raise SystemExit('Refuse optimized mode')
import numpy as np
import mpmath as mp
from collections import defaultdict
mp.mp.dps=320
S=mp.matrix([[3,4],[2,3]]); R=S.T; J=mp.matrix([[0,1],[-1,0]])
I=mp.eye(2); lam=3+2*mp.sqrt(2); alpha=mp.atan2(4,-3)
def rnd(x): return mp.nint(x)
def tor(v): return mp.matrix([x-mp.floor(x) for x in v])
def norm(v): return max(abs(x) for x in v)
def make_root(v,h,anti,j,eta=None):
 B=S**h+(I if anti else -I); eta=mp.matrix([0,0]) if eta is None else eta
 off=B**-1*eta; A=B**-1*S**j
 q=mp.matrix([rnd(x) for x in A**-1*(v-off)])
 return A*q+off
def g(x):
 q=-x[0]; p=x[1]; c=mp.cos
 r=(1-c(14*mp.pi*q))*(1+c(2*mp.pi*q))
 rp=(1+c(14*mp.pi*q))*(1-c(2*mp.pi*q))
 return c(14*mp.pi*q)+r/10+r*mp.sin(2*mp.pi*q)/100+rp*c(2*mp.pi*p-alpha)/100-mp.mpf('.1')
def phi(z,zp,w):return g(z+w)+g(z-w)-g(zp+w)-g(zp-w)
def rect(z,zp,w,a,b):return phi(z,zp,w+a+b)-phi(z,zp,w+a)-phi(z,zp,w+b)+phi(z,zp,w)
def tsum(z,zp,w,a,b,rr):
 return sum(rect(S**t*z,S**t*zp,S**t*w,S**t*a,S**t*b) for t in rr)
def e(x): return mp.exp(2j*mp.pi*x)
def chi(x,m):
 v=-J*x; a=(R**m-I)*v; ar=mp.matrix([rnd(t) for t in a]); assert norm(a-ar)<mp.mpf('1e-40')
 return (-1)**int(ar[0]*ar[1])*e(-(v.T*J*ar)[0]/2)
def ratio(z,zp,w,m):return chi(z+w,m)*mp.conj(chi(zp+w,m))
def lattice_checks():
 out=[]
 for h in (12,24,48,72):
  a=mp.matrix([mp.sqrt(2),-1])*mp.mpf('.012')
  b=mp.matrix([mp.sqrt(2),1])*mp.mpf('.017')
  ah=make_root(a,h,True,h//3);bh=make_root(b,h,True,2*h//3)
  for eta in [mp.matrix([0,0]),mp.matrix([mp.mpf('.5'),0]),mp.matrix([0,mp.mpf('.5')]),mp.matrix([mp.mpf('.5'),mp.mpf('.5')])]:
   z=make_root(mp.matrix([.133,.371]),h,False,h//2,eta)
   zp=make_root(mp.matrix([.371,.197]),h,False,h//2,eta)
   w=make_root(mp.matrix([.294,.431]),h,True,h//2,-eta)
   assert norm((S**h-I)*z-eta-mp.matrix([rnd(v) for v in (S**h-I)*z-eta]))<mp.mpf('1e-40')
   assert norm((S**h+I)*w+eta-mp.matrix([rnd(v) for v in (S**h+I)*w+eta]))<mp.mpf('1e-40')
   finite=tsum(z,zp,w,ah,bh,range(-h//2,h//2))
   inf=tsum(z,zp,w,a,b,range(-h,h+1))
   cyc=tsum(z,zp,w,ah,bh,range(0,h))
   assert abs(finite-cyc)<mp.mpf('1e-35'),(h,eta,finite,cyc)
   ch=ratio(z,zp,w+ah+bh,2*h)*ratio(z,zp,w,2*h)*mp.conj(ratio(z,zp,w+ah,2*h)*ratio(z,zp,w+bh,2*h))
   assert abs(ch-1)<mp.mpf('1e-35')
   out.append((h,float(abs(finite-inf))))
 # qualitative decreasing envelope at large h, no fitted theorem constants
 mx=[max(y for x,y in out if x==h) for h in (12,24,48,72)]
 assert mx[-1]<1e-3 and mx[-1]<mx[0]
 return mx
def features(x):
 q,p=x
 return np.array([.1*np.cos(2*np.pi*q)+.01*np.sin(2*np.pi*q),.005*np.sin(4*np.pi*q),.9*np.cos(14*np.pi*q),*.01*np.array([1,-.25,.5])*np.cos(2*np.pi*(np.array([0,6,7])*q+p)-float(alpha))])
def embed(x):
 return np.r_[features(x),features(np.array([[3,-4],[-2,3]])@x)]
def feature_tests():
 rng=np.random.default_rng(42); minimum=1e9
 for _ in range(5000):
  x=rng.random(2)
  d=(rng.random(2)-.5)*10**(-rng.uniform(0,8))
  y=x+d
  E=np.max(abs(embed(x)-embed(y))); minimum=min(minimum,E/max(abs(d)))
 for q in (0,.5,np.arctan(.1)/(2*np.pi)+.25):
  for p in np.arange(8)/8:
   for dp in (.25,.5,.75):
    x=np.array([q,p]); y=x+[0,dp]; E=np.max(abs(embed(x)-embed(y))); minimum=min(minimum,E/min(dp,1-dp))
 assert minimum>1e-8
 return minimum
if __name__=='__main__':
 print('finite native UNI feature separation minimum',feature_tests())
 print('actual affine anti-root h12,24,48,72 max temporal rectangle errors',lattice_checks())
 print('PASS 16 affine coset periodicity and bare chi rectangle exact forms, finite leading-symbol controls; not pressure gap')
