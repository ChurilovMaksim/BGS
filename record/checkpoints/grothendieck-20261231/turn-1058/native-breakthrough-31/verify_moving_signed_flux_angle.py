import numpy as np
import math
from itertools import product
assert __debug__
rng=np.random.default_rng(20261231)
n=np.array([1,-1,1,-1]);m=np.array([1,-1,-1,1])
# Direct finite symplectic brackets, including noncoincident maxima.
num=0;different=0;multi=0
for _ in range(1000):
 a=rng.uniform(.01,5.9,4);b=rng.uniform(.01,5.9,4);c=1+rng.uniform(-1e-4,1e-4,4);d=1+rng.uniform(-1e-4,1e-4,4)
 aa=m*a*c;bb=m*n*b*d;theta=aa@bb
 assert abs(theta-n@(a*b*c*d))<1e-12
 # spectator Fourier reduction: rotate aa onto first coordinate, check parallel coefficient and full bracket.
 x=aa/np.linalg.norm(aa);Q,_=np.linalg.qr(np.c_[x,rng.normal(size=(4,3))]);
 if Q[:,0]@x<0:Q[:,0]*=-1
 ap=Q.T@aa;bp=Q.T@bb
 assert np.linalg.norm(ap[1:])<1e-12 and abs(ap[0]*bp[0]-theta)<1e-12
 different+=a.argmax()!=b.argmax();multi+=np.count_nonzero(a>a.max()/2)>1;num+=1
assert different>600 and multi>800
print('PASS physical flux and spectator Fourier rotations',num,'different maxima',different,'multi-fast',multi)
# Exact interval HS overlap under shifted momentum; numerical kernel SVD for adverse comparison.
for theta in (.03,.1,1.,3.,15.):
 for shift in (-4.,0.,5.):
  d=min(.01,math.sqrt(theta)/100);a=1.7
  x=np.linspace(-d/a,d/a,80);p=np.linspace((-d-shift)*a/theta,(d-shift)*a/theta,100)
  # midpoints quadrature exact norm of finite constant-modulus kernel via Frobenius.
  dx=(x[-1]-x[0])/len(x);dp=(p[-1]-p[0])/len(p)
  K=np.exp(1j*x[:,None]*p[None,:])*math.sqrt(dx*dp/(2*np.pi))
  bound=2*d/math.sqrt(2*np.pi*theta)
  assert abs(np.linalg.norm(K,'fro')-bound)<1e-12
  assert np.linalg.norm(K,2)<=bound+1e-10
print('PASS shifted spectator momentum interval HS norms 15 fixtures')
# balanced equal bare multipliers cancel exactly, unequal no-common-fastest can survive angle.
assert n@np.ones(4)==0
ap=np.array([5.,1.,3.,.1]);am=np.array([2.,5.,4.,.1]);assert ap.argmax()!=am.argmax();assert abs(n@(ap*am))>0
print('PASS bare cancellation and different-fastest nonzero angle adverse controls')
