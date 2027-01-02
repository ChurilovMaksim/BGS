import numpy as np,math,json
rng=np.random.default_rng(20270102);err={'sqrt_cov_bound_violation':0.,'positive_twoheight_formula':0.,'kernel_first_moment_scaled':0.,'spectral_shift_readout':0.};checks=0
for k in [1,3,7,15]:
 for _ in range(24):
  Z=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k));R=Z@Z.conj().T/k;ev=np.linalg.eigvalsh(R);lhs=np.sum((np.sqrt(ev)-1)**2);rhs=np.sum(abs(ev-1));err['sqrt_cov_bound_violation']=max(err['sqrt_cov_bound_violation'],max(0.,lhs-rhs));checks+=1
x=np.linspace(-math.pi,math.pi,131073);d=np.abs(x)
for tau in [.2,.1,.03,.01,.003]:
 P=lambda t:np.sinh(t)/(np.cosh(t)-np.cos(x))
 K=2*P(tau)-P(2*tau);c=np.cosh(tau);formula=2*np.sinh(tau)*(c-1)*(c+1+np.cos(x))/((c-np.cos(x))*(np.cosh(2*tau)-np.cos(x)))
 err['positive_twoheight_formula']=max(err['positive_twoheight_formula'],np.max(abs(K-formula)));assert np.min(K)>-1e-8
 fm=np.trapezoid(d*K,x)/(2*np.pi);err['kernel_first_moment_scaled']=max(err['kernel_first_moment_scaled'],fm/tau);checks+=1
# Spectral shift readout from a compatible positive-shift interlacing tuple: compare direct smoothed interval integrals.
for N in [3,5,11]:
 alpha=np.sort(rng.uniform(0,2*np.pi,N));nexts=np.r_[alpha[1:],alpha[0]+2*np.pi]; beta=alpha+rng.uniform(.05,.8,N)*(nexts-alpha); phi=np.sum(beta-alpha)
 for theta in rng.uniform(0,2*np.pi,8):
  r=np.exp(-.4/N);z=r*np.exp(-1j*theta)
  logratio=np.sum(np.log(1-z*np.exp(1j*beta))-np.log(1-z*np.exp(1j*alpha)))
  pred=phi/(2*np.pi)-logratio.imag/np.pi
  # Direct numerical Poisson interval integral, normalized circle.
  val=0.
  for a,b in zip(alpha,beta):
   t=np.linspace(a,b,4097);P=(1-r*r)/abs(1-r*np.exp(1j*(t-theta)))**2;val+=np.trapezoid(P,t)/(2*np.pi)
  err['spectral_shift_readout']=max(err['spectral_shift_readout'],abs(val-pred));checks+=1
assert err['sqrt_cov_bound_violation']<1e-12 and err['positive_twoheight_formula']<1e-6 and err['kernel_first_moment_scaled']<10 and err['spectral_shift_readout']<1e-5,err
print(json.dumps({'scope':'finite Gaussian covariance sqrt inequality/two-height positive kernel/actual interlaced spectral shift readout controls','checks':checks,'max_errors':err},indent=2))
