#!/usr/bin/env python3
"""Toy finite block controls for exact fixed-vacuum formulas; actual E_N analytic arguments not tested numerically here."""
import numpy as np
import json
from fractions import Fraction as F
rng=np.random.default_rng(20270101)
counts={}; errs={}
def ck(t,a,b,tol=2e-10):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 if not np.isfinite(e) or e>tol: raise RuntimeError(f'{t}: {e}>{tol}')
 counts[t]=counts.get(t,0)+1; errs[t]=max(errs.get(t,0),e)
def req(t,x):
 if not x: raise RuntimeError(t)
 counts[t]=counts.get(t,0)+1

def haar(n):
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Q,R=np.linalg.qr(A); return Q@np.diag(np.diag(R)/np.abs(np.diag(R)))

# Exact covariance, deterministic sequence of signs on unit circle.
for n in range(2,31):
 for plus in range(n+1):
  vals=[1]*plus+[-1]*(n-plus); q=F(sum(vals),n)
  E=sum(F(vals[i]*vals[j]*(2 if i==j else 1),n*(n+1)) for i in range(n) for j in range(n))
  req('exact_Haar_flat_covariance',E-q*q==(1-q*q)/(n+1))

for n in [5,9,15,23,41]:
 for case in range(6):
  U=haar(n); C=.25*haar(n); X=haar(n)/n; Y=haar(n)/n
  E=np.block([[U,X],[Y,C]])
  In=np.eye(n); I2=np.eye(2*n)
  v=rng.normal(size=n)+1j*rng.normal(size=n); v/=np.linalg.norm(v); p=np.outer(v,v.conj()); q=In-p
  P=np.block([[p,np.zeros_like(p)],[np.zeros_like(p),p]])
  Q=I2-P; A0=Q@E; A1=P@E; D0=q@C; D1=p@C
  # Direct coefficient from cyclic derivative compared to determinant
  # log's first interior color via Cauchy integration on a small circle in ζ.
  M=24; A0pow=I2.copy(); D0pow=In.copy(); state=v.copy(); cc=[]; pp=[]; dd=[]
  for m in range(1,M+1):
   cc.append(np.trace(A1@A0pow)); dd.append(np.trace(D1@D0pow)); pp.append(np.vdot(v,U@state));
   A0pow=A0@A0pow; D0pow=D0@D0pow; state=q@U@state
   req('uniform_rankone_inner_color_tail',abs(dd[-1])<=.25**m+2e-13)
   zs=.6*np.exp(2j*np.pi*np.arange(M+2)/(M+2));
   samples=np.array([np.trace(np.linalg.matrix_power((Q+z*P)@E,m))/m for z in zs]);
   ck('corrected_interior_first_color',np.mean(samples*np.conj(zs)/(.6**2)),cc[-1],1e-8)
  # Corrected-minus-physical minus actual inner first color as a finite
  # quadratic block test; no claim to the exact native constants.
  req('central_first_color_toy_scaled_error',np.sum(np.abs(np.array(cc)-np.array(pp)-np.array(dd))**2) <= 100/n)
  # Effective derivative Schur comparison exact on a safe broad disk.
  h=4.; r=np.exp(-h/n); theta=2*np.pi*(np.arange(64)+.7)/64
  # Vectorized evaluations avoided for clarity and moderate dimensions.
  sm=0.; eff=[]; flat=[]; inner=[]
  for tt in theta:
   z=r*np.exp(1j*tt)
   S=np.linalg.inv(In-z*C); FF=U+z*X@S@Y; FFp=X@S@Y+z*X@S@C@S@Y
   RF=np.linalg.inv(In-z*FF); RU=np.linalg.inv(In-z*U)
   GE=1+z*np.trace(RF@(FF+z*FFp))/n
   GF=1+z*np.trace(RU@U)/n
   GI=z*np.trace(S@C)/n
   GE_direct=1+z*np.trace(np.linalg.solve(I2-z*E,E))/n-GI
   ck('exact_effective_log_derivative',GE,GE_direct,8e-10)
   req('broad_effective_positivity',GE.real>=.25)
   req('effective_derivative_toy_bound',abs(GE-GF)<=20/h**2+20/(n*h))
   BF=1-1/GF; BE=1-1/GE
   req('protected_G_Cayley_Lipschitz',abs(BE-BF)<=8*abs(GE-GF)+1e-12)
   sm+=abs(BE-BF)**2/len(theta)
   eff.append(GE);flat.append(GF);inner.append(GI)
  req('effective_Cayley_L2_toy_bound',sm<=10/n)

print(json.dumps({'status':'PASS','checks':counts,'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
