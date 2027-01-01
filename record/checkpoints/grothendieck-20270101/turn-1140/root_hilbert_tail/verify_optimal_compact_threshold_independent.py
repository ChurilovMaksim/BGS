"""Fresh independent finite controls; NOT recovery of missing original df24f8ac verifier."""
import sys
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import math,json
import numpy as np
rng=np.random.default_rng(20270101)
stats={"strict_intervals":0,"determinant_lattice":0,"balanced_tensor":0,"polar":0,"max_polar_squared_over_r":0.0,"max_lattice_ratio":0.0}
# The strict interval can be checked using exact rational endpoints.
eta=Q(1,10000)
for T in range(3,30):
 g=Q(1,T+1)
 for b in (Q(1,1000),Q(1,10),Q(1,4),Q(49,100)):
  if not (b+g<Q(2,3) and b+2*g<1-2*eta):continue
  for x in (Q(k,100) for k in range(1,101)):
   if b>=(1-2*g)*x:continue
   lo=b+g*x;hi=min((1-g)*x,1-2*eta-g*x,Q(2,3))
   assert lo<hi
   stats["strict_intervals"]+=1
# Exact spectral couplings via paired +/- on kind(ii), determinant-balanced on kind(i).
for _ in range(1000):
 sizes=rng.integers(2,8,size=int(rng.integers(1,5))); phases=[];dens=[];K=1
 for d in sizes:
  d=int(d);paired=bool(rng.integers(0,2)) and d%2==0
  if paired:
   x=rng.normal(0,.15,d//2);angles=np.r_[x,-x];cent=math.pi*int(rng.integers(0,2));angles+=cent;dens.append(2);K=max(K,2)
  else:
   x=rng.normal(0,.15,d);x-=x.mean();angles=x+2*math.pi*int(rng.integers(0,d))/d;dens.append(d)
  phases.append(np.exp(1j*angles))
 vals=phases[0]
 for v in phases[1:]:vals=(vals[:,None]*v[None,:]).ravel()
 u2=float(np.mean(abs(vals-1)**2));L=math.lcm(*dens);beta=float(np.mean(np.angle(vals))/(2*math.pi))
 dist=abs(L*beta-round(L*beta))/L
 if u2<.2:
  assert dist<=10*K*u2+1e-12
  stats["max_lattice_ratio"]=max(stats["max_lattice_ratio"],dist/max(1e-15,K*u2))
  stats["balanced_tensor"]+=1
 stats["determinant_lattice"]+=sum(1 for _ in dens)
for N in (5,11,41,61):
 for r in (1,2,N//2):
  for _ in range(5):
   z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));u=np.linalg.qr(z)[0]
   a,b,c=np.linalg.svd(u[:N-r,:N-r]);v=a@c
   approx=np.eye(N,dtype=complex);approx[:N-r,:N-r]=v
   ratio=float(np.linalg.norm(u-approx)**2/r)
   assert ratio<=7+1e-10
   stats["polar"]+=1;stats["max_polar_squared_over_r"]=max(stats["max_polar_squared_over_r"],ratio)
print(json.dumps(stats,sort_keys=True,indent=2))
