#!/usr/bin/env python3
import json, math, sys
import numpy as np
if not __debug__: raise SystemExit('FAIL: optimized Python disables assertions')
rng=np.random.default_rng(20270101)
mx_j=mx_w=mx_secular=mx_card=mx_int=mx_clock=0.0
nj=nc=ncl=0
for N in (2,3,4,5,7,8,11,16,21):
 for mode in (0,1,2):
  for trial in range(12):
   x0=rng.uniform(-7,7)
   if mode==0:
    gaps=rng.uniform(.25,1.75,N)
   elif mode==1:
    gaps=np.exp(rng.uniform(-2,2,N))
   else: gaps=np.ones(N)
   gaps*=2*np.pi/gaps.sum(); x=x0+np.r_[0,np.cumsum(gaps[:-1])]
   fractions=rng.uniform(.15,.85,N)
   if trial%3==0: fractions = .5 + .4*(fractions - np.dot(fractions,gaps)/(2*np.pi)) # exactly central to test removable cancellation
   y=x+fractions*gaps; phi=float(np.sum(y-x)); s=np.sin(phi/2)
   sx=np.sin((x[:,None]-x[None,:])/2); np.fill_diagonal(sx,1)
   cross=np.sin((x[:,None]-y[None,:])/2)
   w=-np.prod(cross,axis=1)/(s*np.prod(sx,axis=1))
   assert np.min(w)>0
   mx_w=max(mx_w,abs(w.sum()-1))
   dw=-(w[:,None]/2)*(np.cos((x[:,None]-y[None,:])/2)/cross+np.cos(phi/2)/s)
   J=np.vstack((dw[:-1], np.ones((1,N))))
   Dx=float(np.prod(np.abs(sx[np.triu_indices(N,1)])))
   sy=np.sin((y[:,None]-y[None,:])/2); Dy=float(np.prod(np.abs(sy[np.triu_indices(N,1)])))
   expected=2.**(1-N)*s**(1-N)*Dy/Dx
   obs=abs(np.linalg.det(J)); err=abs(obs/expected-1); mx_j=max(mx_j,err); nj+=1
   # Secular ratio at independent probes including inside/outside unit circle.
   a=np.exp(1j*x); b=np.exp(1j*y);
   for z in (.47*np.exp(.3j),1.8*np.exp(.4j)):
    lhs=np.prod((z-b)/(z-a)); rhs=1-(np.exp(1j*phi)-1)*np.sum(w*a/(z-a)); mx_secular=max(mx_secular,abs(lhs-rhs)/(1+abs(lhs)))
   assert err<3e-7, (mode,N,err)
   assert abs(w.sum()-1)<2e-8
for N in (3,5,9,13,21):
 h=N//2; k=np.arange(-h,h+1)
 for trial in range(12):
  gaps=rng.uniform(.65,1.35,N); gaps*=2*np.pi/gaps.sum(); x=0.37+np.r_[0,np.cumsum(gaps[:-1])]; y=x+gaps
  G=np.array([(np.exp(1j*a*y)-np.exp(1j*a*x))/(1j*a) if a else gaps for a in k]); inv=np.linalg.inv(G)
  for t in rng.uniform(x[0],x[0]+2*np.pi,8):
   sx=np.sin((x[:,None]-x[None,:])/2); np.fill_diagonal(sx,1)
   num=np.sin((t-x)/2); den=np.prod(sx,axis=1)
   L=np.array([np.prod(np.delete(num,i))/den[i] for i in range(N)])
   Lp=np.array([.5*sum(np.cos((t-x[l])/2)*np.prod(np.delete(num,[i,l])) for l in range(N) if l!=i)/den[i] for i in range(N)])
   coeff=(np.arange(N)[:,None]>np.arange(N)[None,:]).astype(float)-(x-x[0])[:,None]/(2*np.pi)
   q=1/(2*np.pi)+coeff.T@Lp; actual=inv@np.exp(1j*k*t); err=float(np.max(np.abs(q-actual)))/(1+np.max(np.abs(actual)))
   mx_card=max(mx_card,err); nc+=1
   assert err<1e-8
  # Direct 32-node gap quadrature cardinal constraints.
  zz,ww=np.polynomial.legendre.leggauss(32)
  Qintegrals=np.empty((N,N),complex)
  for j in range(N):
   tt=(x[j]+y[j])/2+zz*gaps[j]/2; Qintegrals[:,j]=(inv@np.exp(1j*k[:,None]*tt[None,:]))@ww*gaps[j]/2
  mx_int=max(mx_int,float(np.max(np.abs(Qintegrals-np.eye(N)))))
  assert np.max(np.abs(Qintegrals-np.eye(N)))<1e-8
for N in (3,5,11,41,81):
 h=N//2;k=np.arange(-h,h+1);x=2*np.pi*np.arange(N)/N;y=x+2*np.pi/N;gaps=y-x
 G=np.array([(np.exp(1j*a*y)-np.exp(1j*a*x))/(1j*a) if a else gaps for a in k]); inv=np.linalg.inv(G)
 assert np.linalg.cond(G)<=np.pi/2*(1+1e-12)
 for j in range(N):
  tt=rng.uniform(0,N);a=(2*np.pi/N)*(inv[j]@np.exp(1j*k*2*np.pi*tt/N));b=np.sum(np.exp(2j*np.pi*k*(tt-j-.5)/N)/np.sinc(k/N))/N
  mx_clock=max(mx_clock,abs(a-b));ncl+=1
assert mx_clock<3e-13
assert mx_secular<2e-8
out={'jacobian_cases':nj,'maximum_relative_jacobian_error':mx_j,'weight_sum_max_error':mx_w,'secular_ratio_max_scaled_error':mx_secular,'cardinal_point_cases':nc,'maximum_scaled_cardinal_error':mx_card,'max_interval_integral_error':mx_int,'clock_kernel_cases':ncl,'max_clock_kernel_error':mx_clock,'result':'PASS'}
print(json.dumps(out,sort_keys=True,indent=2))
