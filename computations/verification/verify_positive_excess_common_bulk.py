#!/usr/bin/env python3
"""Independent full-kernel, ambient extremal and physically centered tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("requires assertions")
import numpy as np
from collections import Counter
import json
from scipy.linalg import expm
C=Counter();S={}; rng=np.random.default_rng(591810)
def ck(x,k):
 if not x:raise AssertionError(k)
 C[k]+=1
def err(x,k):S[k]=max(S.get(k,0.),float(x))
# Off-diagonal evaluation Gram: stronger than a single diagonal identity.
# Two boundary jets and two exterior cross terms can be tested independently.
for a in [.55,1.3,2.4]:
 for lo,hi in [(-1.3,.47),(-.12,2.54)]:
  for n in [9,17,33,65]:
   freq=np.linspace(lo,hi,n);d=np.abs(freq[:,None]-freq[None,:]);gram=(1+a*d)*np.exp(-a*d)
   s=np.array([0.,-.63,1.21,2.3]);V=np.exp(-1j*freq[:,None]*s); coef=np.linalg.solve(gram,V);finite=V.conj().T@coef
   exact=np.empty((len(s),len(s)),complex)
   for i,x in enumerate(s):
    for j,y in enumerate(s):
     k=x-y;I=hi-lo if k==0 else (np.exp(1j*k*hi)-np.exp(1j*k*lo))/(1j*k)
     exact[i,j]=(a*a+x*y)**2/(4*a**3)*I
     for side,u in [(-1,lo),(1,hi)]:
      exact[i,j]+=np.exp(1j*k*u)*(.5+x*y/(2*a*a)+side*1j*k/(4*a))
   ev=np.linalg.eigvalsh((exact-finite+exact.conj().T-finite.conj().T)/2)
   ck(np.min(ev)>-5e-9,'whole four-point sharp capacity dominates finite dictionary in PSD order')
   diag=1+s*s/a**2+(hi-lo)*(a*a+s*s)**2/(4*a**3)
   ck(max(abs(np.diag(exact)-diag))<5e-13,'off-diagonal enclosing calculation restricts to correct shifted multiplier')
   if n==65:ck(max(abs(np.diag(finite)/diag-1))<.08,'dense true dictionary approaches shifted evaluation capacities')
   # True Hilbert rare-cohort control. For every h, y on the sole exceptional
   # label has magnitude sqrt(N)|sum c_i exp(i u_i h)|; background zero there.
   for j,ss in enumerate(s):
    c=coef[:,j]/np.sqrt(np.real(finite[j,j])); defect=np.real(c.conj()@gram@c)
    c_at=lambda v: np.dot(c,np.exp(1j*freq*v))
    for N in [16,48,128]:
     b=np.sin(np.arange(N)*2*np.pi/N); pulse=b.astype(complex);pulse[0]+=np.sqrt(N)*c_at(ss)
     E=np.mean(abs(b)**2); pin=np.mean(abs(pulse)**2);A=E+defect
     ck(abs((pin-E)-finite[j,j].real*defect)<1e-8 and pin-E<=diag[j]*(A-E)+1e-8,'ambient rare pulse attains exact finite excess norm after shared bulk subtraction')
     other=b.astype(complex);other[0]+=np.sqrt(N)*c_at(ss+.257j)
     ck(np.isclose(np.mean(abs(pulse-other)),abs(c_at(ss)-c_at(ss+.257j))/np.sqrt(N)) and np.isclose(np.mean(abs(pulse-other)**2),abs(c_at(ss)-c_at(ss+.257j))**2),'actual complex paired differences separate weak L1 from persistent second moment')
# Direct periodic pulse at noncommuting finite dates; independent real-space
# summation, not another call to the author's Fourier pulse routine.
for n in [8,11,15]:
 V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 A=(V*np.linspace(-1.5,1.5,n))@V.conj().T
 for s in [-1.23,.27,1.74]:
  M=expm(1j*s*A/n)@U;e=np.linalg.eigvals(M);ang=n*np.angle(e)/(2*np.pi);m=np.arange(int(np.ceil(1.25*n)),int(np.floor(1.75*n))+1)
  wt=4*np.maximum(0,1-4*np.abs(m/n-1.5));q=np.array([np.trace(np.linalg.matrix_power(M,int(i)))/n for i in m]);k=np.arange(-4000,4001)
  for X in [.031*n,.18*n,.43*n,.771*n]:
   f=np.dot(wt*q,np.exp(-2j*np.pi*m*X/n));xr=(ang[:,None]-X+n*k).ravel()
   direct=np.dot(np.sinc(xr/4)**2,np.exp(3j*np.pi*xr));er=abs(f-direct);err(er,'raw periodization error')
   ck(er<1.6e-4,'independently periodized actual complex pulse versus normalized trace vector')
# Centering is necessary for COHERENT amplitudes, even when both weak and
# energy benchmarks saturate. A shifted double motif has only the m/N=3/2 mode.
for n in [12,22,34,72]:
 x=np.ravel(np.c_[np.arange(0,n,2),np.arange(0,n,2)+.17]);m0=3*n//2;c=np.mean(np.exp(2j*np.pi*m0*x/n))*4
 for h in [.37,.83,1.21]:
  raw=np.mean(np.exp(2j*np.pi*m0*(x+h/(2*np.pi))/n))*4
  ck(abs(raw-c*np.exp(1.5j*h))<1e-13 and abs(abs(raw)-abs(c))<1e-13 and abs(raw-c)>.1,'noncentered scalar exact physical rotation destroys coherent response at perfect marginal energy')
print(json.dumps({'counts':dict(sorted(C.items())),'max_errors':{k:float('%.3g'%v) for k,v in S.items()},'scope':'independent finite controls; rare-cohort examples are not literal native matrices'},sort_keys=True,indent=2))
