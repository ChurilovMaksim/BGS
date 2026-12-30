#!/usr/bin/env python3
"""Finite exterior Gram, entire vector, and weak/energy countercontrols."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json, math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh, expm
rng=np.random.default_rng(62504399)
counts={'exterior_gram':0,'complex_energy':0,'canonical_parseval':0,'positive_mean_separation':0}
minrho=1.
# Full exact Cauchy/Matérn Gram; independent exterior computed by subtracting
# a high-order bounded interval integral. This is finite, not the uniform theorem.
for a in (.5,1.1,2.4):
 for R in (.2,.9,2.1):
  for n in (2,4,7):
   x=np.linspace(-2,2,n);D=x[:,None]-x[None,:]
   G=(1+a*np.abs(D))*np.exp(-a*np.abs(D))
   J=np.array([[quad(lambda h:2*a**3/(math.pi*(a*a+h*h)**2)*math.cos(d*h),-R,R,epsabs=1e-12)[0] for d in row] for row in D]);E=G-J
   rho=eigvalsh(E,G);assert rho.min()>0 and rho.max()<=1+1e-12;minrho=min(minrho,float(rho.min()));counts['exterior_gram']+=1
   for _ in range(3):
    z=rng.uniform(-1,1)+1j*rng.uniform(-.6,.6);q=rng.normal(size=(5,n))+1j*rng.normal(size=(5,n));w=rng.uniform(0,1,5)
    f=q@np.exp(1j*x*z);fbar=q@np.exp(1j*x*np.conj(z));V=np.sum(w*f*np.conj(fbar));assert abs(V)<=math.sqrt(np.sum(w*abs(f)**2)*np.sum(w*abs(fbar)**2))+1e-12
    h=z.real;f=q@np.exp(1j*x*h);assert abs(np.sum(w*f*np.conj(f))-np.sum(w*abs(f)**2))<1e-12;counts['complex_energy']+=1
# Exact physical-style normalized trace and common-origin Fourier Parseval.
for n in (7,11,23,41):
 H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(H+H.conj().T)/2;A/=max(1,np.linalg.norm(A,2));U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 for h in (-1.1,0.,.9):
  s=expm(1j*h*A/n)@U;e=np.linalg.eigvals(s);m=np.arange(int(2*n)+1);weight=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;q=np.mean(e[:,None]**m,axis=0);v=np.sum(weight*abs(q)**2)
  u=np.arange(4*n+3)/(4*n+3);z=np.exp(-2j*np.pi*u[:,None]*m)@(np.sqrt(weight)*q);assert abs(v-np.mean(abs(z)**2))<1e-12;counts['canonical_parseval']+=1
for a,R,t in ((.7,.3,.8),(1.2,1.4,.4),(1.5,.9,1.1)):
 den=quad(lambda h:2*a**3/(math.pi*(a*a+h*h)**2),R,np.inf,epsabs=1e-10)[0]*2
 k=(1+a*t)*math.exp(-a*t);inside=quad(lambda h:2*a**3/(math.pi*(a*a+h*h)**2)*math.cos(t*h),-R,R,epsabs=1e-12)[0];ex=(k-inside)/den
 assert abs(ex)<1;assert 2-2*ex>0 and 4>2+2*ex;counts['positive_mean_separation']+=2
print(json.dumps(dict(**counts,finite_smallest_exterior_gram_ratio=minrho),sort_keys=True))
