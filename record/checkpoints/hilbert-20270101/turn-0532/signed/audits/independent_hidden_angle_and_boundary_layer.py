#!/usr/bin/env python3
"""Independent critical entropy/potential and universal projected Gaussian controls."""
if not __debug__: raise RuntimeError('No -O / -OO')
import numpy as np, math,json
from numpy.polynomial.hermite import hermgauss
from scipy.special import i0e
from scipy.linalg import sqrtm
import mpmath as mp
gen=np.random.default_rng(413126)
def req(v,t):
 if not v:raise ArithmeticError(t)
# One mode: exact density-ratio, Gaussian/CUE radial affinity, energy angle projected mean. Use Gaussian quadrature explicitly.
mp.mp.dps=55
nm=0;worst=0
for t in (.63,1.3,1.83,2.4):
 for e in (.01,.33,1.18,2.5):
  q=math.exp(-t);v=1-q;rho=math.sqrt(e)
  def circ(r):
   z=2*r*rho;return math.exp(-e+z)*i0e(z)
  G,w=hermgauss(40);X,Y=np.meshgrid(G,G);ww=(w[:,None]*w[None,:])/math.pi;r=np.hypot(X,Y)
  val=np.exp(-e+2*r*rho)*i0e(2*r*rho)
  req(abs(np.sum(ww*val)-1)<7e-12,'circle whitening likelihood mass')
  l2=float(mp.besseli(0,2*e));req(abs(np.sum(ww*val**2)-l2)<1e-10*max(1,l2),'positive Bessel overlap second norm')
  # Different nonzero-variance source vs standard reference: actual barred Gaussian density mass normalization.
  z=2*r*rho/math.sqrt(v);raw=np.exp(-q*r*r/v-e+z)*i0e(z)/v
  req(abs(np.sum(ww*raw)-1)<2e-10,'proper covariance factor under Haar not the clock variance')
  nm+=3
# Matrix root monotonicity bound including singular rates and strictly oscillating spectrum, as root proof uses.
nroot=0;worstbound=0
for n in (2,4,8,12,16):
 for rank in (1,max(1,n//2),n):
  for ln in (-5,-2,0):
   M=gen.normal(size=(n,rank));A=M@M.T/n;H=gen.normal(size=(n,n));B=(M+10**ln*H[:,:rank])@(M+10**ln*H[:,:rank]).T/n
   def sr(V):
    s,U=np.linalg.eigh(V);return (U*np.sqrt(np.maximum(s,0)))@U.T
   r1=sr(A);r2=sr(B);f=np.linalg.norm(r1-r2,'fro')**2;v=n*np.linalg.norm(A-B,2)
   req(f<=v+1e-12,'semidefinite square-root comparison');worstbound=max(worstbound,f/v);nroot+=1
# One common angle: 2+ actual finite coordinates, rotation invariance of the candidate, including arbitrary per-coordinate initial phase
# changes only coupled Gaussian input law, not actual action of clock. Direct angular quadrature vs analytic coefficient Fock construction.
nphase=0
for J in (2,4,7):
 k=np.arange(1,J+1);S=2048;Phi=np.arange(S)*2*np.pi/S;E=np.exp(1j*k[:,None]*Phi)
 for j in range(10):
  b=gen.uniform(.005,.15,size=J);angles=gen.uniform(-math.pi,math.pi,size=J);z=(gen.normal(size=J)+1j*gen.normal(size=J))/math.sqrt(2)
  def fun(mm,ww):return np.mean(np.exp(2*np.real((np.conj(mm)*ww)@E)-np.dot(abs(mm),abs(mm))))
  a=np.sqrt(b);X=fun(a,z);v=fun(a*np.exp(1j*angles),z*np.exp(1j*angles));w=fun(a,z*np.exp(1j*k*Phi[57]))
  req(abs(X-v)+abs(X-w)<4e-12*max(1,X),'single projection versus deterministic coordinate conjugacy')
  # E Z²=Σh_n² and E Z both computed by wholly independent 2-angle convolution after Fubini.
  coeff=[1.]
  for n in range(1,151):coeff.append(sum(i*b[i-1]*coeff[n-i] for i in range(1,min(n,J)+1))/n)
  ana=np.dot(coeff,coeff);arc=np.average(np.exp(2*np.real(b@E)));req(abs(arc-ana)<1e-12*max(1,arc),'cyclic Hermite product and true rank-one angle');nphase+=3
# critical lower-layer cap twice: compute grand log mass per scale stably without assembling N^2 for log N up to 4096
ncap=ncur=0
from math import log,ceil
for a in (1.21,1.48,1.96,2.36):
 la=math.log(a);tstar=2*la
 for L in (32,128,512,1024,4096):
  J=L/la; js=np.arange(1,ceil(1.7*J)+160);H=np.minimum(2*js*la,2*L)
  for frac in (.2,.7,1):
   u=frac*math.log(L);v=u+2/la;tm=tstar-u/J
   lq=-tm+2/L;r=-tm/2
   s1=np.sum(np.exp(js*lq+H)/js);s2=np.sum(np.exp(js*r+H-L)/js)
   bound1=math.exp(v/2)*(1+math.log(J))+4*math.exp(v)/max(1,v)+3*math.exp(v)/(J*(1-math.exp(lq)))
   req(s1<=2*bound1 and s2<=12*math.exp(u/2)/J/(1-math.exp(-la/2)),'joint unnormalized low-side Casimir budget both regimes')
   cur=np.sum(js*np.exp(H-tm*js));req(cur<=8*J*J*math.exp(u),'uniform entropy curvature bound through shrinking lower side')
   ncap+=2;ncur+=1
# Uniform entropy 1/2 modulus under large dynamic range + model thermodynamic derivative direct, not equilibrium property of arbitrary pairs.
nent=nder=0
import cmath
for x in [0,1e-90,1e-7,.5,1.,2.,30.,2e5,1e28]:
 for y in [0,1e-80,1e-6,.03,.7,10.,3e6,5e24]:
  ff=lambda z:z*math.log(z) if z else 0
  req(abs(ff(x)-ff(y))<=4*math.sqrt(abs(x-y))*(1+x+y),'1/2 entropy modulus');nent+=1
for t in (.34,.9,1.83,2.1):
 for J in (3,15,51):
  k=np.arange(1,J+1);p=gen.uniform(.12,1.,size=J)*np.exp(.137*k);f=lambda u:np.sum(-np.log1p(-np.exp(-u*k))+np.exp(-u*k)*(p**2/k-1))
  q=np.exp(-t*k);s1=np.sum(k*q*(p**2/k+q/(1-q)));fd=(f(t-1e-5)-f(t+1e-5))/2e-5
  req(abs(fd-s1)<1e-7*max(1,s1),'physical Fisher derivative and variance normalization')
  meas=1-q+q*p**2/k;cross=-np.sum(np.log1p(-q))+f(t)+np.sum(q/(1-q)*meas)+2*np.sum(np.log1p(-q))
  req(abs(cross-np.sum(p**2/k*q/(1-q)))<2e-11*max(1,abs(cross)),'true clock reference potential cancellation per mode')
  nder+=2
print(json.dumps(dict(status='PASS, finite checks only',proper_Gaussian_one_mode_mass_and_Bessel=nm,singular_real_covariance_checks=nroot,largest_root_bound_ratio=worstbound,orientation_phase_and_Hardy_checks=nphase,critical_lower_side_grand_norms=ncap,uniform_model_time_curvature=ncur,entropy_modulus_grid=nent,derivative_and_reference_per_mode=nder),indent=2))
