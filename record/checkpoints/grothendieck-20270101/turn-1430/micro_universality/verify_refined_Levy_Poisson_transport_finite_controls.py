"""Finite conditional Haar/Fourier, derivative ratio and radial integral controls, not flow limits."""
import json, math, sys
import numpy as np
from scipy.integrate import quad
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
nF=nR=nB=nI=0;max_first=0.;max_der=0.;max_point=0.;max_split=0.;max_int=0.;nbad=0
for N in (3,7,17,41):
  for mode in range(5):
    angles=rng.uniform(-np.pi,np.pi,N)
    if mode==1: angles=np.zeros(N)
    if mode==2: angles=np.r_[np.zeros(N//2),rng.uniform(-np.pi,np.pi,N-N//2)]
    if mode==3: angles=2*np.pi*np.arange(N)/N
    if mode==4: angles=1e-4*rng.normal(size=N)
    pair=np.exp(1j*(angles[:,None]-angles[None,:]))
    for h in (.03,.4,2.,10.,40.,120.):
      def vu(y):
        r2=np.exp(-2*y/N); z=r2*pair
        return float(np.real(np.mean((1+z)/(1-z)))-1)
      V=max(vu(h),0.);Vhalf=max(vu(h/2),0.)
      z=np.exp(-2*h/N)*pair
      geom=np.real(np.mean(z/(1-z)))
      marked_var=2*(N*geom+np.exp(-2*h/N)/(-np.expm1(-2*h/N)))/(N+1)
      f=lambda z:z*(1+z)/(1-z)**3
      der=4*(N*np.real(np.mean(f(z)))+float(f(np.exp(-2*h/N))))/((N+1)*N*N)
      first_ratio=marked_var/(V+1/h)
      der_ratio=der*h*h/(Vhalf+1/h)
      assert first_ratio<=1+2e-8 and der_ratio<=16/math.e**2+1e-8
      max_first=max(max_first,first_ratio);max_der=max(max_der,der_ratio);nF+=1
      # Exact pointwise finite H and derivative for any weights.
      for q in range(120):
        th=rng.uniform(-np.pi,np.pi);w=rng.dirichlet(np.ones(N));zz=np.exp(-h/N+1j*(angles+th))
        H=np.sum(w*(1+zz)/(1-zz));d=-(2/N)*np.sum(w*zz/(1-zz)**2)
        b=H.real
        pr=abs(d)*h/b
        assert pr<=1+2e-10
        max_point=max(max_point,pr);nR+=1
        rhs=2*abs(d)**2 if b>=.5 else .5/(h*h)
        ratio=(abs(d)**2/b)/rhs if rhs>0 else 0
        assert ratio<=1+2e-10
        max_split=max(max_split,ratio);nB+=1
        nbad+=b<.5
for h in (.1,1.,3.,100.):
 for t in (0.,.01,1.,17.,200.):
  for a in (0.,.01,2.,10.):
   end=h+2*np.pi*t
   actual=quad(lambda u:a/u**2+3/u**3,h,end,epsabs=1e-12)[0]
   exact=a*(1/h-1/end)+1.5*(1/h**2-1/end**2)
   assert abs(actual-exact)<=1e-9*max(1,abs(exact))
   assert actual<=a/h+1.5/h**2+1e-10
   max_int=max(max_int,abs(actual-exact));nI+=1
print(json.dumps(dict(haar_fourier_cases=nF,first_variance_max_ratio=max_first,derivative_scaled_max_ratio=max_der,pointwise_derivative_cases=nR,pointwise_derivative_max_ratio=max_point,good_bad_split_cases=nB,bad_cases=int(nbad),split_max_ratio=max_split,radial_integral_cases=nI,radial_integral_max_error=max_int,scope="finite Haar/Fourier moment formulas, per-label derivative, good/bad split and radial integration; not stochastic evolution"),sort_keys=True))
