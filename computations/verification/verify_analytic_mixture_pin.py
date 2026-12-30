#!/usr/bin/env python3
"""Independent common-origin tests, including nonergodicity and intensity escape."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("requires assertions")
import json
from collections import Counter
import numpy as np
rng=np.random.default_rng(140829);count=Counter();diag={}
def ck(b,k):
 if not b: raise AssertionError(k)
 count[k]+=1
def error(k,v):diag[k]=max(diag.get(k,0.),float(v))
def unitary(n):
 v=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 return v
zs=[.21+.53j,-.78+1.12j,2.1+.76j]; ts=np.array([.073,.121,.092]);tau=2*np.pi
# A full shared-origin vector lives in three upper-half-plane windows. Integrate
# around an angular contour in COMPLEX parameter, not in the auxiliary origin.
for n in [3,5,8]:
 u=unitary(n); v=unitary(n);lam=np.linspace(-2.2,1.3,n);s=(np.arange(509)+.321)*n/509.
 def field(h):
  inv=u.conj().T@((v*np.exp(-1j*h*lam/n))@v.conj().T); eig=np.linalg.eigvals(inv)
  T=np.exp(tau*1j*(s[None,:,None]+np.array(zs)[:,None,None])/n)*eig[None,None,:]
  return 1j*np.pi*((1+T)/(1-T)).mean(axis=-1)
 def read(h):
  H=field(h);G=field(np.conj(h)).conj();b=(H-1j*np.pi)/(H+1j*np.pi);bc=(G+1j*np.pi)/(G-1j*np.pi)
  D=np.exp(1j*(ts@(H-G))); B=b[0]*b[2]**2*bc[1]**2
  ck(np.max(np.abs(D))<1+1e-12 and np.max(np.abs(B))<1+1e-12,'two distinct bounded readouts at the same origin')
  return np.array([D.mean(),B.mean()])
 for center in [-.82,.38+.074j,1.95-.112j]:
  for r in [.23,.52]:
   vals=np.array([read(center+r*np.exp(tau*1j*j/43)) for j in range(43)])
   fft=np.fft.fft(vals,axis=0)/43.
   err=max(np.max(np.abs(fft[0]-read(center))),np.max(np.abs(fft[-9:])))
   error('contour_negative_modes_and_center',err);ck(err<2e-12,'mixed and drift-free Laplace contour coefficients')
 # Stieltjes inversion at finite matrices via EXACT angular Fourier
 # mode of the upper-half-plane Poisson field, including phase orientation.
 for h in [-1.4,.31,1.92]:
  S=((v*np.exp(1j*h*lam/n))@v.conj().T)@u
  H=field(h)
  for row,z in enumerate(zs):
   for k in range(1,7):
    phase=np.exp(1j*tau*k*(s+z.real)/n)
    moment=np.mean(phase*H[row].imag)/(np.pi*np.exp(-tau*k*z.imag/n))
    want=np.trace(np.linalg.matrix_power(S,k))/n
    err=abs(moment-want);error('Fourier_inversion_trace',err)
    ck(err<1e-9,'real field inverts to exact unrounded native power trace')
# Integer-point pin against an EXPLICIT ergodic shifted two-site motif; same
# full probability ensemble on [1,1.8] gives precise nonergodicity obstruction.
for n in [8,20,48,100]:
 base=np.arange(n);sgn=(-1.)**base; a=tau*sgn/4
 for h in [-1.2,0.,.4,1.,1.4,1.8]:
  x=np.mod(base+h*sgn/4,n);g=np.diff(np.r_[np.sort(x),np.sort(x)[0]+n]);lo=1-abs(h)/2
  ck(abs(min(g)-lo)<1e-14 and abs(max(g)-(2-lo))<1e-14,'complete two-site interlace at every parameter')
  ck(np.max(abs(np.exp(1j*tau*x/n)-np.exp(1j*h*a/n)*np.exp(1j*tau*base/n)))<2e-15,'fixed diagonal Hermitian generator interpolates both pins')
  for theta in [0,.126,.732]:
   xp=np.sort(np.mod(x-theta,n));gg=np.diff(np.r_[xp,xp[0]+n])
   ck(abs(np.min(gg)-lo)<3e-14,'minimum gap is translation invariant and distinguishes mixture components')
# Uniform lattice and macroscopic single atom: every holomorphic-only B moment
# vanishes identically; even a single absolute moment distinguishes the fields.
for n in [2,3,7,16,31]:
 for y in [.17,.51,1.09]:
  s=(np.arange(2053)+.061)*n/2053
  for d in [1,n]:
   B=np.exp(tau*1j*(s+1j*y)/d)
   for p in [1,2,3]:
    ck(abs(np.mean(B**p))<1.6e-14,'all pure holomorphic moments blind to crystal versus clump')
    ck(abs(np.mean(abs(B)**(2*p))-np.exp(-2*p*tau*y/d))<7e-15,'mixed absolute moment separates crystal from clump')
# Missing half-density in a physical Cauchy-escape array (rare clump). The true
# mean Poisson mass does NOT converge. Its bounded Laplace vector does.
for y in [.17,.51,1.09]:
 old=None
 for n in [64,256,1024,4096]:
  s=(np.arange(2**17)+.27)*n/(2**17); c=lambda d:-np.pi/2/np.tan(np.pi*(s+1j*y)/d)
  core=c(2); whole=core+c(n)
  loss=np.mean(np.exp(-.14*core.imag)-np.exp(-.14*whole.imag))
  ck(loss>0 and (old is None or loss<.62*old),'bounded Poisson readout retains the intensity-deficient limit');old=loss
  ck(abs(np.mean(whole.imag)-np.pi)<1e-8 and abs(np.mean(core.imag)-np.pi/2)<1e-8,'first moment fails whereas bounded Laplace readout converges')
# Blaschke exponent threshold for exterior log progression; exact non-underflowing
# cross ratio, including negative samples. Criterion is sufficient, not necessary.
for a in [.7,np.pi/2,2.8]:
 p=np.pi/(2*a)
 for j in [1,9,99,999,9999,99999]:
  h=.8+np.log(j+1)
  for sg in [1,-1]:
   w=abs(np.tanh(np.pi*sg*h/(4*a)));x=np.exp(-p*h)
   ck(abs(1-w-2*x/(1+x))<2.1e-16,'exact strip-to-disk zero weight both sides')
print(json.dumps({'counts':dict(sorted(count.items())),'max_errors':{k:float('%.3g'%v) for k,v in sorted(diag.items())},'scope':'finite independent controls only'},indent=2,sort_keys=True))
