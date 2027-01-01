"""Finite height kernel comparisons, prefix bands, and exact comb adverse; never proves weak limits."""
import json, math, sys
import numpy as np
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
nK=nV=nF=nC=0;max_ratio=0.;max_vratio=0.;max_band_ratio=0.;max_comb_err=0.
def kernel(x,N,h):
    r=np.exp(-h/N)
    return -np.expm1(-2*h/N)/(N*((-np.expm1(-h/N))**2+4*r*np.sin(np.pi*x/N)**2))
for N in (3,17,101,1001,10001):
 for R in (.003,.1,1,50.,.5*N,2*N,20*N):
  for d in (.001,.1,1.,.1*R,R,10*R):
   S=R+d;x=np.r_[0,np.linspace(-N/2,N/2,101),np.geomspace(1e-8,N/4,100)]
   ratio=(R/S)*kernel(x,N,R)/kernel(x,N,S)
   assert np.max(ratio)<=1+1e-10
   max_ratio=max(max_ratio,float(np.max(ratio)));nK+=len(x)
def variance(angles,N,h):
    zz=np.exp(-2*h/N+1j*(angles[:,None]-angles[None,:]))
    return float(np.mean(np.real((1+zz)/(1-zz)))-1.)
for N in (3,9,17,31,51):
 for k in range(5):
  ang=rng.uniform(-np.pi,np.pi,N)
  if k==1: ang=np.zeros(N)
  if k==2: ang=np.r_[np.zeros(N//2),rng.uniform(-np.pi,np.pi,N-N//2)]
  if k==3: ang=2*np.pi*np.arange(N)/N
  for R in (.03,.3,1.,10.,N):
   for d in (.01,.2,1.,3.,R):
    S=R+d;a=variance(ang,N,R);b=variance(ang,N,S)
    ratio=(R/S)**2*(1+a)/(1+b)
    assert a>=b-1e-8 and ratio<=1+1e-8
    max_vratio=max(max_vratio,ratio);nV+=1
# Low-prefix shifted Fejer and geometric high-weight tail on arbitrary finite spectra.
# Compute exact normalized p_m for enough blocks; the finite tail bound is valid for this partial sum.
for N in (51,101,201):
 for rep in range(4):
  ang=rng.uniform(-np.pi,np.pi,N)
  if rep==1: ang=2*np.pi*np.arange(N)/N
  for J in (3,5,11):
   m=np.arange(1,20*J+1);A=np.abs(np.mean(np.exp(1j*m[:,None]*ang[None,:]),axis=1))**2
   S0=A[:J].sum(); cap=3*(1+2*S0)
   for R in (.1*N/J,N/J,3*N/J,10*N/J):
    high=2*np.dot(A[J:],np.exp(-2*R*m[J:]/N))
    bound=2*cap*np.exp(-2*R*J/N)/(-np.expm1(-2*R*J/N))
    assert high<=bound+1e-12
    max_band_ratio=max(max_band_ratio,high/bound);nF+=1
# Coincident exact regular comb: variance from geometric series and surviving normalized moving mode.
for k in (3,5,17,41):
 for mult in (1,5,13):
  N=k*mult; ang=np.repeat(2*np.pi*np.arange(k)/k,mult)
  for alpha in (.1,.5,1.,3.):
   R=alpha*N/k; v=variance(ang,N,R)
   exact=2/np.expm1(2*alpha)
   max_comb_err=max(max_comb_err,abs(v-exact))
   assert abs(v-exact)<=1e-9*max(1,exact)
   assert abs(np.mean(np.exp(1j*k*ang))-1)<1e-12
   nC+=1
print(json.dumps(dict(kernel_ratio_controls=nK,kernel_max_ratio=max_ratio,variance_ratio_controls=nV,variance_max_ratio=max_vratio,prefix_geometric_controls=nF,prefix_geometric_max_ratio=max_band_ratio,exact_comb_controls=nC,exact_comb_max_error=max_comb_err,scope="finite height comparison, finite shifted-prefix tail, coincident comb, no point-process or flow limit"),sort_keys=True))
