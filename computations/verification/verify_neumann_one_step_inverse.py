#!/usr/bin/env python3
"""Independent exact support, calibration, Newton recovery/scalars and small-ball guards.
Optional dense matrix norm check is a synthetic finite check, not a native spectrum.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
from collections import defaultdict
from math import comb
import argparse
C0=(Q(0),Q(0));C1=(Q(1),Q(0))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(f,c):return{k:mul(v,c) for k,v in f.items()}
def plus(*fs):
 c=defaultdict(lambda:C0)
 for f in fs:
  for k,v in f.items():c[k]=add(c[k],v)
 return{k:v for k,v in c.items() if v!=C0}
def con(f,g):
 c=defaultdict(lambda:C0)
 for k,a in f.items():
  for l,b in g.items():
   t=(k[0]+l[0],k[1]+l[1]);c[t]=add(c[t],mul(a,b))
 return{k:v for k,v in c.items() if v!=C0}
def cos(k,l=0):return{(k,l):(Q(1,2),0),(-k,-l):(Q(1,2),0)}
def sin(k,l=0):return{(k,l):(0,Q(-1,2)),(-k,-l):(0,Q(1,2))}
def calibration():
 one={(0,0):C1};r=con(plus(one,scale(cos(7),(-1,0))),plus(one,cos(1)))
 rh={k:mul(v,((-1)**(k[0]%2),0)) for k,v in r.items()}
 phase=plus(scale(cos(0,1),(Q(-3,5),0)),scale(sin(0,1),(Q(4,5),0)))
 g=plus(cos(7),scale(r,(Q(1,10),0)),scale(con(r,sin(1)),(Q(1,100),0)),scale(con(rh,phase),(Q(1,100),0)),scale(one,(Q(-1,10),0)))
 assert (0,0) not in g and len(g)==32
 assert g[(1,0)]==(Q(1,20),Q(-1,200)) and g[(0,1)]==(Q(-3,1000),Q(-4,1000))
 assert all(abs(k)<=9 and abs(l)<=1 for k,l in g)
 for N in [41,41**2,41**3]:assert len({(k%N,l%N) for k,l in g})==len(g) and (0,0) not in {(k%N,l%N) for k,l in g}
 assert {(i,j) for i,j in product(range(2),repeat=2) if i%2==0 and j%2==0}=={(0,0)}
 return len(g),g[(1,0)],g[(0,1)]
def powers(vals):return tuple(sum(x**k for x in vals) for k in range(1,5))
def newton(p):
 e=[Q(1)]
 for k in range(1,5): e.append(sum((-1)**(i-1)*e[k-i]*p[i-1] for i in range(1,k+1))/k)
 return tuple(e)
def direct(vals):
 e=[Q(1),Q(0),Q(0),Q(0),Q(0)]
 for j,x in enumerate(vals):
  for k in range(j+1,0,-1):e[k]+=x*e[k-1]
 return tuple(e)
def newton_checks():
 atoms=[Q(i,4) for i in range(-4,5)];polys={};cnt=0
 for vals in combinations_with_replacement(atoms,4):
  p=powers(vals);q=newton(p);assert q==direct(vals)
  assert q not in polys or polys[q]==vals;polys[q]=vals;cnt+=1
 ds=[Q(0)]
 for k in range(1,5):ds.append((4*sum(ds[k-i] for i in range(1,k+1))+4*sum(comb(4,k-i) for i in range(1,k+1)))/k)
 assert tuple(ds)==(0,4,18,44,81) and sum(ds)==147
 assert Q(1,16)/Q(1,2)==Q(1,8) and 4*Q(1,8)<1
 return cnt,ds

def numerical():
 import numpy as np
 rng=np.random.default_rng(42);maxerr=0
 for n in range(2,7):
  for _ in range(10):
   U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   q=np.linalg.eigvals(U.conj().T@V)
   ad=np.kron(U,U.conj())-np.kron(V,V.conj())
   observed=np.linalg.norm(ad,2);expected=np.max(np.abs(1-q[:,None]*q[None,:].conj()))
   maxerr=max(maxerr,abs(observed-expected));assert np.linalg.norm(V-q[0]*U,2)<=expected+1e-12
 assert maxerr<1e-12,maxerr
 return maxerr
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--numerical',action='store_true');a=p.parse_args()
 print('native Fourier support and two exact complex axis calibrations:',calibration())
 print('exact unordered four-root (duplicate included) Newton and constant tests:',newton_checks())
 if a.numerical:print('60 synthetic dense projective-adjoint norm identities max error:',numerical())
