"""Finite conditional Bernoulli covariance and complex pressure quadratic gate."""
import numpy as np,json
checks=0;worst=0.
def check(x,y,tol=4e-9):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol:raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for g in np.linspace(0,1,51):
 for s,t in [(1.,.2),(1.,-1.),(-.3,.7),(0.,0.)]:
  e=.001
  w=np.exp(1j*s*e);v=np.exp(1j*t*e)
  G=np.log(1-g+w*g)+np.conj(np.log(1-g+v*g))
  T=1j*(s-t)*e*g-(s*s+t*t)*e*e*g*(1-g)/2
  if abs(G-T)>2*e**3*(1+abs(s)**3+abs(t)**3):raise ValueError('Taylor')
  checks+=1
rng=np.random.default_rng(2027)
for n in [2,3,5,8,11]:
 g=rng.random(n);b=g*(1-g);p=np.array([1.])
 for x in g:p=np.convolve(p,[1-x,x])
 k=np.arange(n+1);mean=np.sum(k*p);var=np.sum((k-mean)**2*p)
 check(mean,g.sum());check(var,b.sum())
 for s,t in [(1.,.4),(.5,-.3),(-1.,1.)]:
  d=np.outer(p,p)
  direct=np.sum(d*np.exp(1j*(s*k[:,None]-t*k[None,:])))
  check(direct,np.prod(1-g+g*np.exp(1j*s))*np.prod(1-g+g*np.exp(-1j*t)))
# IID shared latent g then conditional Bernoulli pair: total marginal and cross covariance.
for L in [2,5,11,101]:
 g=rng.random(L);a=g.mean();bg=np.mean(g*(1-g));sig=np.var(g)
 j=np.array([0,1])
 joint=np.array([[(1-g)**2, g*(1-g)], [g*(1-g),g*g]]).mean(axis=-1)
 check(joint.sum(),1)
 check(np.sum(j[:,None]*joint),a)
 check(np.sum(j[None,:]*joint),a)
 check(np.sum((j[:,None]-a)*(j[None,:]-a)*joint),sig)
 check(a*(1-a),bg+sig)
 for m in [10000,10000000]:
  s,t=.7,-.5;u=1/np.sqrt(m*a)
  log_exact=m*np.log(np.mean((1-g+g*np.exp(1j*s*u))*(1-g+g*np.exp(-1j*t*u))))
  approx=1j*(s-t)*np.sqrt(m*a)-(s*s+t*t)*bg/(2*a)-(s-t)**2*sig/(2*a)
  if abs(log_exact-approx)>0.1/np.sqrt(m/10000):raise ValueError('IID pressure check')
  checks+=1
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
