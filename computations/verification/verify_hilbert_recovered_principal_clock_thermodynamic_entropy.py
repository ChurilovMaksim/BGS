#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations
import math,json
import numpy as np
import scipy.integrate as si
import scipy.special as sp
import mpmath as mp
rng=np.random.default_rng(591281)
def logphi(t):
 if t<.24:return .5*math.log(2*math.pi/t)-math.pi**2/(6*t)+t/24+logphi(4*math.pi**2/t)
 k=np.arange(1,math.ceil(45/t)+1);return np.log(-np.expm1(-t*k)).sum()
def ht(t,a):
 # Wrapped positive Gaussian, no cancellation near π.
 a=(a+np.pi)%(2*np.pi)-np.pi;return sum(np.exp(-(a+2*np.pi*j)**2/(2*t)) for j in range(-7,8))*np.sqrt(2*np.pi/t)
def meanvar(N,t,k):
 k=np.asarray(k);j,h=np.divmod(k,N);v=-(N-h)*np.expm1(-t*k*j)-h*np.expm1(-t*k*(j+1));m=np.zeros_like(v,dtype=float);ix=(h==0)&(j>0);jj=j[ix];u=t*jj;A=t*N;m[ix]=np.exp(-A*jj*(jj-1)/2)*(-np.expm1(-A*jj))*np.exp(-u/2)/(-np.expm1(-u));return m,v

def H(N,t):
 k=np.arange(1,math.ceil(44/t)+1);m,v=meanvar(N,t,k);return -logphi(t)-np.sum((v+m*m)/k*np.exp(-t*k)/(-np.expm1(-t*k)))
def eA(A):
 def integ(x):
  if x<1:return math.exp(-A*x)
  j=math.floor(x);h=x-j;v=-(1-h)*math.expm1(-A*x*j)-h*math.expm1(-A*x*(j+1));return v*math.exp(-A*x)/(x*(-math.expm1(-A*x)))
 L=max(10,math.ceil(45/A));it=sum(si.quad(integ,k,k+1,epsabs=4e-14)[0] for k in range(L));j=np.arange(1,L+1);u=A*j;c=np.exp(-A*j*(j-1)/2)*(-np.expm1(-u))/u
 return np.pi**2/(6*A)-it-np.sum(c*c*np.exp(-u)/(j*(-np.expm1(-u))))
# Direct independently evaluated Weyl determinant versus positive trace potential at fixed N,t.
mp.mp.dps=65;ct=0;worst=0
for N in [3,5,7]:
 R=range(-(N//2),N//2+1)
 for t in [.37,.66,1.35,2.1]:
  t=mp.mpf(str(t));Q=mp.exp(-t);d=range(-18,19);j=mp.j
  for row in range(4):
   x=[mp.mpf(str(v)) for v in rng.uniform(-np.pi,np.pi,N)];x[1]=x[0]+mp.mpf('.00001') if not row else x[1]
   E=mp.matrix([[mp.exp(j*r*y) for y in x] for r in R]);W=mp.matrix([[sum(mp.exp(-t*(N*u*u+2*r*u)/2+j*(r+N*u)*y) for u in d) for y in x] for r in R]);actual=mp.det(W)/mp.det(E);Z=mp.mpf(0);lf=mp.mpf(0)
   lams=[mp.exp(j*y) for y in x];v=[mp.mpc(1) for y in x]
   for k in range(1,int(153/float(t))+1):
    z=mp.exp(-t*k);v=[a*b for a,b in zip(lams,v)];Z+=abs(sum(v))**2/k*z/(1-z);lf+=mp.log1p(-z)
   d0=sum(mp.exp(-t*k*k/2+j*k*sum(x)) for k in range(-32,33));ans=mp.exp(-Z-lf)*d0;err=float(abs(actual-ans)/max(mp.mpf('1e-45'),abs(ans)));worst=max(worst,err);assert err<2e-40;ct+=1
# Full CUE Weyl quadrature on distinct grid tuples, using the true determinant and computing logs directly.
ener=hq=0;cases=[]
for N,g in [(3,37),(5,31)]:
 r=np.arange(N)-N//2;ang=2*np.pi*np.arange(g)/g;e=np.exp(1j*ang[:,None]*r)
 ix=np.array(list(combinations(range(g),N)));a=np.linalg.det(e[ix]);w=abs(a)**2/g**N;assert abs(w.sum()-1)<2e-14
 powers=np.arange(1,2*N+4);mom=np.array([np.exp(1j*ang[ix]*k).sum(axis=1) for k in powers]);detang=ang[ix].sum(axis=1)
 for t in [.55,.95,1.63]:
  th=sum(np.exp(-t*(N*d*d+2*r*d)/2)[None,:]*np.exp(1j*ang[:,None]*(r+N*d)) for d in range(-13,14));f=np.linalg.det(th[ix])/a;assert np.max(abs(f.imag))<2e-12;f=f.real;assert min(f)>-1e-15 and abs(w@f-1)<2e-12
  h=ht(t,detang);p=w*f;ok=f>0;hv=(p[ok]*np.log(f[ok]/h[ok])).sum();htot=(p[ok]*np.log(f[ok])).sum();bar=H(N,t);assert abs(hv-bar)<9e-6 # entropy trapezoid on a fixed finite grid
  cm=meanvar(N,t,powers);expect=mom@p;variance=abs(mom)**2@p-abs(expect)**2;assert max(abs(expect-cm[0]))<4e-6 and max(abs(variance-cm[1]))<6e-5;ener+=len(powers);hq+=1
  cases.append({'N':N,'grid':g,'t':t,'bar_entropy_exact_series':float('%.9f'%bar),'bar_entropy_quadrature':float('%.9f'%hv),'raw_entropy_quadrature':float('%.9f'%htot)})
# Fixed microscopic entropy and Fisher derivative: no replacement with the second-moment profile.
ther=[]
for A in [.68,1.3,3.8,8.2]:
 ea=eA(A);eps=.0001;de=(eA(A+eps)-eA(A-eps))/(2*eps);N=2003;finite=H(N,A/N)/N;d=(H(N,(A+eps)/N)-H(N,(A-eps)/N))/(2*eps*N);assert ea>0 and de<0 and abs(ea-finite)<.004 and abs(de-d)<.001
 ther.append({'A':A,'e_A':float('%.10g'%ea),'limiting_I_per_particle':float('%.10g'%(-8*np.pi**2*de)),'N2003_entropy_per_particle':float('%.10g'%finite)})
print(json.dumps({'arbitrary_eigenangle_positions_65_decimal_det_vs_exact_potential':ct,'worst_relative_formula_error':float('%.4g'%worst),'all_alias_trace_energy_tests':ener,'quenched_entropy_quadrature':cases,'positive_fixed_microscopic_profiles':ther,'mesoscopic_Shannon_constant':math.pi**2/6-1,'mesoscopic_specific_Fisher_times_s2_constant':(math.pi**2/6-1)/(2*math.pi**2)},indent=2,sort_keys=True))
