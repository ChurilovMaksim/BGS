import json
import numpy as np
rng=np.random.default_rng(312029)
err=0.; cases=0
for n in (1,2,5,11,23):
 for lam in (.03125,.1,.4,1.,1.7,4.,17.):
  for s in (.05,.7,3.,91.):
   x=rng.normal(size=n); x[:n//2]=0 # multiplicities
   L=1.2; xs=x[(x>=-L)&(x<=L)]
   ys=(lam*x)[(lam*x>=-lam*L)&(lam*x<=lam*L)]
   assert np.array_equal(lam*xs,ys)
   r=len(xs);A=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r));H=(A+A.conj().T)*np.sqrt(s)/2
   B=lam*H
   z=np.linalg.eigvalsh(np.diag(xs)+H)*lam
   z2=np.linalg.eigvalsh(np.diag(ys)+B)
   if r: err=max(err,float(np.max(abs(z-z2))))
   cases+=1
assert err<1e-10
# Non-unit and vacuum components with unbounded-style spread; mean preservation only.
w=np.array([.3,.3,.2,.1,.1]);lam=np.array([0.,.1,.4,1.3,4.]);mean=float(w@lam)
assert mean<1 and max(lam)>1
print(json.dumps(dict(scaling_cases=cases,eigenvalue_scaling_max_error=err,mixture_mean=mean,zero_density_weight=float(w[0]),large_density_max=float(max(lam))),indent=2))
