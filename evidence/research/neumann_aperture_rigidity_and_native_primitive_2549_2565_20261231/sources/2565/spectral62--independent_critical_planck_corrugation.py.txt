#!/usr/bin/env python3
"""Independent critical corrugation: finite dense twist, exact grid Bessel aliases and continuous Gaussian harmonic expansion."""
import numpy as np,math,json
from scipy.special import jv,j0
from collections import Counter
C=Counter();E={};T=2*math.pi
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def near(x,y,k,tol):
 err=float(np.max(abs(np.asarray(x)-np.asarray(y))));E[k]=max(E.get(k,0.),err);ck(err<tol,k)
def moment(j,c):
 return sum((-1)**l*math.comb(2*j,j-l)*math.exp(-math.pi*l*l/c) for l in range(-j,j+1))/4**j
def continuous(m,t):
 z=4*math.pi*m*t
 return sum((-1)**j*(z**j/math.factorial(j))**2*moment(j,1)*moment(j,4) for j in range(32))
for j in range(1,13):
 for c in (1,4):
  x=np.linspace(-6,6,18001);v=np.trapezoid(np.sqrt(c)*np.exp(-math.pi*c*x*x)*np.sin(math.pi*x)**(2*j),x)
  near(v,moment(j,c),'closed_Gaussian_trigonometric_moment',2e-13)
for N in (9,17,25,81,121,225,323,961,997,4225):
 ell=math.isqrt(N);q=N//math.gcd(ell,N);jj=np.arange(q)
 ck(q>=N/ell-1e-14,'fast_grid_order_even_at_high_gcd')
 for m,t in ((1,.03),(-2,.07),(3,.085)):
  for a,h in ((1,2),(ell+1,ell-2),(2*ell+1,ell//2+1),(0,3)):
   A=a*ell/N;B=h*ell/N;phase=T*jj/q
   raw=t*(np.cos(phase+T*B)-np.cos(phase+T*(A+B))-np.cos(phase)+np.cos(phase+T*A))
   amp=4*t*np.sin(math.pi*A)*np.sin(math.pi*B);s=T*m*amp
   near(raw,amp*np.cos(phase+math.pi*(A+B)),'seam_safe_true_four_finite_fast_differences',2e-13)
   exact=np.mean(np.exp(1j*T*m*raw))
   alias=sum((1j**(l*q))*jv(l*q,s)*np.exp(1j*l*q*math.pi*(A+B)) for l in range(-24,25))
   near(exact,alias,'exact_nonprimitive_discrete_pushforward_Bessel_alias',4e-13)
  # Observe alternate proof of continuous target by summing Gaussian Fejer moments.
  y=np.arange(-int(4*math.sqrt(N)),int(4*math.sqrt(N))+1);A=y[:,None]*ell/N;B=y[None,:]*ell/N
  weight=2/N*np.exp(-math.pi*(y[:,None]**2+4*y[None,:]**2)/N);amp=8*math.pi*m*t*np.sin(math.pi*A)*np.sin(math.pi*B)
  sampled=np.sum(weight*j0(amp));tar=continuous(m,t)
  if N>=81 and ell*ell==N:near(sampled,tar,'exact_square_finite_pressure_limit_via_Bessel_not_FFT',.018)
  if N==4225:near(sampled,tar,'high_gcd_square_matches_final_precision',6e-14)
  if N>=961 and ell*ell!=N:near(sampled,tar,'non_square_mesh_fast_wavelength_error',.025)
  u=np.exp(1j*T*t*np.cos(T*ell*np.arange(N)/N));gen=np.sqrt(N)*np.linalg.norm(np.roll(u,-1)-u)/np.sqrt(N)
  if N>=961:near(gen,T*T*abs(t)/math.sqrt(2),'nonzero_generator_scaled_HS_at_threshold',.07)
  if N<=25:
   z=np.arange(N);phi=np.exp(-math.pi*(z[:,None]+N*np.arange(-7,8))**2/(2*N)).sum(1);al=np.array([(a,b) for a in range(N) for b in range(N)])
   ws=np.array([np.roll(np.diag(np.exp(1j*T*b*z/N)),a,axis=0) for a,b in al]);Wt=(ws*(u**m)[None,:,None]*(u.conj()**m)[None,None,:]).reshape(N*N,-1)
   gram=ws.reshape(N*N,-1).conj()@Wt.T/N
   ww=np.outer(phi,phi).ravel();dense=ww@(abs(gram)**2)@ww/N
   phh=np.fft.fft(phi)/N;mix=0
   for a,h in al:
    A=a*ell/N;B=h*ell/N;amp=8*math.pi*m*t*np.sin(math.pi*A)*np.sin(math.pi*B)
    mix+=phi[a]**2*abs(phh[h])**2*np.mean(np.exp(1j*amp*np.cos(T*jj/q+math.pi*(A+B))))
   near(dense,mix,'full_dense_fast_twist_spectrum_not_only_symbol',1.8e-13)
print(json.dumps({'source':'9911a50209b93f3bbf955c224d86039effef79eb3e7f18fc46271866e28056ca','counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E},sort_keys=True,indent=2))
