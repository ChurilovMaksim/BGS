import json,numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(20270102)
cnt={'woodbury':0,'rotation':0,'shifted_cutoff':0};errs={k:0. for k in cnt}
def check(k,e,tol):
 cnt[k]+=1;errs[k]=max(errs[k],float(e));
 if not e<=tol: raise RuntimeError((k,e,tol))
for n in (5,13,31):
 for repeat in range(12):
  theta=rng.uniform(-np.pi,np.pi,n); lam=np.exp(1j*theta); U=np.diag(lam);j=repeat%n;e=np.eye(n)[:,j].astype(complex); h=rng.normal(size=n)+1j*rng.normal(size=n);h[j]=0;h/=np.linalg.norm(h)
  for a in (.01,.2,.4):
   v=np.sqrt(1-a)*e+np.sqrt(a)*h;Re=np.eye(n)-2*np.outer(e,e.conj());Rv=np.eye(n)-2*np.outer(v,v.conj());T=Rv@Re
   B=np.stack([e,h],axis=1);ref=np.array([[1-2*a,-2*np.sqrt(a*(1-a))],[2*np.sqrt(a*(1-a)),1-2*a]])
   check('rotation',np.linalg.norm(B.conj().T@T@B-ref),1e-12)
   for z in (.6*np.exp(.1j),.9*np.exp(1.7j)):
    d1=np.linalg.det(np.eye(n)-z*Rv@U);d0=np.linalg.det(np.eye(n)-z*Re@U);g=(1+z*lam)/(1-z*lam)
    ratio=1-a+a*np.sum(abs(h)**2*g)/g[j]
    check('woodbury',abs(d1/d0-ratio),1e-9)
# Scalar sharp cutoff convergence; exact rational integral, shifted vs centered interval.
for repeat in range(20):
 A=rng.normal()+1j*rng.uniform(.5,2);C=rng.normal()+1j*rng.uniform(.5,2);Y=rng.normal()*3
 def p(u): return abs(u-C)**2/abs(u-A)**2-1
 J=np.pi*(abs(C-A)**2+2*A.imag*(C.imag-A.imag))/A.imag
 for R in (40.,160.,640.):
  v=quad(p,Y-R,Y+R,epsabs=1e-10,limit=200)[0]
  check('shifted_cutoff',abs(v-J),10*(1+abs(A)+abs(C)+abs(Y))**3/R)
print(json.dumps({'counts':cnt,'max_errors':errs},sort_keys=True))
