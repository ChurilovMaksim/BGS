#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np
rng = np.random.default_rng(20270102)
nchecks={'coupling':0,'projection':0,'quadratic_variance':0,'cot_tail':0,'nonlocal_adverse':0}
maxerr={'coupling':0.,'projection':0.,'quadratic_variance':0.,'cot_scaled':0.}
# Exact deterministic linear algebra controls using independently generated nonnormal covariance roots.
for n in [2,3,5,11,29]:
 for r in range(1,n+1):
  for trial in range(5):
   x=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r)); b=x@x.conj().T/n
   j=np.sort(rng.choice(n,size=r,replace=False)); s=b[np.ix_(j,j)]
   w=np.maximum(np.linalg.eigvalsh(s),0.)
   lhs=np.sum((np.sqrt(w)-1)**2); rhs=np.sum(abs(w-1))
   assert lhs<=rhs+1e-10; maxerr['coupling']=max(maxerr['coupling'],float(max(0,lhs-rhs))); nchecks['coupling']+=1
   d=b-np.trace(b)/n*np.eye(n); lhs2=np.linalg.norm(d[np.ix_(j,j)],'fro')**2; rhs2=np.trace((d@d)[np.ix_(j,j)]).real
   assert lhs2<=rhs2+1e-10; maxerr['projection']=max(maxerr['projection'],float(max(0,lhs2-rhs2))); nchecks['projection']+=1
   # Finite exact quadratic covariance moment from the complex Gaussian Wick tensor; independently summed.
   direct=sum(abs(b[i,k])**2 for i in range(n) for k in range(n)); spectral=sum(np.linalg.eigvalsh(b)**2)
   assert abs(direct-spectral)<1e-8; maxerr['quadratic_variance']=max(maxerr['quadratic_variance'],float(abs(direct-spectral))); nchecks['quadratic_variance']+=1
# Fixed complex off-real compact samples; include opposite half-circle and both signs of imaginary part.
for N in [41,101,401,1601,10001]:
 for x in np.linspace(-N/2,N/2,1201):
  for z in [0.1+0.2j,-2.5+0.4j,3.8-0.8j,1j,-1j,-.2-0.1j]:
   k=lambda z: np.pi/N / np.tan(np.pi*(z-x)/N)
   d=k(z)-k(1j).real; u=abs(d)*(1+x*x)
   assert u<300; maxerr['cot_scaled']=max(maxerr['cot_scaled'],float(u)); nchecks['cot_tail']+=1
for n in [20,100,1000]:
 b=np.eye(n); r=n//2; b[:r,r:]+=np.eye(r)/2; b[r:,:r]+=np.eye(r)/2
 w=np.linalg.eigvalsh(b); assert np.allclose(np.sort(w),[.5]*r+[1.5]*r)
 for i in range(n):
  j=(i+np.arange(5))%n
  assert np.array_equal(b[np.ix_(j,j)],np.eye(5)); nchecks['nonlocal_adverse']+=1
 assert abs(np.linalg.norm(b-np.eye(n),'fro')**2/n-.25)<1e-12
print(json.dumps({'checks':nchecks,'max_errors':maxerr,'status':'PASS','scope':'finite deterministic transport inequalities and adverse comparator, not native covariance or asymptotic proof'},sort_keys=True,indent=2))
