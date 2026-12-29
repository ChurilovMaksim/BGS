"""Finite conditional folded-frame, inverse-concentration and mask identities; no native spectral inference."""
if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath, json, math, random
from fractions import Fraction as Q
import numpy as np
rng=random.Random(921747)
poly=0; scans=0; sign=0;rec=0; sharp=0
for n in range(2,61):
 for r in range(n//2+1):
  t=Q(r,n);L=Q(1,2)-t;w=16*max(Q(0),4*t-1)**2/t if t else 0
  assert 64*L<=32-w<=192*L
  # f_a(t) is exactly piecewise linear at t; t=0 is a genuine weak endpoint possibility.
  integ=(t/2+Q(1,2)-t) if t else Q(1,2)
  assert 2*integ-Q(1,2)==L
  poly+=1
# Exact scalar polarization; neither retaining only one difference nor mis-signed w survives.
for _ in range(430):
 u=[Q(rng.randrange(-10,11),3) for h in range(6)]
 v=[Q(rng.randrange(-10,11),3) for h in range(6)]
 w=[Q(rng.randrange(-10,11),3) for h in range(6)]
 norm=lambda a:sum(x*x for x in a)
 pair=lambda a,b:sum((x-y)**2 for x,y in zip(a,b))
 A=[x+y+z for x,y,z in zip(u,v,w)]
 assert 3*(norm(u)+norm(v)+norm(w))-norm(A)==pair(u,v)+pair(v,w)+pair(w,u)
 sign+=1
def run(x,K=4,near=False):
 global scans,rec,sharp
 n=len(x); V=np.exp(2j*np.pi*np.array(x)[:,None]*np.arange(n)[None,:])/math.sqrt(n)
 F=V@V.conj().T; I=np.eye(n);U=F-I;d=np.linalg.norm(U); assert d>1e-10
 u=U/d; ix=np.arange(n)
 def TR(A,j):
  z=np.exp(2j*math.pi*j*np.array(x));return z[:,None]*A*np.conj(z)[None,:]
 delta=np.linalg.norm(TR(u,n)-u)
 g=np.abs(np.mean(np.exp(2j*math.pi*np.array(x)[:,None]*np.arange((K+1)*n)),axis=0))**2
 rs=np.arange(1,n);tt=np.minimum(rs,n-rs)/n;D=d*d/n
 weights=np.array([tt*g[k*n+rs]/D for k in range(K+1)])
 m=weights.sum(axis=1); L=(weights*(.5-tt)).sum(axis=1)
 tri=16*np.maximum(4*tt-1,0)**2/tt
 eps=1-np.sum(tri*weights[1])/144
 assert eps>=-1e-8 and delta<=3*math.sqrt(max(eps,0))+1e-8
 for l in range(n//2+1):
  w=TR(u,l); assert abs(np.linalg.norm(w)-1)<1e-9
  M=np.sum(weights*np.minimum(tt,l/n)/tt,axis=1)
  for k in range(K+1):
   q=k*(k+1)/2; C=(2*k+1)*k*k+3*q
   z=u.copy()
   for j in range(k):
    z+=TR(u,(j+1)*n)-TR(w,j*n)
   assert abs(2*(M[k]-M[0])-np.linalg.norm(z)**2+1)<3e-7
   assert abs(M[k]-(1-q)*M[0]-q*M[1])<=C*delta+3e-7
   scans+=1
 for k in range(K+1):
  q=k*(k+1)/2; C=(2*k+1)*k*k+3*q
  assert abs(L[k]-(1-q)*L[0]-q*L[1])<=1.5*C*delta+3e-7
  assert abs(m[k]-(1-q)*m[0]-q*m[1])<=C*delta+3e-7
  if delta<1e-8:
   assert np.max(np.abs(weights[k]-(1-q)*weights[0]-q*weights[1]))<3e-7
   rec+=1
  if near:
   assert abs(m[k]-.5*(2*k+1)**2)<4e-3
   assert L[k]<3e-7
   sharp+=1
for n in (4,7,10,13,16,19,24):
 for q in range(5):run([rng.random() for j in range(n)])
 # Integer-root arrays, multiple allowed, have exact normalized wrap return.
 for q in range(4):run([rng.randrange(0,n)/n for j in range(n)])
 if n%2==0:
  for a in (.0004,.0008):
   run([(j+a*((-1)**j)/(2*math.pi))/n for j in range(n)],near=True)
print(json.dumps(dict(status='PASS',pointwise_probe_and_scan_integrals=poly,exact_polarizations=sign,
 spectrum_cut_band_and_gram_scans=scans,exact_recurrence_measure_bins=rec,near_extremal_complete_band_masses=sharp),sort_keys=True))
