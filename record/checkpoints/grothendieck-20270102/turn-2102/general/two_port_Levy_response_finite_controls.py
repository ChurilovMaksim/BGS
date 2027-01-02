import numpy as np
from scipy.integrate import quad
import json
rng=np.random.default_rng(20270102)
cases=0;update=0;gram=0;maxerr=0.
for n in (2,3,5,8):
 for rep in range(4):
  th=rng.uniform(-np.pi,np.pi,n)
  if rep==0: th[1]=th[0]
  U=np.diag(np.exp(1j*th));I=np.eye(n)
  v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
  x=rng.normal(size=n)+1j*rng.normal(size=n);x/=np.linalg.norm(x)
  probes=[np.exp(-h/n-1j*off/n) for h,off in ((.8,.4),(1.6,-.7),(2.3,.1))]
  data=[]
  for w in probes:
   R=np.linalg.inv(I-w*U);B=R-I
   H=1+2*np.vdot(v,B@v)
   A=np.vdot(x,R@v)*np.vdot(v,B@x)
   alpha=np.sqrt(1-abs(w)**2)*R@v
   beta=np.sqrt(1-abs(w)**2)*B.conj().T@v
   assert abs(np.vdot(alpha,alpha)-H.real)<1e-12
   assert abs(np.vdot(beta,beta)-abs(w)**2*H.real)<1e-12
   data.append((w,H,A,R))
  for z in (-100.,-3.,-.2,0.,.5,4.,100.):
   u=(z+1j)/(z-1j)
   V=(I+(u-1)*np.outer(v,v.conj()))@U
   for w,H,A,R in data:
    lhs=np.vdot(x,(np.linalg.inv(I-w*V)-R)@x)
    rhs=2j*A/(z-1j*H)
    maxerr=max(maxerr,abs(lhs-rhs));assert abs(lhs-rhs)<1e-11
    update+=1
  for _,H,A,_ in data:
   for _,J,B,_ in data:
    f=lambda z:(2j*A/(z-1j*H))*np.conj(2j*B/(z-1j*J))
    lhs=quad(lambda z: f(z).real,-np.inf,np.inf,epsabs=1e-10,epsrel=1e-10)[0]+1j*quad(lambda z: f(z).imag,-np.inf,np.inf,epsabs=1e-10,epsrel=1e-10)[0]
    rhs=8*np.pi*A*np.conj(B)/(H+np.conj(J))
    maxerr=max(maxerr,abs(lhs-rhs));assert abs(lhs-rhs)<1e-8
    gram+=1
  cases+=1
print(json.dumps(dict(spectral_cases=cases,rank_one_updates=update,cot_gram_residues=gram,max_abs_error=maxerr),sort_keys=True))
