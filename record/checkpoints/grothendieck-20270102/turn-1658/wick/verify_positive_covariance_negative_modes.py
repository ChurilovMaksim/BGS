"""Finite Gaussian covariance and rank-one update checks, not native dynamics."""
import numpy as np,json
rng=np.random.default_rng(20270102);checks=0;worst=0.
for tau in [.51,.65,.8,.93]:
 for n in [30,60,101]:
  x=np.linspace(-5,5,n);dx=x[1]-x[0]
  D=np.exp(-(x[:,None]**2-2*tau*x[:,None]*x[None,:]+x[None,:]**2)/(2*(1-tau*tau)))/(2*np.pi*np.sqrt(1-tau*tau))*dx
  ev=np.linalg.eigvalsh(D)
  if ev.min()<-1e-10: raise ValueError('Gaussian PSD')
  checks+=1
  top=ev[-1]
  if top>np.max(D.sum(1))+1e-12:raise ValueError('row bound')
  checks+=1
  for scale in [0,.5,10]:
   vec=scale*(rng.normal(size=n)+1j*rng.normal(size=n))
   R=np.outer(vec,np.conj(vec))-D
   h=np.linalg.eigvalsh(R)
   if np.any(h[:-1]>-ev[-2::-1]+1e-8):raise ValueError('interlacing')
   if -np.minimum(h,0).sum()<ev.sum()-top-1e-8:raise ValueError('negative mass')
   checks+=2
  if tau>.5 and n>50:
   exact=1/(2*np.sqrt(np.pi*(1-tau)))-1/np.sqrt(2*np.pi)
   if exact<=0:raise ValueError('constant')
   worst=max(worst,abs(np.trace(D)-1/(2*np.sqrt(np.pi*(1-tau)))))
   checks+=1
print(json.dumps(dict(checks=checks,max_trace_truncation_error=worst),sort_keys=True))
