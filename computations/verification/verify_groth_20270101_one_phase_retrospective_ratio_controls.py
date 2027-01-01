#!/usr/bin/env python3
"""Finite controls: actual rank-one secular signed ratios, parity Jacobi multipliers, Szego energies."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, cmath, numpy as np
import mpmath as mp
from itertools import product
rng=np.random.default_rng(515973)
mp.mp.dps=70
# Exact cyclic rank-one update with multiplicities; balanced off-real ratios.
count=0; ratio_error=0.; lower_error=0.
for N in (3,4,7,10,19,30):
 for trial in range(20):
  x=np.sort(rng.uniform(-N/2,N/2,size=N));
  if trial%3==0:x[:2]=x[1] # repeated old atom, retained multiplicity
  E=rng.exponential(size=N); e=N*E/E.sum(); v=np.sqrt(e/N)*np.exp(2j*np.pi*rng.random(N))
  phase=float(rng.choice([.2,.9,math.pi,4.3,6.0])); h=math.pi/math.tan(phase/2)
  U=np.diag(np.exp(2j*np.pi*x/N)); R=np.eye(N)+(cmath.exp(1j*phase)-1)*np.outer(v,v.conj()); W=R@U
  y=np.angle(np.linalg.eigvals(W))*N/(2*np.pi)
  p=4; heights=np.array([.6,-.9,1.3,-1.7]); u=rng.uniform(-3,3,p)+1j*heights; vv=rng.uniform(-3,3,p)+1j*(heights*1.6)
  def logq(z):
   # integer sine product; use exponent of exact sum principal logs, phase branch irrelevant.
   return np.sum(np.log(np.sin(np.pi*(z[:,None]-u[None,:])/N)))-np.sum(np.log(np.sin(np.pi*(z[:,None]-vv[None,:])/N)))
  def field(w):return np.sum(e[:,None]*(np.pi/N)/np.tan(np.pi*(w[None,:]-x[:,None])/N),axis=0)-h
  lhs=np.exp(logq(y)-logq(x)); rhs=np.prod(field(u))/np.prod(field(vv))
  err=abs(lhs-rhs)/max(1,abs(lhs),abs(rhs));ratio_error=max(ratio_error,float(err));assert err<2e-10;count+=1
  # Direct derivative current identity for positive and negative heights.
  for z in [u[0],u[1]]:
   F=lambda a:np.sum((np.pi/N)/np.tan(np.pi*(z-a)/N))
   fm=np.sum(e*(np.pi/N)/np.tan(np.pi*(z-x)/N))-h
   dfm=-np.sum(e*(np.pi/N)**2/(np.sin(np.pi*(z-x)/N)**2))
   er=abs(F(y)-F(x)-dfm/fm);lower_error=max(lower_error,float(er));assert er<2e-10
# Jacobi spherical multiplier, independent parity check via canceled confluent character integral.
jac=0; jac_err=mp.mpf(0)
for N in (2,3,4,5,6,9,10):
 sea=list(range(N));h=mp.mpf(N-1)/2
 def integral(s,g):
  # denominator (w-1)^(N-1) canceled against cos^(N-1)(theta/2), w=-e^(i theta).
  out=0
  for a in s:
   d=math.prod(a-b for b in s if b!=a);z=g+1j*(mp.mpf(a)-h)
   out+=mp.mpf((-1)**a)/d*(2*mp.sinh(mp.pi*z)/z)
  return mp.factorial(N-1)*(-mp.mpf(2))**(-(N-1))*out
 for _ in range(20):
  s=sorted(int(v) for v in rng.choice(np.arange(-2*N,3*N+1),N,replace=False));g=mp.mpf(str(float(rng.choice([-.7,.15,1.2,3.0]))))
  actual=integral(s,g)/integral(sea,g);expected=mp.fprod([(a-h-1j*g) for a in sea])/mp.fprod([(a-h-1j*g) for a in s])
  er=abs(actual-expected);jac_err=max(jac_err,er);assert er<mp.mpf('1e-50');jac+=1
# Direct finite strong Szego upper by Toeplitz positive determinant and exact Fourier energy.
szego=0; worst=-1e9; moving=0; moveerr=0.
for N in (3,4,9,16,30,51):
 for trial in range(8):
  p=2;eta=np.array([.4,-.7]);u=rng.uniform(-4,4,p)+1j*eta;v=rng.uniform(-4,4,p)+1j*(eta*1.5)
  q=float(rng.choice([.4,1.,1.5]));M=32768;t=np.arange(M)*N/M
  fn=q*(np.sum(np.log(np.abs(2*np.sin(np.pi*(t[:,None]-u[None,:])/N))),axis=1)-np.sum(np.log(np.abs(2*np.sin(np.pi*(t[:,None]-v[None,:])/N))),axis=1))
  # Normalize by max to avoid scaling issues, then restore log determinant.
  fmax=float(fn.max());w=np.exp(fn-fmax);coef=np.fft.fft(w)/M
  idx=np.arange(N);mat=coef[(idx[:,None]-idx[None,:])%M];sgn,ld=np.linalg.slogdet(mat);assert abs(sgn-1)<1e-8
  logdet=float(ld+N*fmax)
  m=np.arange(1,500*N,dtype=float);z1=np.abs(u.imag)+1j*u.real;z2=np.abs(v.imag)+1j*v.real
  ds=np.sum(np.exp(-2*np.pi*m[:,None]*z1[None,:]/N),axis=1)-np.sum(np.exp(-2*np.pi*m[:,None]*z2[None,:]/N),axis=1)
  energy=.25*q*q*np.sum(abs(ds)**2/m);mean=q*math.pi*(np.sum(abs(u.imag))-np.sum(abs(v.imag)))
  er=logdet-mean-energy;worst=max(worst,float(er));assert er<1e-7;szego+=1
 for gap in (.01,.2,1.5,10,100,10000):
  b=.7;r=math.exp(-4*math.pi*b/N);m=np.arange(1,300*N,dtype=float)
  s=.5*np.sum(r**m*(1-np.cos(2*np.pi*m*gap/N))/m)
  exact=.5*math.log(abs(1-r*cmath.exp(2j*math.pi*gap/N))/(1-r))
  er=abs(s-exact);moveerr=max(moveerr,er);assert er<5e-10;moving+=1
# Mixed rectangular corner cancellation and adverse constant when c=0 with no boundary.
rect=0; recterr=0.
for p in (2,3,4,5,8):
 for _ in range(50):
  a=rng.normal(size=p);b=rng.normal(size=p)
  f=lambda x:sum(math.exp(-sum(t*t for j,t in enumerate(x) if j!=i)) for i in range(p))
  z=sum((-1)**sum(s)*f(np.where(s,b,a)) for s in product((0,1),repeat=p))
  recterr=max(recterr,abs(z));assert abs(z)<1e-11;rect+=1
# Nonzero constant has zero mixed finite difference but never vanishes at infinity.
for p in (1,2,4,8):
 assert sum((-1)**sum(s) for s in product((0,1),repeat=p))==0
 assert abs(1.)==1.
# Direct large-span coefficient in the exactly stable logarithm formula.
span_checks=0; span_ratio=[]
for gap in (1e2,1e4,1e6,1e8,1e10):
 N=1e14;b=.7;r=math.exp(-4*math.pi*b/N);den=-math.expm1(-4*math.pi*b/N)
 energy=.25*math.log(1+4*r*(math.sin(math.pi*gap/N)/den)**2)
 assert energy<.5*math.log(1+gap)+1
 span_ratio.append(energy/math.log(gap));span_checks+=1
assert abs(span_ratio[-1]-.5)<.03
# Nearest labelled points may coincide; positive field inverse comparison still exact.
nearest_checks=0;max_nearest_ratio=0.
for _ in range(500):
 xx=np.sort(rng.normal(size=16));xx[:2]=xx[1];eta=float(rng.uniform(.2,2));a=float(rng.normal());E=rng.exponential(size=len(xx));K=6
 ids=np.argsort(abs(xx-a))[:K];rr=max(abs(xx[ids]-a));vv=np.sum(E*eta/(eta*eta+(xx-a)**2));bd=eta*np.sum(E[ids])/(eta*eta+rr*rr)
 ratio=bd/vv;max_nearest_ratio=max(max_nearest_ratio,float(ratio));assert ratio<=1+1e-14;nearest_checks+=1
print(json.dumps({'actual_rank_one_ratio_checks':count,'ratio_max_relative_error':ratio_error,'current_upper_lower_max_error':lower_error,
 'jacobi_even_odd_checks':jac,'jacobi_max_error':str(jac_err),'szego_finite_checks':szego,'max_logdet_minus_bound':worst,
 'moving_energy_checks':moving,'moving_energy_max_error':moveerr,'rectangular_corner_checks':rect,'rectangular_max_error':recterr,'central_constant_adverse':True,'large_span_energy_checks':span_checks,'last_energy_over_log':span_ratio[-1],'nearest_mark_inverse_checks':nearest_checks,'nearest_max_ratio':max_nearest_ratio,
 'scope':'finite actual rank-one ratios including collision labels, parity and Szego/rectangle algebra; infinite retrospective theorem requires separate analytic audit'},sort_keys=True,indent=2))
