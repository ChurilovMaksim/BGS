import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
import json

rng=np.random.default_rng(20270102)
x,w=roots_legendre(64)
x=(x+1)/2;w=w/2
cases=0; pairs=0; defect_checks=0; maxerr=0.
for n in (2,3,4):
 # Exact Dirichlet density via independent Beta(1,n-j) stick variables.
 grids=np.meshgrid(*([x]*(n-1)),indexing='ij')
 wg=np.meshgrid(*([w]*(n-1)),indexing='ij')
 sh=grids[0].shape
 rest=np.ones(sh); weights=np.ones(sh); plist=[]
 for j in range(n-1):
  u=grids[j]
  plist.append(rest*u);rest=rest*(1-u)
  weights*=wg[j]*(n-j-1)*(1-u)**(n-j-2)
 plist.append(rest)
 p=np.stack(plist,axis=-1).reshape(-1,n);weights=weights.ravel()
 assert abs(weights.sum()-1)<1e-12
 for rep in range(8):
  theta=rng.uniform(-np.pi,np.pi,n)
  if rep==0:theta[1]=theta[0]
  z=np.exp(1j*theta)
  r,s=sorted(rng.uniform(.15,.83,2))
  if s-r<.04:s=min(.9,r+.04)
  hr=(1-r*r)/abs(1-r*z)**2
  hs=(1-s*s)/abs(1-s*z)**2
  d=(r-s)*z/((1-r*z)*(1-s*z))
  a=d/hr
  gamma=(s-r)**2/((1-r*r)*(1-s*s))
  assert np.max(abs(abs(d)**2/hr-gamma*hs))<1e-12
  denom=p@hr
  prod=abs(p@d)**2/denom
  diag=p@(abs(d)**2/hr)
  var=np.zeros_like(prod)
  for i in range(n):
   for j in range(i+1,n):
    K=abs(z[i]-z[j])**2
    kij=(s-r)**2*(1-r*s)**2*K/(abs(1-r*z[i])**2*abs(1-r*z[j])**2*abs(1-s*z[i])**2*abs(1-s*z[j])**2)
    assert abs(kij-hr[i]*hr[j]*abs(a[i]-a[j])**2)<1e-12
    var+=p[:,i]*p[:,j]*kij/denom
    # Positive one-dimensional Dirichlet integral vs stick-breaking quadrature.
    lhs=np.sum(weights*p[:,i]*p[:,j]/denom)
    rhs=quad(lambda u: 1/np.prod(1+u*hr)/(1+u*hr[i])/(1+u*hr[j])/n,0,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
    maxerr=max(maxerr,abs(lhs-rhs))
    assert abs(lhs-rhs)<1e-10
    pairs+=1
  assert np.max(abs(diag-prod-var))<1e-12
  low=abs(np.mean(d))**2/np.mean(hr);upper=np.mean(abs(d)**2/hr)
  qprod=np.sum(weights*prod)
  assert low-1e-12<=qprod<=upper+1e-12
  f=(r/s)**n*np.prod(abs(1-s*z)**2/abs(1-r*z)**2)
  lhs=f*np.sum(weights*var)
  def radial(rho):
   ar=1/(abs(1-s*z)**2*abs(1-rho*z)**2)
   gap=sum(ar[i]*ar[j]*abs(z[i]-z[j])**2 for i in range(n) for j in range(i+1,n))
   fs=(rho/s)**n*np.prod(abs(1-s*z)**2/abs(1-rho*z)**2)
   return (1-rho*rho)*fs*gap
  rhs=(s-r)**2*(1-r*s)**2/(n*r*(1-r*r))*quad(radial,0,r,epsabs=1e-13,epsrel=1e-12)[0]
  maxerr=max(maxerr,abs(lhs-rhs))
  assert abs(lhs-rhs)<1e-10
  defect_checks+=1;cases+=1
print(json.dumps(dict(spectral_cases=cases,dirichlet_pair_integrals=pairs,radial_defect_integrals=defect_checks,max_abs_error=maxerr),sort_keys=True))
