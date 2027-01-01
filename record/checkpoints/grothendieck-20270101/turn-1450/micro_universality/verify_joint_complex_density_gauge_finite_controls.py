"""Finite complex radial derivative, real/imag variance, exact sector sign and same-root height shifts."""
import json,math,sys
import numpy as np
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
nD=nV=nL=nS=0
maxD=maxV=maxL=maxS=0.
for N in (5,11,31,101):
 for rep in range(5):
  ang=rng.uniform(-np.pi,np.pi,N)
  if rep==1: ang=np.zeros(N)
  if rep==2: ang=np.r_[np.zeros(N//2),rng.uniform(-np.pi,np.pi,N-N//2)]
  if rep==3: ang=2*np.pi*np.arange(N)/N
  for R in (.2,1.,5.,20.,N):
   theta=np.r_[rng.uniform(-np.pi,np.pi,80),ang[:min(N,10)]]
   z=np.exp(-R/N+1j*(theta[:,None]-ang[None,:]))
   Z=np.mean((1+z)/(1-z),axis=1)
   dZ=-2*np.mean(z/(1-z)**2,axis=1)/N
   ratio=R*abs(dZ)/Z.real
   assert np.max(ratio)<=1+1e-10
   nD+=len(theta);maxD=max(maxD,float(np.max(ratio)))
   # H_N=iπ Z with root convention x_j−z in cot.
   H=np.pi*np.mean(1/np.tan((ang[None,:]-theta[:,None])/2-1j*R/(2*N)),axis=1)
   err=np.max(abs(H-1j*np.pi*Z))
   assert err<=1e-8*np.max(abs(H))+1e-10
   nS+=len(theta);maxS=max(maxS,float(err/max(1,np.max(abs(H)))))
   # Fourier variance identity using dense periodic trapezoid, sufficient for fixed radial h.
   K=max(4096, int(40*N/R))
   theta0=2*np.pi*np.arange(K)/K
   # chunk root sum to moderate memory.
   ZZ=[]
   for a in range(0,K,2000):
    zz=np.exp(-R/N+1j*(theta0[a:a+2000,None]-ang[None,:]))
    ZZ.extend(np.mean((1+zz)/(1-zz),axis=1))
   ZZ=np.array(ZZ)
   vr=np.mean((ZZ.real-1)**2);vi=np.mean(ZZ.imag**2);vc=np.mean(abs(ZZ-1)**2)
   err=max(abs(vr-vi),abs(vc-2*vr))
   assert err<=1e-7*max(1,vr)
   nV+=1;maxV=max(maxV,err/max(1,vr))
   for h in (.1,1.,5.):
    zs=np.exp(-(R+h)/N+1j*(theta0[:,None]-ang[None,:]))
    Zs=np.mean((1+zs)/(1-zs),axis=1)
    ratio=np.mean(abs(ZZ-Zs))/np.log1p(h/R)
    assert ratio<=1+3e-7
    nL+=1;maxL=max(maxL,float(ratio))
print(json.dumps(dict(complex_radial_derivative_cases=nD,complex_derivative_max_ratio=maxD,complex_sign_cases=nS,complex_sign_relative_error=maxS,real_imag_variance_cases=nV,real_imag_variance_relative_error=maxV,height_L1_cases=nL,height_L1_max_ratio=maxL,scope="finite complex derivative, exact sign, Fourier variance and integrated height shifts, no actual stochastic/weak-limit theorem"),sort_keys=True))
