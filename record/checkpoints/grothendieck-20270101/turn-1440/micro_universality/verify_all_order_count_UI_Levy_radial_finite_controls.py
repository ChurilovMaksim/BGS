"""Finite jump-power envelopes, convex tail Taylor, and Poisson discrepancy controls."""
import json, math, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import beta
if not __debug__: raise RuntimeError("Run without -O/-OO")
rng=np.random.default_rng(20270101)
npow=ntail=nbad=npoint=ndisc=0
max_power=0.;max_taylor=0.;max_disc=0.;max_abs=0.
for q in (1.15,1.3,1.5,1.9,2.,2.5,3.,5.,8.):
  B=2**q*beta(.5,(q-1)/2)
  for _ in range(25):
    b=10**rng.uniform(-4,3);v=10**rng.uniform(-2,3)
    w=rng.uniform(0,1)*np.exp(1j*rng.uniform(-np.pi,np.pi))*b/v
    # In s=b*tan theta, Δ=2(-/+) components times cos factors.
    def g(th):
      cs=np.cos(th);sn=np.sin(th)
      return 2*(w.imag*sn+w.real*cs)*cs/b
    def integr(th):
      cs=np.cos(th)
      return abs(g(th))**q*b/(cs*cs)
    val=quad(integr,-np.pi/2,np.pi/2,epsabs=1e-8,epsrel=1e-7,limit=200)[0]
    ratio=val/(B*b/v**q)
    assert ratio<=1+1e-7
    max_power=max(max_power,ratio);npow+=1
    for th in np.linspace(-np.pi/2,np.pi/2,101):
      rat=abs(g(th))*v/2
      assert rat<=1+1e-12
      max_abs=max(max_abs,rat);npoint+=1
for p in (1.1,1.3,1.5,1.9,2.,2.3,3.,5.,8.):
 for _ in range(700):
  v=10**rng.uniform(-1,4);a=10**rng.uniform(-3,4)
  d=rng.uniform(-min(a,2/v),2/v);L=10**rng.uniform(-4,4)
  f=lambda x:max(x-L,0.)**p
  rem=f(a+d)-f(a)-p*max(a-L,0.)**(p-1)*d
  # Cancellation tolerance in floating subtractive expression.
  tol=2e-12*max(1.,f(a),f(a+d))
  assert rem>=-tol
  if a+2/v<=L:
    assert rem==0;nbad+=1
  else:
    B=(p*(p-1)/2)*d*d*(a+2/v)**(p-2) if p>=2 else abs(d)**p
    assert rem<=B+tol
    if B>0 and abs(rem)>100*tol: max_taylor=max(max_taylor,rem/B)
    ntail+=1
# Exact circle discrepancy versus Poisson density variation.
for N in (9,17,51,101,501):
 for rep in range(5):
  y=np.sort(rng.uniform(0,1,N))
  if rep==1: y=np.zeros(N)
  if rep==2: y=np.arange(N)/N
  j=np.arange(N)
  D=max(np.max(abs(j/N-y)),np.max(abs((j+1)/N-y)))
  # Star discrepancy suffices for cumulative integration by parts.
  for R in (.01,.2,1.,N/10,N,3*N):
    r=np.exp(-R/N);x=np.r_[y, rng.uniform(0,1,200)]
    dx=x[:,None]-y[None,:]
    field=np.mean(-np.expm1(-2*R/N)/((-np.expm1(-R/N))**2+4*r*np.sin(np.pi*dx)**2),axis=1)
    TV=4/np.sinh(R/N)
    ratio=np.max(abs(field-1))/(D*TV)
    assert ratio<=1+1e-9
    max_disc=max(max_disc,float(ratio));ndisc+=1
print(json.dumps(dict(cot_power_integral_cases=npow,cot_power_max_ratio=max_power,pointwise_jump_cases=npoint,pointwise_jump_max_ratio=max_abs,convex_active_tail_cases=ntail,convex_inactive_tail_cases=nbad,taylor_max_resolved_ratio=max_taylor,poisson_discrepancy_cases=ndisc,poisson_discrepancy_max_ratio=max_disc,scope="finite level-power and pointwise bounds, convex Taylor and discrepancy arithmetic; no stochastic/weak limit proof"),sort_keys=True))
